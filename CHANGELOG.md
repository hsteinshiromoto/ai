# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Releases carry a date, not a version number: a Nix flake input pins a commit, so a version number would name nothing.

## 2026-12-03

### Added

- `skills/`, the fourteen skills from `hsteinshiromoto/skills`: `code_reviewer`, `coding-standards`, `drawio-floorplan`, `grill-me`, `handover`, `home-diy-job`, `humanize`, `jira`, `journal`, `llm_council`, `mr`, `purchase-research`, `sanity_check` and `ste_writing`. The files are byte for byte the ones in the old repository.
- `CLAUDE.md`. It merges the rules of the old skills repository with the rules of this one, and it records the two consequences of the sha256 object format.
- A `handover` row and a `handover` dependency section in `skills/README.md`. The old `README.md` never listed that skill.
- The engineering team: eleven personas, from `solutions-architect` to `code-reviewer`, sharing `docs/engineering/<change-slug>/`.
- `sentry-triage`, which turns a Sentry issue into a standalone Jira bug, and `workflows/sentry-to-jira.md`, the runbook that drives it.
- `commands/workflow.md`. `/workflow` runs the product and engineering personas through twelve phases. It stops at every phase, keeps its state in `docs/engineering/<slug>/status.md`, and resumes from there.
- `commands/design-thinking.md`. `/design-thinking` runs the five-stage process from `templates/DesignThinkingTeam.md`.
- A `Verdict` section in `software-architect`, `code-reviewer` and `qa-engineer`, and a `Triage` section in `product-manager`. `/workflow` branches on them.
- `scripts/validate_agents.py` and `.github/workflows/validate.yml`, which check frontmatter, names and sections on every push.
- Three Vale rules in `styles/STE/`. The filler rule fails the build; sentence length and passive voice warn.

### Changed

- `README.md` names the five directories and documents `skills/`.
- The documented flake input is a `type = "tarball"` input. `github:hsteinshiromoto/ai` cannot work against a sha256 repository, and it blocks the whole flake when it fails.
- `skills/README.md` describes the real install: the folders link into the Nix store through a flake input, not out of a working tree. The claim that a skill edit takes effect with no rebuild was wrong, and so was the claim that home-manager clones `~/Projects/skills`.
- `skills/ste_writing/SKILL.md` and `skills/humanize/SKILL.md` wrap their banned-word lists in `<!-- vale STE.Slop = NO -->`. The words are the subject of those lines, so Vale reported seven errors on prose that is correct.
- Home Manager is the documented install path. The symlink loop is the fallback for a machine without Nix.
- The product and engineering teams install globally. The strategy team is copied per project.
- `templates/persona.md` now carries all seven required sections, so a copy of it passes the checker.
- `/workflow` owns the phase map. The team READMEs describe their teams and no longer define the sequence.

### Removed

- `plan-evaluator`, `build-evaluator` and `e2e-evaluator`. The personas hold the gates now: `software-architect` checks the plan, `code-reviewer` checks the build, `qa-engineer` runs `/sanity-check`.
- The `design-thinking-facilitator` agent. It orchestrated subagents, which a subagent cannot do, so it is a command.
