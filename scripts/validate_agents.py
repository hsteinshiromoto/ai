#!/usr/bin/env python3
"""Validate the persona files in agents/ against the repository conventions.

Run it with no arguments to check the repository, or with --self-test to check
the checker:

    python3 scripts/validate_agents.py
    python3 scripts/validate_agents.py --self-test
"""

from __future__ import annotations

import sys
from pathlib import Path

# Every persona carries these. The list is the intersection of the headings
# present in all 22 files, not an aspiration: a heading nothing uses is not a
# convention.
REQUIRED_SECTIONS: tuple[str, ...] = (
    "## Persona",
    "## Beliefs",
    "## How you work",
    "## Shared workspace",
    "## When information is missing",
    "## Reply format",
    "## Writing style",
)

# /workflow branches on these agents' output, so the section is a contract.
GATE_SECTIONS: dict[str, str] = {
    "software-architect": "## Verdict",
    "code-reviewer": "## Verdict",
    "qa-engineer": "## Verdict",
    "product-manager": "## Triage",
}


def read_frontmatter(text: str) -> dict[str, str]:
    """Return the YAML frontmatter of a persona as flat key to value pairs.

    Only top level `key: value` lines are read. The personas use no nested
    frontmatter, so a YAML parser would be a dependency for nothing.

    Args:
        text: The full contents of a persona file.

    Returns:
        The frontmatter keys and their unquoted values. Empty when the file
        opens with no `---` delimiter.

    Example:
        >>> read_frontmatter("---\\nname: tech-lead\\n---\\n# Tech lead\\n")
        {'name': 'tech-lead'}
    """
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if line.startswith((" ", "-")) or ":" not in line:
            continue
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields


def check_persona(path: Path, seen: dict[str, Path]) -> list[str]:
    """Return the convention failures of one persona file.

    Args:
        path: The persona file to check.
        seen: Names already taken, mapped to the file that took them. Updated
            in place so the caller can detect duplicates across the repository.

    Returns:
        One message per failure, empty when the file passes.

    Example:
        >>> check_persona(Path("agents/product-team/tech-lead.md"), {})
        []
    """
    text = path.read_text(encoding="utf-8")
    fields = read_frontmatter(text)
    failures: list[str] = []

    name = fields.get("name", "")
    if not name:
        failures.append("no name in the frontmatter")
    else:
        if name != path.stem:
            failures.append(f"name '{name}' does not match the filename '{path.stem}'")
        if name in seen:
            failures.append(f"name '{name}' is already used by {seen[name]}")
        seen[name] = path

    if not fields.get("description"):
        failures.append("no description in the frontmatter")

    for section in REQUIRED_SECTIONS:
        if section not in text:
            failures.append(f"missing section '{section}'")

    gate = GATE_SECTIONS.get(name)
    if gate and gate not in text:
        failures.append(f"missing section '{gate}', which /workflow branches on")

    return failures


def main() -> int:
    """Check every persona and report the failures.

    Returns:
        0 when every persona passes, 1 otherwise.
    """
    root = Path(__file__).resolve().parent.parent
    paths = sorted(p for p in root.glob("agents/*/*.md") if p.name != "README.md")
    if not paths:
        print("no persona files found under agents/", file=sys.stderr)
        return 1

    seen: dict[str, Path] = {}
    failed = 0
    for path in paths:
        failures = check_persona(path, seen)
        if failures:
            failed += 1
            for failure in failures:
                print(f"{path.relative_to(root)}: {failure}", file=sys.stderr)

    if failed:
        print(f"\n{failed} of {len(paths)} personas failed", file=sys.stderr)
        return 1
    return 0


def self_test() -> int:
    """Check the checker against a good file and three broken ones.

    Returns:
        0 when every assertion holds.
    """
    import tempfile

    good = (
        "---\nname: tech-lead\ndescription: A persona.\n---\n"
        + "\n".join(REQUIRED_SECTIONS)
        + "\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "tech-lead.md"

        path.write_text(good, encoding="utf-8")
        assert check_persona(path, {}) == [], "a complete persona must pass"

        assert read_frontmatter("# no frontmatter\n") == {}
        assert read_frontmatter(good)["name"] == "tech-lead"

        path.write_text(good.replace("## Beliefs\n", ""), encoding="utf-8")
        assert any("## Beliefs" in f for f in check_persona(path, {}))

        path.write_text(good.replace("tech-lead", "other-name", 1), encoding="utf-8")
        assert any("does not match" in f for f in check_persona(path, {}))

        path.write_text(good, encoding="utf-8")
        taken = {"tech-lead": Path("elsewhere.md")}
        assert any("already used" in f for f in check_persona(path, taken))

    print("self-test passed")
    return 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
