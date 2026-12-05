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

import yaml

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

# /workflow and /home-design branch on these agents' output, so the section is
# a contract.
GATE_SECTIONS: dict[str, str] = {
    "software-architect": "## Verdict",
    "code-reviewer": "## Verdict",
    "qa-engineer": "## Verdict",
    "product-manager": "## Triage",
    "interior-designer": "## Verdict",
    "handyperson": "## Verdict",
    "home-compliance-advisor": "## Verdict",
}


def read_frontmatter(text: str) -> dict[str, str]:
    """Return the YAML frontmatter of a persona as flat key to value pairs.

    Args:
        text: The full contents of a persona file.

    Returns:
        The frontmatter keys and their values, as strings. Empty when the file
        opens with no `---` delimiter.

    Raises:
        ValueError: The frontmatter is not valid YAML. An unquoted value that
            holds a colon and a space does this. Claude Code tolerates it and
            Vale stops with exit code 2, so only a real parser catches it.

    Example:
        >>> read_frontmatter("---\\nname: tech-lead\\n---\\n# Tech lead\\n")
        {'name': 'tech-lead'}
    """
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    try:
        parsed = yaml.safe_load(text[4:end])
    except yaml.YAMLError as error:
        raise ValueError(str(error).replace("\n", " ")) from error
    if not isinstance(parsed, dict):
        raise ValueError("the frontmatter is not a mapping")
    return {str(key): "" if value is None else str(value) for key, value in parsed.items()}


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
    try:
        fields = read_frontmatter(text)
    except ValueError as error:
        return [f"the frontmatter is not valid YAML: {error}"]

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
        failures.append(f"missing section '{gate}', which a command branches on")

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


def require(condition: bool, message: str) -> None:
    """Stop the self-test when a condition does not hold.

    A bare `assert` disappears under `python -O`, which would make the
    self-test pass without testing anything.

    Args:
        condition: The result that must be true.
        message: What the condition proves, used as the error text.

    Raises:
        AssertionError: The condition is false.

    Example:
        >>> require(1 == 1, "one equals one")
    """
    if not condition:
        raise AssertionError(message)


def self_test() -> int:
    """Check the checker against a good file and three broken ones.

    Returns:
        0 when every assertion holds.
    """
    import tempfile

    header = "---\nname: tech-lead\ndescription: A persona.\n---\n"
    good = header + "\n".join(REQUIRED_SECTIONS) + "\n"
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "tech-lead.md"

        path.write_text(good, encoding="utf-8")
        require(check_persona(path, {}) == [], "a complete persona must pass")

        require(read_frontmatter("# no frontmatter\n") == {}, "no delimiter gives no fields")
        require(read_frontmatter(good)["name"] == "tech-lead", "the name must be read")

        path.write_text(good.replace("## Beliefs\n", ""), encoding="utf-8")
        require(
            any("## Beliefs" in f for f in check_persona(path, {})),
            "a missing section must fail",
        )

        path.write_text(good.replace("tech-lead", "other-name", 1), encoding="utf-8")
        require(
            any("does not match" in f for f in check_persona(path, {})),
            "a name that does not match the filename must fail",
        )

        path.write_text(good, encoding="utf-8")
        taken = {"tech-lead": Path("elsewhere.md")}
        require(
            any("already used" in f for f in check_persona(path, taken)),
            "a duplicate name must fail",
        )

        # An unquoted description with a colon and a space. Vale stops on this
        # with exit code 2, and the old line reader could not see it.
        path.write_text(
            good.replace("A persona.", "A persona. It does this: and that."),
            encoding="utf-8",
        )
        require(
            any("not valid YAML" in f for f in check_persona(path, {})),
            "invalid YAML frontmatter must fail",
        )

    print("self-test passed")
    return 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
