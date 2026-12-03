# ai

AI agents as personas, grouped into teams. Each agent is a [Claude Code subagent](https://code.claude.com/docs/en/sub-agents): a Markdown file with YAML frontmatter and a system prompt.

## Teams

| Team | Agents | Shared workspace |
| --- | --- | --- |
| [Product](agents/product-team/README.md) | product-manager, ux-researcher, product-designer, tech-lead, product-analyst, qa-engineer, product-marketing-manager | `docs/product/<feature-slug>/` |
| [Strategy](agents/strategy-team/README.md) | mckinsey-consultant, bcg-consultant, bain-consultant | `docs/strategy/<engagement-slug>/` |
| [Engineering](agents/engineering-team/README.md) | solutions-architect, software-architect, delivery-lead, backend-engineer, frontend-engineer, data-engineer, ai-engineer, ml-engineer, devops-engineer, security-engineer, code-reviewer, sentry-triage | `docs/engineering/<change-slug>/` |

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

A command runs in the main session, because only the main session can spawn subagents. `/workflow` owns the phase map: the team READMEs describe their teams, but the command decides the sequence.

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

```nix
# flake.nix
inputs.ai = {
  url = "github:hsteinshiromoto/ai";
  flake = false;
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
home.file.".claude/templates" = {
  source = "${inputs.ai}/templates";
  recursive = true;
};
home.file.".claude/commands/workflow.md".source = "${inputs.ai}/commands/workflow.md";
home.file.".claude/commands/design-thinking.md".source = "${inputs.ai}/commands/design-thinking.md";
```

The strategy team is not in that list. Three consultant personas in every session give Claude three more descriptions to route against, for work you do a few times a year. Copy them into a project when you need them.

### For one project

Copy the agent files into the `.claude/agents/` folder of the project. Copy the templates into `~/.claude/templates/`, because every persona reads them from there.

### Without Nix

```sh
git clone https://github.com/hsteinshiromoto/ai.git
cd ai
mkdir -p ~/.claude/agents ~/.claude/templates ~/.claude/commands
for f in "$PWD"/agents/product-team/*.md "$PWD"/agents/engineering-team/*.md; do
  [ "$(basename "$f")" = README.md ] && continue
  ln -sf "$f" ~/.claude/agents/
done
for f in "$PWD"/templates/*.md "$PWD"/commands/*.md; do
  case "$f" in *commands*) ln -sf "$f" ~/.claude/commands/;; *) ln -sf "$f" ~/.claude/templates/;; esac
done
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

Some agents need an MCP server. The `sentry-triage` agent reads Sentry and writes Jira tickets, so it has no `tools` field and inherits every tool of the session. Connect the Sentry and Atlassian MCP servers before you call it.

## Add a persona

1. Copy `templates/persona.md` into the team folder. Name the file after the agent: `name` must match the filename.
2. Give the agent a unique `name`. Claude Code loads agents by `name`, not by folder.
3. Write a `description` that names the tasks for the agent.
4. Copy the shared sections from another agent in the same team.
5. Run `python3 scripts/validate_agents.py`.

## Checks

`.github/workflows/validate.yml` runs on every push and pull request.

`scripts/validate_agents.py` fails the build on malformed frontmatter, a missing or duplicate `name`, a `name` that does not match the filename, a missing `description`, or a missing section. Every persona carries these seven sections:

`Persona`, `Beliefs`, `How you work`, `Shared workspace`, `When information is missing`, `Reply format`, `Writing style`.

Four personas carry one more, because `/workflow` reads it and branches on it: `software-architect`, `code-reviewer` and `qa-engineer` carry `Verdict`, and `product-manager` carries `Triage`.

Vale checks the prose against the three rules in `styles/STE/`. Only the filler rule fails the build; sentence length and passive voice report as warnings.

## Licence

[MIT](LICENSE)
