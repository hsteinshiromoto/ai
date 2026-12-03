# ai

AI agents as personas, grouped into teams. Each agent is a [Claude Code subagent](https://code.claude.com/docs/en/sub-agents): a Markdown file with YAML frontmatter and a system prompt.

## Teams

| Team | Agents | Shared workspace |
| --- | --- | --- |
| [Product](agents/product-team/README.md) | product-manager, ux-researcher, product-designer, tech-lead, product-analyst, qa-engineer, product-marketing-manager | `docs/product/<feature-slug>/` |
| [Strategy](agents/strategy-team/README.md) | mckinsey-consultant, bcg-consultant, bain-consultant | `docs/strategy/<engagement-slug>/` |

## Install

### For all your projects

1. Clone the repository.
2. Link each agent file into `~/.claude/agents/`.

```sh
git clone https://github.com/hsteinshiromoto/ai.git
cd ai
mkdir -p ~/.claude/agents
for f in "$PWD"/agents/*/*.md; do
  [ "$(basename "$f")" = README.md ] && continue
  ln -sf "$f" ~/.claude/agents/
done
```

Run the loop again after `git pull` if the pull adds new agents.

### For one project

Copy the agent files into the `.claude/agents/` folder of the project.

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
```

### Check the install

Start Claude Code and run `/agents`. The list must show the agents.

## Use

Claude Code calls an agent when your request matches the agent's `description`. You can also name the agent:

```text
Use the product-manager agent to write a brief for bulk invoice export.
```

A subagent cannot call another subagent. The main session runs the team workflow. Each team README gives the workflow and example prompts.

## Add a persona

1. Copy `templates/persona.md` into the team folder.
2. Give the agent a unique `name`. Claude Code loads agents by `name`, not by folder.
3. Write a `description` that names the tasks for the agent.
4. Copy the shared sections from another agent in the same team.

## Licence

[MIT](LICENSE)
