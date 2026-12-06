# ai

The user's Claude Code configuration: personas, commands, skills, templates and workflows.

The personas are agents grouped into teams. Each agent is a [Claude Code subagent](https://code.claude.com/docs/en/sub-agents): a Markdown file with YAML frontmatter and a system prompt.

| Directory | Holds |
| --- | --- |
| [`agents/`](agents) | Persona subagents, in five teams |
| [`global/`](global) | The global `CLAUDE.md`, the rules for every session |
| [`commands/`](commands) | Slash commands for the main session |
| [`skills/`](skills/README.md) | Skills, one folder for each skill |
| [`templates/`](templates) | Documents that the personas fill in |
| [`workflows/`](workflows) | Runbooks for the main session |

## Teams

| Team | Agents | Shared workspace |
| --- | --- | --- |
| [Product](agents/product-team/README.md) | product-manager, ux-researcher, product-designer, tech-lead, product-analyst, qa-engineer, product-marketing-manager | `docs/product/<feature-slug>/` |
| [Strategy](agents/strategy-team/README.md) | mckinsey-consultant, bcg-consultant, bain-consultant | `docs/strategy/<engagement-slug>/` |
| [Engineering](agents/engineering-team/README.md) | solutions-architect, software-architect, delivery-lead, backend-engineer, frontend-engineer, data-engineer, ai-engineer, ml-engineer, 3d-engineer, devops-engineer, security-engineer, code-reviewer, sentry-triage | `docs/engineering/<change-slug>/` |
| [Home](agents/home-team/README.md) | interior-designer, handyperson, home-compliance-advisor, with 3d-engineer and code-reviewer | `docs/home/<project-slug>/` |
| [Garage](agents/garage-team/README.md) | bike-mechanic, car-mechanic | `docs/garage/<vehicle-slug>/` |

## Workflows

| Workflow | Does |
| --- | --- |
| [`sentry-to-jira.md`](workflows/sentry-to-jira.md) | Turns a Sentry issue into a standalone Jira bug, with the Component, the `sentry` label and the cross-team link |

A workflow is a runbook for the main Claude Code session, not an agent. Read it, replace the placeholders, and run the steps.

## Commands

| Command | Does |
| --- | --- |
| [`/workflow`](commands/workflow.md) | Runs the product and engineering personas through 12 phases, one phase per invocation |
| [`/design-thinking`](commands/design-thinking.md) | Runs the Stanford d.school 5-stage process on a problem |
| [`/home-design`](commands/home-design.md) | Runs the home team and the 3d-engineer through a room or whole home design, with renders from Blender |
| [`/check_prompt`](commands/check_prompt.md) | Scores a prompt against the Claude prompt engineering practices and returns two tables |
| [`/git`](commands/git.md) | Stages the changed files and writes the commit message |
| [`/reflect`](commands/reflect.md) | Sends the queued learnings to `~/.claude/rules/` through the `claude-reflect` plugin |
| [`/release`](commands/release.md) | Writes the `CHANGELOG.md` entry from the difference between `main` and the current branch |
| [`/summarize-meeting`](commands/summarize-meeting.md) | Turns a meeting transcript or note into minutes |

A command runs in the main session, because only the main session can spawn subagents. `/workflow` owns the phase map: the team READMEs describe their teams, but the command decides the sequence.

## Skills

Eighteen skills live in [`skills/`](skills/README.md), one folder for each. A skill is a folder with a `SKILL.md` file and the files that the skill reads. Claude Code loads a skill when the request matches its `description`.

They came from `hsteinshiromoto/skills`, which is archived. That repository uses the sha1 object format and this one uses sha256, so git could not fetch the history across. The history up to 2026-12-03 stays readable in the old repository.

[`skills/README.md`](skills/README.md) lists every skill, its dependencies and its install steps.

## Templates

| Template | Used by |
| --- | --- |
| [`ProductRequirementsDocument.md`](templates/ProductRequirementsDocument.md) | product-manager, for `prd.md` |
| [`PLAN.md`](templates/PLAN.md) | tech-lead, for `tech-plan.md` |
| [`DesignThinkingTeam.md`](templates/DesignThinkingTeam.md) | The `/design-thinking` command, as its operating manual |
| [`persona.md`](templates/persona.md) | You, to add a new persona |

The agents read the templates from `~/.claude/templates/`. Install the templates together with the agents.

## Install

Home Manager is the install path. It is declarative, so a `git pull` and a rebuild replace every file.

This repository uses the sha256 object format, so each commit hash is 64 characters. A `github:` input fails with `hash '...' has wrong length for hash algorithm 'sha1'`, and it takes the whole flake down with it, because every Nix git fetcher records a rev and expects a 40-character sha1. Use a `type = "tarball"` input. It locks by narHash and records no rev.

```nix
# flake.nix
inputs.ai = {
  url = "https://github.com/hsteinshiromoto/ai/archive/refs/heads/main.tar.gz";
  type = "tarball";
  inputs.nixpkgs.follows = "nixpkgs";
};

# home.nix
home.file.".claude/agents/product-team" = {
  source = "${inputs.ai}/agents/product-team";
  recursive = true;
};
home.file.".claude/agents/engineering-team" = {
  source = "${inputs.ai}/agents/engineering-team";
  recursive = true;
};
home.file.".claude/agents/home-team" = {
  source = "${inputs.ai}/agents/home-team";
  recursive = true;
};
home.file.".claude/agents/garage-team" = {
  source = "${inputs.ai}/agents/garage-team";
  recursive = true;
};
home.file.".claude/templates" = {
  source = "${inputs.ai}/templates";
  recursive = true;
};
home.file.".claude/commands".source = "${inputs.ai}/commands";
home.file.".claude/CLAUDE.md".source = "${inputs.ai}/global/CLAUDE.md";

# One line for each skill folder.
home.file.".claude/skills/journal".source = "${inputs.ai}/skills/journal";
```

### MCP servers

The repository is a flake. It gives the MCP servers that the skills need, and a Home Manager module that registers them with Claude Code. The input above must not set `flake = false`. `"${inputs.ai}/agents"` still works with a flake input.

| Output | Gives |
| --- | --- |
| `packages.<system>.blender-mcp` | The MCP for Blender server, pinned to `mcp-for-blender` 2.5.0. Telemetry is off by default. |
| `homeManagerModules.blender-mcp` | `programs.claude-agents.blender-mcp`, which writes the server into `programs.claude-code.mcpServers`. |
| `devShells.<system>.default` | `just`, `uv` and `vale`, for `just test`. |

```nix
# home.nix
imports = [ inputs.ai.homeManagerModules.blender-mcp ];

programs.claude-code.enable = true;
programs.claude-agents.blender-mcp.enable = true;
```

The module needs `programs.claude-code.enable = true`. If it is false, the module gives a warning and Claude Code does not get the server.

After the rebuild, run `blender-mcp install-addon` once. Then enable "Interface: MCP for Blender" in Blender, in Edit > Preferences > Add-ons. Nix does not install the add-on, because the add-on folder changes with each Blender version.

The package runs the pinned release through `uvx`, with the Python from Nix. The first start downloads the release from PyPI. A pure Nix build is not possible yet, because `mcp-for-blender` needs `mcp` 1.x, and nixpkgs ships `mcp` 2.x.

In a clone of this repository, use `path:.`, for example `nix develop path:.`. A plain `.` fails with `unknown object format 'sha256'`, because Nix opens the clone with libgit2.

The strategy team is not in that list. Three consultant personas in every session give Claude three more descriptions to route against, for work you do a few times a year. Copy them into a project when you need them.

### For one project

Copy the agent files into the `.claude/agents/` folder of the project. Copy the templates into `~/.claude/templates/`, because every persona reads them from there.

### Without Nix

```sh
git clone https://github.com/hsteinshiromoto/ai.git
cd ai
mkdir -p ~/.claude/agents ~/.claude/templates ~/.claude/commands ~/.claude/skills
for f in "$PWD"/agents/product-team/*.md "$PWD"/agents/engineering-team/*.md "$PWD"/agents/home-team/*.md "$PWD"/agents/garage-team/*.md; do
  [ "$(basename "$f")" = README.md ] && continue
  ln -sf "$f" ~/.claude/agents/
done
for f in "$PWD"/templates/*.md "$PWD"/commands/*.md; do
  case "$f" in *commands*) ln -sf "$f" ~/.claude/commands/;; *) ln -sf "$f" ~/.claude/templates/;; esac
done
for s in "$PWD"/skills/*/; do ln -sfn "$s" ~/.claude/skills/; done
ln -sf "$PWD/global/CLAUDE.md" ~/.claude/CLAUDE.md
```

If `~/.claude/agents` or `~/.claude/templates` is a symlink to another repository, the loops write into that repository. Remove the symlink first, and make a real folder. Run the loops again after a `git pull` that adds files.

### Check the install

Start Claude Code and run `/agents`. The list must show the agents.

## Use

Claude Code calls an agent when your request matches the agent's `description`. You can also name the agent:

```text
Use the product-manager agent to write a brief for bulk invoice export.
```

A subagent cannot call another subagent. The main session runs the team workflow. Each team README gives the workflow and example prompts.

Some agents need an MCP server. The `sentry-triage` agent reads Sentry and writes Jira tickets, so it has no `tools` field and inherits every tool of the session. Connect the Sentry and Atlassian MCP servers before you call it. The `3d-engineer` drives Blender through the MCP for Blender server, so it has no `tools` field either. The `blender-scene` skill gives the setup steps.

## Add a persona

1. Copy `templates/persona.md` into the team folder. Name the file after the agent: `name` must match the filename.
2. Give the agent a unique `name`. Claude Code loads agents by `name`, not by folder.
3. Write a `description` that names the tasks for the agent.
4. Copy the shared sections from another agent in the same team.
5. Run `just personas`.

## Checks

`.github/workflows/validate.yml` runs on every push and pull request. It runs three jobs: the persona checker, Vale and the floorplan tests. `just test` runs the same three on your machine, so local and CI cannot drift.

`scripts/validate_agents.py` fails the build on frontmatter that is not valid YAML, a missing or duplicate `name`, a `name` that does not match the filename, a missing `description`, or a missing section. It parses the frontmatter with PyYAML, so run it as `uv run --with pyyaml python3 scripts/validate_agents.py`. An unquoted value that holds a colon and a space is the case that a line reader misses and Vale stops on with exit code 2. Every persona carries these seven sections:

`Persona`, `Beliefs`, `How you work`, `Shared workspace`, `When information is missing`, `Reply format`, `Writing style`.

Seven personas carry one more, because a command reads it and branches on it. For `/workflow`: `software-architect`, `code-reviewer` and `qa-engineer` carry `Verdict`, and `product-manager` carries `Triage`. For `/home-design`: `interior-designer`, `handyperson` and `home-compliance-advisor` carry `Verdict`.

Vale checks the prose against the three rules in `styles/STE/`, across every Markdown file in the repository, `skills/` included. Only the filler rule fails the build. Sentence length and passive voice report as warnings.

`skills/drawio-floorplan/scripts/test_floorplan.py` covers the five floorplan scripts. It is the only executable Python the repository ships, so it is the only skill with a test.

A document that teaches a word list must quote the words it bans. `skills/ste_writing` and `skills/humanize` do, and they wrap those lines in `<!-- vale STE.Slop = NO -->` and `<!-- vale STE.Slop = YES -->`.

## Licence

[MIT](LICENSE)
