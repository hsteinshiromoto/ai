# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Releases carry a date, not a version number: a Nix flake input pins a commit, so a version number would name nothing.

## 2026-12-03

### Added

- The engineering team: eleven personas, from `solutions-architect` to `code-reviewer`, sharing `docs/engineering/<change-slug>/`.
- `sentry-triage`, which turns a Sentry issue into a standalone Jira bug, and `workflows/sentry-to-jira.md`, the runbook that drives it.
- `commands/workflow.md`. `/workflow` runs the product and engineering personas through twelve phases. It stops at every phase, keeps its state in `docs/engineering/<slug>/status.md`, and resumes from there.
- `commands/design-thinking.md`. `/design-thinking` runs the five-stage process from `templates/DesignThinkingTeam.md`.
- A `Verdict` section in `software-architect`, `code-reviewer` and `qa-engineer`, and a `Triage` section in `product-manager`. `/workflow` branches on them.
- `scripts/validate_agents.py` and `.github/workflows/validate.yml`, which check frontmatter, names and sections on every push.
- Three Vale rules in `styles/STE/`. The filler rule fails the build; sentence length and passive voice warn.

### Changed

- Home Manager is the documented install path. The symlink loop is the fallback for a machine without Nix.
- The product and engineering teams install globally. The strategy team is copied per project.
- `templates/persona.md` now carries all seven required sections, so a copy of it passes the checker.
- `/workflow` owns the phase map. The team READMEs describe their teams and no longer define the sequence.

### Removed

- `plan-evaluator`, `build-evaluator` and `e2e-evaluator`. The personas hold the gates now: `software-architect` checks the plan, `code-reviewer` checks the build, `qa-engineer` runs `/sanity-check`.
- The `design-thinking-facilitator` agent. It orchestrated subagents, which a subagent cannot do, so it is a command.
