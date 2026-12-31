"""Route a research request using catalog metadata and load its selected branch on demand."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = "catalog.json"
TERMS_PATH = "scripts/routing_terms.json"
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
WINDOWS_DEVICE = re.compile(r"(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.md)?")
INVOKE = re.compile(r"(?<![a-z0-9_$])\$([a-z0-9_./:\\-]+)")
SCOPED_TARGET = re.compile(r"【([^】]+)】")
HAN = r"[\u3400-\u9fff]"
NATURAL_FILLER = re.compile(rf"(?<={HAN})(?:这(?=几[篇份版张个])|(?:[这那][一两三四]?|一)[个篇份段张版](?={HAN}))")


@dataclass(frozen=True)
class Entry:
    id: str
    title: str
    summary: str | None = None
    references: tuple[str, ...] = ()

    def describe(self) -> dict:
        return {"id": self.id, "title": self.title}


@dataclass(frozen=True)
class Route:
    assistant: Entry
    skill: Entry | None = None
    module: Entry | None = None

    @property
    def target(self) -> Entry:
        return self.module or self.skill or self.assistant

    @property
    def qualified_id(self) -> str:
        return "/".join(entry.id for entry in (self.assistant, self.skill, self.module) if entry)

    def paths(self, *, references: bool = False) -> list[str]:
        paths = [f"assistants/{self.assistant.id}.md"]
        if self.skill:
            paths.append(f"skills/{self.skill.id}/SKILL.md")
        if self.module:
            folder = f"skills/{self.skill.id}/modules/{self.module.id}"
            paths.append(f"{folder}/workflow.md")
            if references:
                paths.extend(f"{folder}/references/{name}" for name in self.module.references)
        return paths

    def describe(self) -> dict:
        return {
            "assistant": self.assistant.describe(),
            "skill": self.skill.describe() if self.skill else None,
            "module": self.module.describe() if self.module else None,
            "summary": self.target.summary,
            "paths": self.paths(),
        }


def _read(root: Path, relative: str) -> str:
    path = root / relative
    if root not in path.resolve().parents:
        raise ValueError(f"路径超出仓库：{relative}")
    return path.read_text(encoding="utf-8")


def _valid_name(value: str, pattern: str) -> bool:
    return bool(re.fullmatch(pattern, value)) and not WINDOWS_DEVICE.fullmatch(value)


def _catalog_entry(item: dict) -> Entry:
    entry_id = item["id"]
    if not _valid_name(entry_id, SLUG):
        raise ValueError(f"无效的目录 ID：{entry_id!r}")
    references = tuple(item.get("references", ()))
    for name in references:
        if not _valid_name(name, rf"{SLUG}\.md"):
            raise ValueError(f"无效的参考文件名：{name!r}")
    if len(references) != len(set(references)):
        raise ValueError(f"目录中有重复的参考文件：{entry_id}")
    return Entry(entry_id, item["title"], item.get("summary"), references)


def _catalog_routes(catalog: dict) -> list[Route]:
    routes = []
    for assistant_item in catalog["assistants"]:
        assistant = _catalog_entry(assistant_item)
        routes.append(Route(assistant))
        for skill_item in assistant_item["skills"]:
            skill = _catalog_entry(skill_item)
            routes.append(Route(assistant, skill))
            for module_item in skill_item["modules"]:
                routes.append(Route(assistant, skill, _catalog_entry(module_item)))
    return routes


def _normalize(value: str) -> str:
    value = " ".join(unicodedata.normalize("NFKC", value).casefold().split())
    return re.sub(rf"(?<={HAN})\s+|\s+(?={HAN})", "", value)


def _exact_routes(query: str, routes: list[Route]) -> tuple[list[Route], list[str], str]:
    by_id = {}
    for route in routes:
        if route.target.id in by_id:
            raise ValueError(f"目录中有重复的 ID：{route.target.id}")
        by_id[route.target.id] = route
        by_id[route.qualified_id] = route

    if query in by_id:
        return [by_id[query]], [], ""

    explicit = list(dict.fromkeys(match.group(1).rstrip(".:") for match in INVOKE.finditer(query)))
    if explicit:
        # An unknown explicit invocation must not fall through to a different workflow.
        unknown = [entry_id for entry_id in explicit if entry_id not in by_id]
        matches = [by_id[entry_id] for entry_id in explicit if entry_id in by_id]
        remainder = INVOKE.sub("", query).strip(" `:.,;!?，。；！？")
        return matches, unknown, remainder

    titles = [route for route in routes if _normalize(route.target.title) == query]
    return titles, [], "" if titles else query


def _contains(query: str, phrase: str) -> bool:
    left = r"(?<![a-z0-9])" if phrase[0].isascii() and phrase[0].isalnum() else ""
    right = r"(?![a-z0-9])" if phrase[-1].isascii() and phrase[-1].isalnum() else ""
    return bool(re.search(left + re.escape(phrase) + right, query))


def _phrase_score(phrase: str) -> int:
    if phrase.isascii():
        return min(8, 2 + 2 * len(phrase.split()))
    return min(8, len(phrase))


def _score(query: str, route: Route, aliases: list[str]) -> int:
    title = _normalize(route.target.title)
    score = _phrase_score(title) if _contains(query, title) else 0
    for value in aliases:
        phrase = _normalize(value)
        if _contains(query, phrase):
            score = max(score, 4, _phrase_score(phrase))
    return score


def _natural_routes(query: str, routes: list[Route], terms: dict) -> list[Route]:
    query = NATURAL_FILLER.sub("", query)
    scores = [(route, _score(query, route, terms.get(route.target.id, []))) for route in routes]
    best = max((score for _, score in scores), default=0)
    if not best:
        fallback = terms.get("_fallback", {})
        scores = [(route, _score(query, route, fallback.get(route.target.id, []))) for route in routes]
        best = max((score for _, score in scores), default=0)
        if not best:
            return []

    # Keep similarly specific intents so callers can choose a branch without opening any.
    cutoff = best - 1 if best >= 5 else best
    candidates = [route for route, score in scores if score >= cutoff]
    return [
        route for route in candidates
        if not any(other.qualified_id.startswith(route.qualified_id + "/") for other in candidates)
    ]


def route_request(
    request: str, *, root: Path = ROOT, load: bool = False, references: bool = False
) -> dict:
    """Return the route, candidate routes, or a miss along with the files actually read."""
    if references and not load:
        raise ValueError("references requires load")

    root = root.resolve()
    query = _normalize(request)
    routes = _catalog_routes(json.loads(_read(root, CATALOG_PATH)))
    result = {
        "status": "unmatched",
        "selection": None,
        "candidates": [],
        "unknown_ids": [],
        "metadata_paths": [CATALOG_PATH],
        "loaded": [],
    }
    matches, unknown_ids, remainder = _exact_routes(query, routes)
    if unknown_ids:
        result["unknown_ids"] = unknown_ids
        return result
    search_routes = []
    if remainder and not matches:
        search_routes = routes
    elif remainder and len(matches) == 1 and not matches[0].module:
        scope = matches[0].qualified_id + "/"
        search_routes = [route for route in routes if route.qualified_id.startswith(scope)]
        target_match = SCOPED_TARGET.match(remainder)
        if target_match:
            target = _normalize(target_match.group(1))
            matches = [
                route for route in search_routes if target in (route.target.id, _normalize(route.target.title))
            ]
            search_routes = []
            if not matches:
                result["unknown_ids"] = [target]
    if search_routes:
        terms = json.loads(_read(root, TERMS_PATH))
        result["metadata_paths"].append(TERMS_PATH)
        matches = _natural_routes(remainder, search_routes, terms) or matches
    if len(matches) > 1:
        result["status"] = "ambiguous"
        result["candidates"] = [route.describe() for route in matches]
    elif matches:
        route = matches[0]
        result["status"] = "matched"
        result["selection"] = route.describe()
        if load:
            result["loaded"] = [
                {"path": path, "content": _read(root, path)} for path in route.paths(references=references)
            ]
    return result


def _print_human(result: dict) -> None:
    if result["status"] == "unmatched":
        if result["unknown_ids"]:
            print("未找到调用名 " + "、".join(result["unknown_ids"]))
        else:
            print("未找到匹配项。可在 docs/catalog.md 查看入口名称。")
        return

    if result["status"] == "ambiguous":
        print("请求匹配多个入口。请指定其中一个 ID。")
        selections = result["candidates"]
    else:
        selections = [result["selection"]]

    for selection in selections:
        entries = (selection["assistant"], selection["skill"], selection["module"])
        print(" → ".join(f"{entry['title']} ({entry['id']})" for entry in entries if entry))
        if selection["summary"]:
            print(selection["summary"])
        for path in selection["paths"]:
            print(f"  {path}")
    for item in result["loaded"]:
        print(f"\n--- {item['path']} ---\n{item['content']}", end="\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="按科研请求选择助手、技能和专项模块。")
    parser.add_argument("request", help="自然语言请求、入口 ID 或 $模块ID")
    parser.add_argument("--load", action="store_true", help="输出所选入口的正文")
    parser.add_argument("--references", action="store_true", help="同时输出所选模块的参考文件，需要 --load")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args(argv)
    if args.references and not args.load:
        parser.error("--references requires --load")
    try:
        result = route_request(args.request, load=args.load, references=args.references)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        _print_human(result)
    return 0 if result["status"] == "matched" else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
