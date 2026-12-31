"""Validate repository structure with Python 3 and PyYAML."""

import json
import posixpath
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

if __package__:
    from .route import ACL_FOLDER, ACL_INDEX_PATH, validate_acl_index
else:
    from route import ACL_FOLDER, ACL_INDEX_PATH, validate_acl_index

try:
    import yaml
except ModuleNotFoundError as error:
    if error.name != "yaml":
        raise
    raise SystemExit("Install PyYAML with: python -m pip install PyYAML") from error


ROOT = Path(__file__).resolve().parents[1]
ASSISTANT_COUNTS = {
    "writing": (5, 15),
    "ip": (3, 10),
    "figures": (5, 12),
    "slides": (3, 10),
    "literature": (4, 8),
    "experiments": (5, 10),
    "grants": (2, 5),
}
LEGACY_FIXTURE_NAMES = {
    "academic-paper-review": "paper-review-abstract-only",
    "experiment-matrix": "experiment-matrix-metric-drift",
    "hypothesis-research-loop": "hypothesis-loop-unapproved",
    "iclr-red-team": "iclr-red-team-unsupported-claim",
    "novelty-red-team": "novelty-red-team-close-overlap",
    "paper-search-pro": "paper-search-pro-standard",
    "research-thesis": "research-thesis-no-comparator",
    "research-writing-and-rebuttal": "writing-rebuttal-missing-evidence",
    "statistical-result-analysis": "statistical-analysis-paired",
    "systematic-literature-review": "slr-incomplete-screening",
}
ACL_SECTIONS = {
    "abstract", "introduction", "related-work", "methods", "experiments", "results",
    "analysis", "conclusion", "limitations", "appendix",
}
ACL_EXAMPLES = {"humor", "backpack", "impossible"}
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
SKILL_PATH = re.compile(rf"skills/{SLUG}/SKILL\.md")
WORKFLOW_PATH = re.compile(rf"skills/{SLUG}/modules/({SLUG})/workflow\.md")
FIXTURE_PATH = re.compile(rf"fixtures/{SLUG}\.md")
LINK_DESTINATION = r'(?:<([^>\n]+)>|([^\s)]+))'
INLINE_LINK = re.compile(r"(?<!\\)\]\(\s*" + LINK_DESTINATION)
REFERENCE_LINK = re.compile(r"^ {0,3}\[[^]]+\]:\s*" + LINK_DESTINATION)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(`+).*?\1")
PROMPT_REF = re.compile(rf"\$({SLUG})(?![a-zA-Z0-9_-])")


class UniqueKeyLoader(yaml.SafeLoader):
    """Reject repeated YAML keys that could hide incorrect metadata."""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep=deep)
        if len(mapping) != len(node.value):
            raise yaml.constructor.ConstructorError(
                None, None, "duplicate YAML mapping key", node.start_mark
            )
        return mapping


def read_text(path, errors):
    try:
        return (ROOT / path).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError):
        errors.append(f"{path}: could not read a UTF-8 file")
        return ""


def read_mapping(text, path, errors):
    try:
        data = yaml.load(text, Loader=UniqueKeyLoader)
    except yaml.YAMLError as error:
        errors.append(f"{path}: invalid YAML ({error})")
        return {}
    if not isinstance(data, dict):
        errors.append(f"{path}: expected a YAML mapping")
        return {}
    return data


def require_string(data, key, path, errors):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        errors.append(f"{path}: missing or empty string field {key}")
        return ""
    return value


def check_workflow(path, slug, records, errors):
    source = read_text(path, errors)
    front_matter = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", source, re.S)
    if front_matter is None:
        errors.append(f"{path}: expected YAML front matter")
        return
    metadata = read_mapping(front_matter[1], path, errors)
    name = require_string(metadata, "name", path, errors)
    description = require_string(metadata, "description", path, errors)
    if name and name != slug:
        errors.append(f"{path}: name {name!r} must match directory {slug!r}")
    if name:
        records["name"].setdefault(name, []).append(path)
    if description:
        if len(description) > 1024:
            errors.append(f"{path}: description exceeds 1024 characters")
        records["description"].setdefault(" ".join(description.split()), []).append(path)
    body = source[front_matter.end():].strip()
    body = re.sub(r"\A#[ \t]+[^\n]*(?:\n|\Z)", "", body)
    normalized = " ".join(body.split())
    if not normalized:
        errors.append(f"{path}: missing workflow body")
    else:
        records["workflow body"].setdefault(normalized, []).append(path)


def check_agent(directory, slug, errors):
    agent_path = f"{directory}/agents/openai.yaml"
    agent = read_mapping(read_text(agent_path, errors), agent_path, errors)
    interface = agent.get("interface")
    if not isinstance(interface, dict):
        errors.append(f"{agent_path}: expected an interface mapping")
        return
    require_string(interface, "display_name", agent_path, errors)
    require_string(interface, "short_description", agent_path, errors)
    prompt = require_string(interface, "default_prompt", agent_path, errors)
    if prompt and set(PROMPT_REF.findall(prompt)) != {slug}:
        errors.append(f"{agent_path}: default_prompt must reference ${slug}")


def markdown_lines(source):
    """Yield authored Markdown outside fenced code blocks."""
    fence = ""
    for number, line in enumerate(source.splitlines(), 1):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = ""
        elif marker:
            fence = marker[1]
        else:
            yield number, line


def inline_destinations(line):
    return [match[1] or match[2] for match in INLINE_LINK.finditer(INLINE_CODE.sub("", line))]


def check_links(path, source, known_paths, errors):
    links = {}
    for number, line in markdown_lines(source):
        destinations = inline_destinations(line)
        reference = REFERENCE_LINK.match(line)
        if reference:
            destinations.append(reference[1] or reference[2])
        for target in destinations:
            normalized = check_link(path, number, target, known_paths, errors)
            if normalized:
                links.setdefault(number, []).append(normalized)
    return links


def check_link(path, number, target, known_paths, errors):
    location = f"{path}:{number}"
    try:
        url = urlsplit(target)
    except ValueError:
        errors.append(f"{location}: invalid Markdown link: {target}")
        return
    relative = unquote(url.path)
    if (
        target.startswith(("/", "\\"))
        and not target.startswith("//")
        or re.match(r"^[a-z]:", target, re.I)
        or re.match(r"^[a-z]:", relative, re.I)
        or url.scheme == "file"
        or "\\" in relative
        or relative.startswith("/") and not (url.scheme or url.netloc)
    ):
        errors.append(f"{location}: local Markdown link must be portable: {target}")
        return
    if url.scheme or url.netloc or not relative:
        return
    normalized = posixpath.normpath(posixpath.join(posixpath.dirname(path), relative))
    if normalized not in known_paths:
        errors.append(f"{location}: unresolved relative Markdown link: {target}")
    elif not (ROOT / normalized).resolve().is_relative_to(ROOT):
        errors.append(f"{location}: Markdown link leaves the repository: {target}")
    else:
        return normalized


def check_coverage(label, entries, expected, errors):
    counts = Counter(entries)
    expected = set(expected)
    for entry, count in sorted(counts.items()):
        if count > 1:
            errors.append(f"{label}: duplicate entry for {entry}")
    for entry in sorted(expected - counts.keys()):
        errors.append(f"{label}: missing entry for {entry}")
    for entry in sorted(counts.keys() - expected):
        errors.append(f"{label}: unexpected entry for {entry}")


def unique_json_mapping(pairs):
    mapping = dict(pairs)
    if len(mapping) != len(pairs):
        raise ValueError("duplicate JSON mapping key")
    return mapping


def require_list(data, key, path, errors):
    items = data.get(key)
    if not isinstance(items, list) or not items:
        errors.append(f"{path}: expected a nonempty {key} array")
        return []
    return items


def catalog_items(data, key, path, errors):
    for index, item in enumerate(require_list(data, key, path, errors)):
        location = f"{path}.{key}[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{location}: expected an object")
            continue
        slug = require_string(item, "id", location, errors)
        require_string(item, "title", location, errors)
        if re.fullmatch(SLUG, slug) is None or len(slug) > 64:
            errors.append(f"{location}: invalid id {slug!r}")
            continue
        yield slug, item, location


def read_catalog(errors):
    path = "catalog.json"
    try:
        data = json.loads(read_text(path, errors), object_pairs_hook=unique_json_mapping)
    except ValueError as error:
        errors.append(f"{path}: invalid JSON ({error})")
        data = {}
    if not isinstance(data, dict):
        errors.append(f"{path}: expected an object")
        data = {}

    assistants, skills, workflows = {}, {}, {}
    assistant_ids, skill_ids, module_ids = [], [], []
    for assistant_id, assistant, assistant_location in catalog_items(data, "assistants", path, errors):
        assistant_ids.append(assistant_id)
        assistant_skills = assistants.setdefault(assistant_id, [])
        assistant_modules = []
        for skill_id, skill, skill_location in catalog_items(assistant, "skills", assistant_location, errors):
            skill_ids.append(skill_id)
            assistant_skills.append(skill_id)
            skill_modules = skills.setdefault(skill_id, [])
            for module_id, module, location in catalog_items(skill, "modules", skill_location, errors):
                module_ids.append(module_id)
                assistant_modules.append(module_id)
                skill_modules.append(module_id)
                require_string(module, "summary", location, errors)
                references = require_list(module, "references", location, errors)
                valid_references = [
                    name for name in references
                    if isinstance(name, str) and re.fullmatch(rf"{SLUG}\.md", name)
                ]
                if len(references) != len(valid_references):
                    errors.append(f"{location}: references must contain local Markdown filenames")
                directory = f"skills/{skill_id}/modules/{module_id}"
                workflows[directory] = valid_references

        if assistant_id in ASSISTANT_COUNTS:
            expected_skills, expected_modules = ASSISTANT_COUNTS[assistant_id]
            if len(assistant_skills) != expected_skills or len(assistant_modules) != expected_modules:
                errors.append(
                    f"{assistant_location}: {assistant_id} requires {expected_skills} skills and "
                    f"{expected_modules} modules, found {len(assistant_skills)} skills and "
                    f"{len(assistant_modules)} modules"
                )

    check_coverage(path, assistant_ids, ASSISTANT_COUNTS, errors)
    all_ids = assistant_ids + skill_ids + module_ids
    for slug, count in sorted(Counter(all_ids).items()):
        if count > 1:
            errors.append(f"{path}: duplicate id {slug}")
    return assistants, skills, workflows


def children(path, predicate):
    return [
        child.name for child in (ROOT / path).glob("*")
        if not child.name.startswith(".") and predicate(child)
    ]


def check_document_rows(path, markdown, links, workflows, errors, *, matrix=False):
    rows, fixtures = [], []
    for number, line in markdown_lines(markdown.get(path, "")):
        if not line.lstrip().startswith("|"):
            continue
        targets = links.get(path, {}).get(number, [])
        methods = [target for target in targets if WORKFLOW_PATH.fullmatch(target)]
        cases = [target for target in targets if FIXTURE_PATH.fullmatch(target)] if matrix else []
        if not methods and not cases:
            continue
        if len(methods) != 1 or (matrix and len(cases) != 1):
            expected = "one module workflow and one fixture" if matrix else "one module workflow"
            errors.append(f"{path}:{number}: expected {expected}")
            continue
        workflow = methods[0]
        rows.append(workflow)
        if matrix:
            slug = WORKFLOW_PATH.fullmatch(workflow)[1]
            expected = f"fixtures/{LEGACY_FIXTURE_NAMES.get(slug, slug)}.md"
            fixture = cases[0]
            if fixture != expected:
                errors.append(f"{path}:{number}: {slug} must link to {expected}")
            fixtures.append(fixture)

    check_coverage(path, rows, workflows, errors)
    return fixtures


def read_markdown(errors):
    known_paths = {"."}
    markdown = {}
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if any(component.startswith(".") for component in relative.parts):
            continue
        portable = relative.as_posix()
        known_paths.add(portable)
        if path.suffix.lower() == ".md" and path.is_file():
            markdown[portable] = read_text(portable, errors)
    links = {
        path: check_links(path, source, known_paths, errors)
        for path, source in sorted(markdown.items())
    }
    return markdown, links


def check_navigation(path, pattern, expected, links, errors):
    destinations = {
        target for row in links.get(path, {}).values()
        for target in row if pattern.fullmatch(target)
    }
    check_coverage(f"{path} links", destinations, expected, errors)


def check_structure(assistants, skills, modules, markdown, links, errors):
    check_coverage(
        "assistants/", children("assistants", Path.is_file),
        [f"{slug}.md" for slug in assistants], errors,
    )
    check_coverage("skills/", children("skills", Path.is_dir), skills, errors)
    skill_paths = [path for path in markdown if posixpath.basename(path).lower() == "skill.md"]
    check_coverage(
        "SKILL.md entry points", skill_paths, [f"skills/{skill}/SKILL.md" for skill in skills], errors,
    )

    for assistant, assistant_skills in assistants.items():
        check_navigation(
            f"assistants/{assistant}.md", SKILL_PATH,
            [f"skills/{skill}/SKILL.md" for skill in assistant_skills], links, errors,
        )

    records = {key: {} for key in ("name", "description", "workflow body")}
    for skill, skill_modules in skills.items():
        directory = f"skills/{skill}"
        path = f"{directory}/SKILL.md"
        check_workflow(path, skill, records, errors)
        check_agent(directory, skill, errors)
        check_coverage(
            f"{directory}/modules/", children(f"{directory}/modules", Path.is_dir), skill_modules, errors,
        )
        check_navigation(
            path, WORKFLOW_PATH, [f"{directory}/modules/{slug}/workflow.md" for slug in skill_modules],
            links, errors,
        )

    for directory, references in modules.items():
        slug = posixpath.basename(directory)
        path = f"{directory}/workflow.md"
        check_workflow(path, slug, records, errors)
        check_agent(directory, slug, errors)
        reference_dir = f"{directory}/references"
        check_coverage(f"{reference_dir}/", references, children(reference_dir, Path.is_file), errors)
        check_navigation(
            path, re.compile(rf"{re.escape(reference_dir)}/{SLUG}\.md"),
            [f"{reference_dir}/{name}" for name in references], links, errors,
        )

    for label, entries in records.items():
        for paths in entries.values():
            if len(paths) > 1:
                errors.append(f"skills/: duplicate {label}: {', '.join(paths)}")


def check_fixtures(fixtures, markdown, errors):
    expected = [path for path in markdown if FIXTURE_PATH.fullmatch(path)]
    check_coverage("evaluations/matrix.md fixtures", fixtures, expected, errors)
    for fixture in sorted(set(fixtures)):
        headings = Counter(line.rstrip() for _, line in markdown_lines(markdown.get(fixture, "")))
        for heading in ("## 成功", "## 边界"):
            if headings[heading] != 1:
                errors.append(f"{fixture}: expected one {heading} heading")


def check_acl(skills, markdown, errors):
    try:
        index = validate_acl_index(
            json.loads(read_text(ACL_INDEX_PATH, errors), object_pairs_hook=unique_json_mapping),
            set(skills.get("paper-drafting", [])),
        )
    except (TypeError, ValueError) as error:
        errors.append(f"{ACL_INDEX_PATH}: invalid routing metadata ({error})")
        return
    check_coverage(f"{ACL_INDEX_PATH} sections", index["sections"].keys(), ACL_SECTIONS, errors)
    check_coverage(f"{ACL_INDEX_PATH} examples", index["examples"], ACL_EXAMPLES, errors)
    paths = [f"{ACL_FOLDER}/guide.md"]
    paths += [f"{ACL_FOLDER}/sections/{section}.md" for section in index["sections"]]
    paths += [f"{ACL_FOLDER}/examples/{example}.md" for example in index["examples"]]
    content_paths = [path for path in markdown if path.startswith(ACL_FOLDER + "/")]
    check_coverage(f"{ACL_FOLDER}/ Markdown", content_paths, paths, errors)
    for path in content_paths:
        if not markdown[path].strip():
            errors.append(f"{path}: missing ACL guidance body")


def main():
    errors = []
    assistants, skills, modules = read_catalog(errors)
    markdown, links = read_markdown(errors)
    check_structure(assistants, skills, modules, markdown, links, errors)
    check_acl(skills, markdown, errors)
    workflow_paths = [f"{directory}/workflow.md" for directory in modules]
    check_document_rows("docs/catalog.md", markdown, links, workflow_paths, errors)
    fixtures = check_document_rows(
        "evaluations/matrix.md", markdown, links, workflow_paths, errors, matrix=True
    )
    check_fixtures(fixtures, markdown, errors)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        print(f"Validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print(
        f"Validated {len(assistants)} assistants, {len(skills)} skills, "
        f"{len(modules)} modules, and {len(fixtures)} fixtures."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
