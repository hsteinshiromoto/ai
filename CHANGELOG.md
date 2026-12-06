# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Releases carry a date, not a version number: a Nix flake input pins a commit, so a version number would name nothing.

## 2026-12-06 (garage)

DIY maintenance of bicycles, e-bikes and cars. Two new skills and a new garage team.

### Added

- `skills/bike-maintenance`: bicycles and e-bikes. Bike facts, grill-me intake, compatibility checks (chain, cassette and freehub, pad shape, rotors, tyres, brake fluid), torque from the maker's documents only, common wear limits, the service log, and e-bike battery safety. Battery and motor internals are "BIKE SHOP". It does not help to change an e-bike speed or power limit.
- `skills/car-maintenance`: cars in NSW. Car facts, grill-me intake, the NSW check (repairer licence, modifications, ARCtick), the warranty rule under the Australian Consumer Law, specifications from the owner's manual, OBD-II fault finding, disposal, and the service log. Airbags, high-voltage parts, refrigerant, alignment, timing, fuel system and structural work are "WORKSHOP ONLY".
- `agents/garage-team/`: `bike-mechanic` and `car-mechanic`, with a README. One folder for each vehicle in `docs/garage/<vehicle-slug>/`, with `vehicle.md`, `jobs/` and `service-log.md`.

### Changed

- `README.md`, `skills/README.md` and `CLAUDE.md` list the new team and skills. The install snippet links `agents/garage-team`.
- `CLAUDE.md`: the skills must not hold the user's tools, vehicles, plates or VINs.

  The two new skill folders need two lines in `modules/features/home/claude.nix` of `~/.config/nix`, and a rebuild.

## 2026-12-06 (flake)

The repository is now a flake. It gives the MCP for Blender server that `blender-scene` and the `3d-engineer` need.

### Added

- `flake.nix`: `packages.<system>.blender-mcp`, `homeManagerModules.blender-mcp`, a dev shell with `just`, `uv` and `vale`, and a formatter. Systems: `aarch64-darwin`, `aarch64-linux`, `x86_64-linux`. Nixpkgs 26.11 dropped `x86_64-darwin`.
- `blender-mcp.nix`: runs `mcp-for-blender` 2.5.0 through `uvx` with the Python from Nix. Telemetry is off unless `DISABLE_TELEMETRY=false`. A pure build waits for upstream to move to `mcp` 2.
- `home-manager.nix`: `programs.claude-agents.blender-mcp` with `enable`, `package`, `telemetry` and `extraArgs`. It writes `programs.claude-code.mcpServers.blender`, and it warns when `programs.claude-code.enable` is false.

### Changed

- `README.md`: the Nix input drops `flake = false` and follows `nixpkgs`. A new "MCP servers" section.
- `skills/blender-scene` and `skills/README.md`: the Nix setup path for the server and the add-on.
- `CLAUDE.md`: use `path:.` in a clone, because libgit2 does not read sha256.

### Checks

- `nix flake show path:.` evaluates all outputs on the three systems.
- A Home Manager test configuration with the module gives `{"blender":{"type":"stdio","command":".../bin/blender-mcp","args":[],"env":{"DISABLE_TELEMETRY":"true"}}}`, and its generation derivation evaluates. With `programs.claude-code.enable = false` it gives the warning.
- The pinned server starts through `uvx`, answers the MCP `initialize` request, and lists 12 tools.
- Not built: the cloud session cannot reach `cache.nixos.org`. No `flake.lock` is committed, because the session cannot fetch `github:NixOS/nixpkgs`. A consumer that sets `follows` does not need one.

## 2026-12-06

Home decoration and 3D design. A new home team, two new skills and a new command plan a room or a whole home, and the new `3d-engineer` builds the room in Blender through the MCP for Blender server.

### Added

- `skills/home-decor`: design one room or a whole home in Australia. The user chooses the mode at intake. It gives the brief, style, palette with paint codes, lighting, the layout through `drawio-floorplan`, an optional 3D model, the shopping list, the installation jobs, and for a whole home the room order, trades, strata approvals, budget and time.
- `skills/blender-scene`: build a 3D scene in a live Blender from scripts. Room shell from the `drawio-floorplan` GLB, keeps check at 10 mm, blockout at real sizes, materials, daylight and lamps, cameras, renders and GLB export. Also a part for 3D printing. Claude Code only. Each script runs from a file, rebuilds one named collection, and does not import `os`, `subprocess`, `socket`, `shutil` or `urllib`. Asset sources follow a fixed order: Poly Haven without asking, then Sketchfab or Poly Pizza with the licence recorded, then a paid generator only after the user says yes to that item.
- `agents/engineering-team/3d-engineer.md`: Blender scenes, renders, GLB, and all 3D printing work (`print-notes.md`, STL and 3MF, clearances, fit tests). It has no `tools` field, so it inherits the MCP for Blender tools. Every engineering persona and the engineering README list it in the shared workspace table.
- `agents/home-team/`: `interior-designer`, `handyperson` and `home-compliance-advisor`, with a README. They share `docs/home/<project-slug>/`, and each ends its file with `## Verdict` in a review.
- `commands/home-design.md`: `/home-design` runs eight phases. Intake, survey, design, script, script review by the `code-reviewer`, render, review by the three home personas, and close.

### Changed

- `skills/home-diy-job`: painting and decor fixings are in scope. New job types for painting (substrate, current paint test, area, sheen) and decor fixings (curtain tracks, heavy mirrors). A paint quantity rule, a paint reference, and lead paint, ventilation and solvent rag warnings.
- `scripts/validate_agents.py`: the three home personas must carry `## Verdict`, because `/home-design` branches on it.
- `README.md`, `skills/README.md`, `CLAUDE.md` and `commands/workflow.md` list the new team, skills, command and dependencies. The install snippet links `agents/home-team`.

  The two new skill folders need two lines in `modules/features/home/claude.nix` of `~/.config/nix`, and a rebuild. The `blender` MCP server needs an entry there too.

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
