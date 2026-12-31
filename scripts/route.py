"""Route a research request using catalog metadata and load its selected branch on demand."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, replace
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = "catalog.json"
TERMS_PATH = "scripts/routing_terms.json"
ACL_FOLDER = "skills/paper-drafting/acl"
ACL_INDEX_PATH = f"{ACL_FOLDER}/index.json"
DRAFTING_ID = "writing/paper-drafting"
SUBMISSION_CHECK_ID = "writing/submission-review/paper-submission-check"
WHOLE_MANUSCRIPT_MODULE = "research-writing-and-rebuttal"
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
WINDOWS_DEVICE = re.compile(r"(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.md)?")
INVOKE = re.compile(r"(?<![a-z0-9_$])\$([a-z0-9_./:\\-]+)")
SCOPED_TARGET = re.compile(r"【([^】]+)】")
HAN = r"[\u3400-\u9fff]"
NATURAL_FILLER = re.compile(rf"(?<={HAN})(?:这(?=几[篇份版张个])|(?:[这那][一两三四]?|一)[个篇份段张版](?={HAN}))")
ACL_VENUE = re.compile(
    r"(?<![a-z0-9])(?:acl rolling review|acl(?:[- ]?20[0-9]{2})?(?: ?/ ?arr)?|"
    r"association for computational linguistics)(?![a-z0-9])|计算语言学协会"
)
ACL_CLAUSE = re.compile(r"[^,.;:?!，。；：！？\n]+")
WRITING_ACTION = re.compile(r"写|起草|撰写|修改|润色|组织|扩展|\b(?:writ(?:e|ing)|draft(?:ing)?|revis(?:e|ing))\b")
WRITING_INPUT = re.compile(r"(?:根据|基于|依据|结合|参考|利用).*?(?=改写|重写|撰写|起草|写)")
ANALYSIS_ACTION = re.compile(r"(?:逐[句段节行]|[帮请]我)分析(?!实验结果|结果)|分析(?=这|该|一下)")


@dataclass(frozen=True)
class Entry:
    id: str
    title: str
    summary: str | None = None
    references: tuple[str, ...] = ()

    def describe(self) -> dict:
        return {"id": self.id, "title": self.title}


@dataclass(frozen=True)
class AclGuidance:
    section: str | None = None
    example: str | None = None

    @property
    def path(self) -> str:
        return f"{ACL_FOLDER}/sections/{self.section}.md" if self.section else f"{ACL_FOLDER}/guide.md"


@dataclass(frozen=True)
class Route:
    assistant: Entry
    skill: Entry | None = None
    module: Entry | None = None
    acl: AclGuidance | None = None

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
        if self.acl:
            paths.append(self.acl.path)
        if self.module and references:
            paths.extend(f"{folder}/references/{name}" for name in self.module.references)
        if self.acl and self.acl.example:
            paths.append(f"{ACL_FOLDER}/examples/{self.acl.example}.md")
        return paths

    def describe(self) -> dict:
        description = {
            "assistant": self.assistant.describe(),
            "skill": self.skill.describe() if self.skill else None,
            "module": self.module.describe() if self.module else None,
            "summary": self.target.summary,
            "paths": self.paths(),
        }
        if self.acl:
            description["acl"] = {"section": self.acl.section, "example": self.acl.example}
        return description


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


def _phrase_pattern(phrase: str) -> str:
    left = r"(?<![a-z0-9])" if phrase[0].isascii() and phrase[0].isalnum() else ""
    right = r"(?![a-z0-9])" if phrase[-1].isascii() and phrase[-1].isalnum() else ""
    return left + re.escape(phrase) + right


def _contains(query: str, phrase: str) -> bool:
    return bool(re.search(_phrase_pattern(phrase), query))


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


def validate_acl_index(data: dict, module_ids: set[str]) -> dict:
    def valid_list(values):
        return isinstance(values, list) and values and all(
            isinstance(value, str) and _normalize(value) for value in values
        ) and len({_normalize(value) for value in values}) == len(values)

    if not isinstance(data, dict):
        raise ValueError(f"{ACL_INDEX_PATH}: expected an object")
    for key in ("manuscript", "whole_manuscript", "submission_check", "examples"):
        if not valid_list(data.get(key)):
            raise ValueError(f"{ACL_INDEX_PATH}: invalid {key} list")
    if any(not _valid_name(example, SLUG) for example in data["examples"]):
        raise ValueError(f"{ACL_INDEX_PATH}: invalid example ID")
    sections = data.get("sections")
    if not isinstance(sections, dict) or not sections:
        raise ValueError(f"{ACL_INDEX_PATH}: expected sections")
    modules = set()
    aliases = set()
    for section, info in sections.items():
        if not _valid_name(section, SLUG) or not isinstance(info, dict) or not valid_list(info.get("aliases")):
            raise ValueError(f"{ACL_INDEX_PATH}: invalid section {section}")
        module = info.get("module")
        if module is not None and (not isinstance(module, str) or module not in module_ids or module in modules):
            raise ValueError(f"{ACL_INDEX_PATH}: invalid module for {section}")
        if module:
            modules.add(module)
        section_aliases = {_normalize(alias) for alias in info["aliases"]}
        if aliases & section_aliases:
            raise ValueError(f"{ACL_INDEX_PATH}: duplicate aliases for {section}")
        aliases.update(section_aliases)
    return data


def _acl_sections(query: str, sections: dict) -> list[str]:
    spans = [
        (section, occurrence.start(), occurrence.end())
        for section, info in sections.items()
        for alias in info["aliases"]
        for occurrence in re.finditer(_phrase_pattern(_normalize(alias)), query)
    ]
    # Keep a specific phrase such as "实验结果分析" instead of its shorter section names.
    return list(dict.fromkeys(
        section for section, start, end in spans
        if not any(
            start >= other_start and end <= other_end and (other_start, other_end) != (start, end)
            for _, other_start, other_end in spans
        )
    ))


def _acl_task_sections(query: str, sections: dict) -> tuple[list[str], bool]:
    clauses = ACL_CLAUSE.findall(query)
    prose_request = bool(WRITING_ACTION.search(query))
    action_clauses = [clause for clause in clauses if WRITING_ACTION.search(clause) or ANALYSIS_ACTION.search(clause)]
    for context in (action_clauses, clauses):
        # An action clause can name source sections before the requested draft.
        focused = "，".join(ANALYSIS_ACTION.sub("", WRITING_INPUT.sub("", clause)) for clause in context)
        selected = _acl_sections(focused, sections)
        if selected:
            return selected, prose_request
    return [], prose_request


def _acl_scope(route: Route | None) -> bool:
    if route is None:
        return True
    scope = route.qualified_id
    return scope in ("writing", DRAFTING_ID) or scope.startswith(DRAFTING_ID + "/")


def _matches_any(query: str, aliases: list[str]) -> bool:
    return any(_contains(query, _normalize(alias)) for alias in aliases)


def _acl_routes(
    query: str, scope: Route | None, natural: list[Route], routes: dict[str, Route],
    index: dict, *, scoped_target: str | None,
) -> list[Route]:
    sections = index["sections"]
    drafting = routes[DRAFTING_ID]
    manuscript = _matches_any(query, index["manuscript"])
    if scoped_target:
        selected = [
            section for section, info in sections.items()
            if scoped_target in {section, *(_normalize(alias) for alias in info["aliases"])}
        ]
    elif scope and scope.module:
        selected = [section for section, info in sections.items() if info.get("module") == scope.module.id]
        if not selected:
            return [replace(scope, acl=AclGuidance())] if scope.module.id == WHOLE_MANUSCRIPT_MODULE else []
    else:
        if (not scope or not scope.skill) and _matches_any(query, index["submission_check"]):
            return [routes[SUBMISSION_CHECK_ID]]
        selected, writing = _acl_task_sections(query, sections)
        for candidate in natural:
            if not candidate.skill or candidate.skill.id == "paper-drafting":
                continue
            if candidate.assistant.id == "experiments" and selected and (writing or manuscript and not candidate.module):
                continue
            return []
        if _matches_any(query, index["whole_manuscript"]):
            return [replace(drafting, acl=AclGuidance())]

    if selected:
        return [
            replace(
                routes[f"{DRAFTING_ID}/{sections[section]['module']}"] if sections[section].get("module") else drafting,
                acl=AclGuidance(section=section),
            )
            for section in selected
        ]
    if not scoped_target and (scope and scope.skill or manuscript):
        return [replace(drafting, acl=AclGuidance())]
    return []


def route_request(
    request: str, *, root: Path = ROOT, load: bool = False, references: bool = False, example: str | None = None
) -> dict:
    """Return the route, candidate routes, or a miss along with the files actually read."""
    if references and not load:
        raise ValueError("references requires load")
    if example is not None:
        if not load:
            raise ValueError("example requires load")
        if not _valid_name(example, SLUG):
            raise ValueError(f"invalid ACL example ID: {example!r}")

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
    scope = matches[0] if len(matches) == 1 else None
    acl_venue = bool(ACL_VENUE.search(remainder)) and len(matches) < 2 and _acl_scope(scope)
    natural_query = _normalize(ACL_VENUE.sub(" ", remainder)) if acl_venue else remainder
    search_routes = []
    scoped_target = None
    if remainder and not matches:
        search_routes = routes
    elif remainder and len(matches) == 1 and not matches[0].module:
        prefix = matches[0].qualified_id + "/"
        search_routes = [route for route in routes if route.qualified_id.startswith(prefix)]
        target_match = SCOPED_TARGET.match(remainder)
        if target_match:
            target = _normalize(target_match.group(1))
            matches = [
                route for route in search_routes if target in (route.target.id, _normalize(route.target.title))
            ]
            search_routes = []
            if acl_venue and scope.qualified_id in ("writing", DRAFTING_ID):
                if matches:
                    scope = matches[0]
                    acl_venue = _acl_scope(scope)
                else:
                    scoped_target = _normalize(ACL_VENUE.sub(" ", target)) or target
            elif not matches:
                result["unknown_ids"] = [target]
    natural = []
    if search_routes:
        terms = json.loads(_read(root, TERMS_PATH))
        result["metadata_paths"].append(TERMS_PATH)
        if acl_venue:
            for module_id, aliases in terms.get("_acl", {}).items():
                terms[module_id] = terms.get(module_id, []) + aliases
        natural = _natural_routes(natural_query, search_routes, terms)
        matches = natural or matches
    if acl_venue:
        by_id = {route.qualified_id: route for route in routes}
        module_ids = {route.target.id for route in routes if route.qualified_id.startswith(DRAFTING_ID + "/")}
        index = validate_acl_index(json.loads(_read(root, ACL_INDEX_PATH)), module_ids)
        result["metadata_paths"].append(ACL_INDEX_PATH)
        acl_matches = _acl_routes(natural_query, scope, natural, by_id, index, scoped_target=scoped_target)
        matches = acl_matches or matches
        if scoped_target and not matches:
            result["unknown_ids"] = [target]
    if len(matches) > 1:
        result["status"] = "ambiguous"
        result["candidates"] = [route.describe() for route in matches]
    elif matches:
        route = matches[0]
        if example is not None:
            if not route.acl:
                raise ValueError("example requires an ACL writing route")
            if example not in index["examples"]:
                raise ValueError(f"unknown ACL example ID: {example!r}")
            route = replace(route, acl=replace(route.acl, example=example))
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
    parser.add_argument("--example", metavar="ID", help="同时输出一篇指定的 ACL 案例，需要 --load")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args(argv)
    if args.references and not args.load:
        parser.error("--references requires --load")
    if args.example is not None and not args.load:
        parser.error("--example requires --load")
    try:
        result = route_request(args.request, load=args.load, references=args.references, example=args.example)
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
