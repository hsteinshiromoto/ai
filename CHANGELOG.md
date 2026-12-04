# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Releases carry a date, not a version number: a Nix flake input pins a commit, so a version number would name nothing.

## 2026-12-04

A `/grill-me` interview on the repository found fifteen defects. The root one was that the "Update workflow" of `CLAUDE.md` could not be executed: step 3 ran a Vale that was not installed, step 5 ordered a `git push` that `command-guard.sh` denies, and step 6 depended on step 5.

### Added

- `Justfile`. `just test` runs the persona checker, Vale and the floorplan tests. CI runs the same three, so local and CI cannot drift.
- A `floorplan` job in `.github/workflows/validate.yml`. `skills/drawio-floorplan/scripts/test_floorplan.py` shipped for a year and no job ever ran it. It passes: 23 passed and 2 skipped.
- `global/CLAUDE.md`, the global rules, moved out of the private `dotfiles.linux` repository. It installs to `~/.claude/CLAUDE.md`.
- A `require` function in `scripts/validate_agents.py`, which replaces the `assert` calls of the self-test. A bare `assert` disappears under `python -O`, so the self-test could have passed without testing anything.
- The five commands that commit `342a9ef` added are now in the `README.md` table: `/check_prompt`, `/git`, `/reflect`, `/release` and `/summarize-meeting`.

### Fixed

- `agents/engineering-team/ai-engineer.md` had an unquoted `description` holding `models: prompts`. The frontmatter was not valid YAML, Vale stopped with exit code 2, and the `prose` job of CI was failing on it. Vale now exits 0.
- `scripts/validate_agents.py` parses the frontmatter with PyYAML. Its hand-written line reader could not see the `ai-engineer` defect, although `README.md` claimed the checker fails the build on malformed frontmatter. Run it as `uv run --with pyyaml python3 scripts/validate_agents.py`.
- Steps 3 to 6 of the "Update workflow". Step 3 runs `just test`. Step 4 shows `git diff --stat` and waits, which the global "Ask me first" rule requires and the old step 4 contradicted. Step 5 hands the `git push` command to the user, because the guard denies it and that denial is not approvable.
- `commands/check_prompt.md` had no frontmatter, so it advertised its first heading, "SYSTEM PROMPT: Claude Prompt Engineering Assessor", as its description.
- The first fix for `commands/check_prompt.md` left a newline before the opening `---`, because the file began with a blank line. Frontmatter has to start at the first byte, so the command then advertised `---` as its description. Every command, skill, persona and template was checked for the same defect, and only this file had it.
- `skills/README.md` said the "Agent Workflow" rule of the global `CLAUDE.md` makes `grill-me` fire. That rule never mentioned `grill-me`. The "Skills" rule governs it, and it says to stop and ask the user.
- `skills/journal/SKILL.md` wrote the date format as `YYYY-DD-DD`, promised a `journal/summary.md` that no session ever wrote, and held two grammar errors. It is rewritten in Simplified Technical English and it now says what shape `summary.md` takes.
- The `README.md` install snippet listed `workflow.md` and `design-thinking.md` one by one. `claude.nix` links the whole `commands` directory, and has since the five commands arrived.

### Changed

- `global/CLAUDE.md` no longer tells Claude to spawn `plan-evaluator` or `build-evaluator`. Both were deleted on 2026-12-03, and the same sentence warned that an unknown `subagent_type` fails outright. The strict-names warning stays and `/workflow` owns the gates.
- `commands/reflect.md` records that `~/.claude/CLAUDE.md` is read-only, so `/reflect` sends a global learning to `~/.claude/rules/*.md` instead.
- `skills/sanity_check` is renamed to `skills/sanity-check`, and the `name` field with it. Three call sites already wrote `/sanity-check`: `commands/workflow.md`, `agents/product-team/qa-engineer.md` and `skills/coding-standards/SKILL.md`. Skill names resolve exactly, so the Phase 9 test gate of `/workflow` called a name that did not exist. The two call sites that wrote the underscore, in `skills/mr/SKILL.md` and `skills/journal/SKILL.md`, now write the hyphen. Eleven of the fourteen skills already used hyphens.

  This rename needs a matching line in `modules/features/home/claude.nix` of `~/.config/nix`, and a rebuild.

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
