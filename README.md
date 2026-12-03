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

## Templates

| Template | Used by |
| --- | --- |
| [`ProductRequirementsDocument.md`](templates/ProductRequirementsDocument.md) | product-manager, for `prd.md` |
| [`PLAN.md`](templates/PLAN.md) | tech-lead, for `tech-plan.md` |
| [`DesignThinkingTeam.md`](templates/DesignThinkingTeam.md) | A design-thinking facilitator agent, as its operating manual |
| [`persona.md`](templates/persona.md) | You, to add a new persona |

The agents read the templates from `~/.claude/templates/`. Install the templates together with the agents.

## Install

### For all your projects

1. Clone the repository.
2. Link each agent file into `~/.claude/agents/`.
3. Link each template into `~/.claude/templates/`.

```sh
git clone https://github.com/hsteinshiromoto/ai.git
cd ai
mkdir -p ~/.claude/agents ~/.claude/templates
for f in "$PWD"/agents/*/*.md; do
  [ "$(basename "$f")" = README.md ] && continue
  ln -sf "$f" ~/.claude/agents/
done
for f in "$PWD"/templates/*.md; do
  ln -sf "$f" ~/.claude/templates/
done
```

If `~/.claude/agents` or `~/.claude/templates` is a symlink to another repository, the loops write into that repository. Remove the symlink first, and make a real folder.

Run the loops again after `git pull` if the pull adds new files.

### For one project

Copy the agent files into the `.claude/agents/` folder of the project. Copy the templates into `~/.claude/templates/`.

### With Nix Home Manager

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
home.file.".claude/agents/strategy-team" = {
  source = "${inputs.ai}/agents/strategy-team";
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
```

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

1. Copy `templates/persona.md` into the team folder.
2. Give the agent a unique `name`. Claude Code loads agents by `name`, not by folder.
3. Write a `description` that names the tasks for the agent.
4. Copy the shared sections from another agent in the same team.

## Licence

[MIT](LICENSE)
