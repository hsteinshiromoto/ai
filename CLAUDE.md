# CLAUDE.md

Instructions for Claude when it works in this repository.

## Repository

This is a public repository. Anyone can read it. It holds six kinds of thing, and each kind installs into a different place under `~/.claude/`.

| Directory | Holds | Installs into |
| --- | --- | --- |
| `agents/` | Persona subagents, grouped into teams | `~/.claude/agents/<team>/` |
| `global/` | The global `CLAUDE.md` | `~/.claude/CLAUDE.md` |
| `commands/` | Slash commands for the main session | `~/.claude/commands/` |
| `skills/` | Skills, one folder for each skill | `~/.claude/skills/<skill>/` |
| `templates/` | Documents that the personas fill in | `~/.claude/templates/` |
| `workflows/` | Runbooks for the main session | Not installed. Read in place. |

The repository is also a flake. `flake.nix`, `blender-mcp.nix` and `home-manager.nix` in the root folder give the MCP servers that the skills need, as packages and as a Home Manager module. When a skill starts to need a new MCP server, add a package file and a module option in the root folder.

`README.md` lists all of them. `scripts/validate_agents.py` checks the personas. Vale checks the prose. Both run in `.github/workflows/validate.yml` on every push.

## Object format

This repository uses the **sha256** object format, so each commit hash is 64 characters.

Two consequences, and both are measured:

- A `github:` flake input cannot read it. Every Nix git fetcher records a rev and expects a 40-character sha1, so `github:hsteinshiromoto/ai` fails with `hash '...' has wrong length for hash algorithm 'sha1'`, and an input that cannot be fetched blocks the whole flake. Use a `type = "tarball"` input. It locks by narHash and records no rev.
- Nix opens a local clone with libgit2, and libgit2 does not read sha256. In a clone, `nix develop .` fails with `unknown object format 'sha256'`. Use `path:.`.
- Git cannot fetch between object formats. You cannot merge a sha1 repository into this one, and you cannot merge this one into a sha1 repository. Copy the files and keep the old history in the old repository.

## Skills

Each skill has its own folder under `skills/`. The folder holds `SKILL.md` and the files that the skill reads.

- The folder name and the `name` field in the frontmatter must be the same.
- `skills/README.md` lists the skills, their dependencies and their install steps. Update it in the same commit as a change to a dependency, a tool or an install step.
- Start `SKILL.md` with YAML frontmatter. Use the fields `name` and `description`.
- `name`: lowercase letters, numbers and hyphens only. 64 characters maximum. Do not use the words "claude" or "anthropic".
- `description`: 1024 characters maximum. No XML tags. Say what the skill does and when to use it.
- Keep each `SKILL.md` below 500 lines. Move long reference material into a separate file in the same folder.

### How the skills reach the user

`~/.config/nix` reads this repository through the `claude-agents` flake input and links each folder into `~/.claude/skills/`. The link points into the Nix store.

**A change must be committed AND pushed before a rebuild can see it.** The input reads GitHub, not the working tree. An uncommitted change is invisible. So is a commit that is not pushed, however many times you rebuild.

A new skill folder needs a new line in `modules/features/home/claude.nix` of `~/.config/nix`, and a rebuild. Tell the user when a change adds or removes a folder.

### Skill dependencies

- When a skill starts or stops using another skill or a tool, update the "Dependencies" section of `skills/README.md` in the same commit.
- When a skill loads another skill, keep fallback rules in the skill that loads it. The name of a skill can be different in claude.ai and in Claude Code. Example: `home-diy-job` loads `anthropic-skills:grill-me` and has its own intake rules for when `grill-me` is not available.
- `grill-me` holds the output format only. It loads `mattpocock-skills:grilling` for the method. Do not copy the method into `grill-me`.
- `home-decor` loads `drawio-floorplan`, and it offers `blender-scene`, `home-diy-job` and `purchase-research`. It keeps a fallback rule for each of them.
- `bike-maintenance` and `car-maintenance` each keep their own copy of the inventory rules of `home-diy-job`. When the user changes those rules in one skill, ask the user if the same change applies to the other two.
- `blender-scene` works only in Claude Code with the MCP for Blender server. Do not upload it to claude.ai.
- `purchase-research` Phase 0 has its own copy of the grill-me interview method. When the user changes the method in one skill, ask the user if the same change applies to the other skill.

## Update workflow

When the user asks for a change, do steps 1 to 5 in the same turn.

1. Pull the newest `main` from `origin` before you change a file.
2. Change the files. Update `README.md`, `skills/README.md`, `CHANGELOG.md` and `journal/` in the same commit.
3. Run the checks with `just test`. It runs the persona checker, Vale and the floorplan tests, and CI runs the same three.
4. Show the user `git diff --stat` and wait for an answer. Then commit the change. Use the format in "Commits".
5. Print the `git push` command for the user to run with the `!` prefix. `command-guard.sh` denies `git push` and that denial is not approvable, so do not try to push and do not work around the denial.
6. After the user reports that the push succeeded, tell the user the commit hash.

## Writing style

- Write new and changed text in ASD-STE100 Simplified Technical English. Use active voice and short sentences. Use one instruction for each sentence. Do not use phrasal verbs or semicolons.
- Keep all safety conditions, limits and hedges.
- Use Australian English, metric units and AUD.
- Vale fails the build on `STE.Slop` only. Sentence length and passive voice warn.
- A document that teaches a word list must quote the words it bans. Wrap those lines in `<!-- vale STE.Slop = NO -->` and `<!-- vale STE.Slop = YES -->`. `skills/ste_writing` and `skills/humanize` both do this.
- Some older text in `skills/purchase-research` is not in STE. Do not rewrite it unless the user asks.

## Public content

- Do not commit secrets, tokens, account numbers, home addresses, private phone numbers or family details.
- Do not put the user's tools, vehicles, registration plates or VINs in a skill. Keep the skills generic.
- Do not put the user's tools in `skills/home-diy-job`. The tool list is in the private repository `hsteinshiromoto/inventory`. Add a new tool there as a card.

## claude.ai copies

- The user also keeps these skills in claude.ai. A change in this repository does not update claude.ai.
- After you push a skill change, update the claude.ai copy too. If the session has the `propose_skills` tool, propose the same change with it. If not, tell the user to upload the changed skill to claude.ai again.

## Commits

- Change one skill, one persona or one command in each commit when possible.
- Use Conventional Commits with a scope that names the directory: `feat(skills): ...`, `fix(agents): ...`, `docs(commands): ...`.
