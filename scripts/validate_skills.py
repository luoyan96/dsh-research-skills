"""Validate repository structure with Python 3 and PyYAML."""

import posixpath
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ModuleNotFoundError as error:
    if error.name != "yaml":
        raise
    raise SystemExit("Install PyYAML with: python -m pip install PyYAML") from error


ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {
    "论文写作": 15,
    "专利与软著": 10,
    "科研绘图": 12,
    "科研汇报与PPT": 10,
    "文献调研": 8,
    "实验研究": 10,
    "基金申报": 5,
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
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
SKILL_LINK = re.compile(rf"\[[^]]+\]\(\.\./skills/({SLUG})/SKILL\.md\)")
FIXTURE_LINK = re.compile(rf"\[[^]]+\]\(\.\./(fixtures/{SLUG}\.md)\)")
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


def check_skill(slug, names, descriptions, bodies, errors):
    skill_path = f"skills/{slug}/SKILL.md"
    if re.fullmatch(SLUG, slug) is None or len(slug) > 64:
        errors.append(f"{skill_path}: invalid skill directory name")
    source = read_text(skill_path, errors)
    front_matter = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", source, re.S)
    if front_matter is None:
        errors.append(f"{skill_path}: expected YAML front matter")
    else:
        metadata = read_mapping(front_matter[1], skill_path, errors)
        name = require_string(metadata, "name", skill_path, errors)
        description = require_string(metadata, "description", skill_path, errors)
        if name and name != slug:
            errors.append(f"{skill_path}: name {name!r} must match directory {slug!r}")
        if name:
            names.setdefault(name, []).append(slug)
        if description:
            if len(description) > 1024:
                errors.append(f"{skill_path}: description exceeds 1024 characters")
            descriptions.setdefault(" ".join(description.split()), []).append(slug)
        body = source[front_matter.end():].strip()
        body = re.sub(r"\A#[ \t]+[^\n]*(?:\n|\Z)", "", body)
        normalized = " ".join(body.split())
        if not normalized:
            errors.append(f"{skill_path}: missing workflow body")
        else:
            bodies.setdefault(normalized, []).append(slug)

    agent_path = f"skills/{slug}/agents/openai.yaml"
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


def check_links(path, source, known_paths, errors):
    for number, line in markdown_lines(source):
        inline = INLINE_LINK.finditer(INLINE_CODE.sub("", line))
        reference = REFERENCE_LINK.match(line)
        destinations = [match[1] or match[2] for match in inline]
        if reference:
            destinations.append(reference[1] or reference[2])
        for target in destinations:
            check_link(path, number, target, known_paths, errors)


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


def check_coverage(label, entries, slugs, errors):
    for slug, count in sorted(Counter(entries).items()):
        if count > 1:
            errors.append(f"{label}: duplicate entry for {slug}")
    for slug in sorted(slugs - set(entries)):
        errors.append(f"{label}: missing entry for {slug}")
    for slug in sorted(set(entries) - slugs):
        errors.append(f"{label}: no skill directory for {slug}")


def check_catalog(source, slugs, errors):
    filename = "docs/catalog.md"
    categories = {}
    current = ""
    for number, line in markdown_lines(source):
        if line.startswith("## "):
            heading = re.fullmatch(r"## (.+)（([0-9]+)）\s*", line)
            current = heading[1] if heading and heading[1] in CATEGORIES else ""
            if not current:
                errors.append(f"{filename}:{number}: unknown category heading")
            elif current in categories:
                errors.append(f"{filename}:{number}: duplicate category {current}")
            else:
                categories[current] = []
            if current and int(heading[2]) != CATEGORIES[current]:
                errors.append(f"{filename}:{number}: category count does not match scope")
        links = SKILL_LINK.findall(line) if line.startswith("|") else []
        if links and (not current or len(links) != 1 or set(PROMPT_REF.findall(line)) != set(links)):
            errors.append(f"{filename}:{number}: expected one skill and matching invocation")
        if current:
            categories[current].extend(links)

    for category, count in CATEGORIES.items():
        found = len(categories.get(category, []))
        if found != count:
            errors.append(f"{filename}: {category} requires {count} skills, found {found}")
    check_coverage(filename, [slug for rows in categories.values() for slug in rows], slugs, errors)
    return categories


def check_matrix(source, categories, slugs, markdown, errors):
    filename = "evaluations/matrix.md"
    matrix_rows = {category: [] for category in CATEGORIES}
    rows = []
    fixtures = set()
    current = ""
    for number, line in markdown_lines(source):
        if line.startswith("## "):
            current = line[3:].strip()
        if not line.startswith("|"):
            continue
        skills = SKILL_LINK.findall(line)
        linked_fixtures = FIXTURE_LINK.findall(line)
        if not skills and not linked_fixtures:
            continue
        if len(skills) != 1 or len(linked_fixtures) != 1 or current not in matrix_rows:
            errors.append(f"{filename}:{number}: expected one skill and one fixture in a category")
            continue
        slug, fixture = skills[0], linked_fixtures[0]
        expected = LEGACY_FIXTURE_NAMES.get(slug, slug)
        if fixture != f"fixtures/{expected}.md":
            errors.append(f"{filename}:{number}: {slug} must link to fixtures/{expected}.md")
        rows.append(slug)
        matrix_rows[current].append(slug)
        if fixture in fixtures:
            errors.append(f"{filename}:{number}: fixture is reused: {fixture}")
        fixtures.add(fixture)
        fixture_source = markdown.get(fixture, "")
        for heading in ("## 成功", "## 边界"):
            matches = sum(line.rstrip() == heading for _, line in markdown_lines(fixture_source))
            if matches != 1:
                errors.append(f"{fixture}: expected one {heading} heading")

    for category, expected in categories.items():
        if set(expected) != set(matrix_rows[category]):
            errors.append(f"{filename}: {category} skill entries differ from the catalog")
    check_coverage(filename, rows, slugs, errors)
    return len(fixtures)


def main():
    errors = []
    directories = sorted(path.name for path in (ROOT / "skills").glob("*") if path.is_dir())
    expected_count = sum(CATEGORIES.values())
    if len(directories) != expected_count:
        errors.append(f"skills/: expected {expected_count} directories, found {len(directories)}")

    names, descriptions, bodies = {}, {}, {}
    for slug in directories:
        check_skill(slug, names, descriptions, bodies, errors)
    for label, records in (
        ("duplicate name", names),
        ("duplicate description", descriptions),
        ("duplicate workflow body", bodies),
    ):
        for slugs in records.values():
            if len(slugs) > 1:
                errors.append(f"skills/: {label}: {', '.join(slugs)}")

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
    for path, source in sorted(markdown.items()):
        check_links(path, source, known_paths, errors)

    expected_slugs = set(directories)
    categories = check_catalog(markdown.get("docs/catalog.md", ""), expected_slugs, errors)
    fixture_count = check_matrix(
        markdown.get("evaluations/matrix.md", ""), categories, expected_slugs, markdown, errors
    )
    if errors:
        print("\n".join(errors), file=sys.stderr)
        print(f"Validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print(
        f"Validated {len(directories)} skills, {len(categories)} categories, "
        f"and {fixture_count} fixtures."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
