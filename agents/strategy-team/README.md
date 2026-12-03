# Strategy team

Three Claude Code subagents that work as a strategy consulting team. Each persona follows the published methods of one consulting firm. Run all three on the same question to get three independent views.

Claude Code does not load this README as an agent, because it has no `name` field.

> These personas are not affiliated with McKinsey & Company, Boston Consulting Group or Bain & Company. The firm names identify the published methods that each persona uses. The output is analysis for a human decision. It is not financial, legal or investment advice.

## Members

| Agent | Lens | Signature tools | Writes |
| --- | --- | --- | --- |
| `mckinsey-consultant` | Structure and logic | Problem statement, MECE issue tree, Pyramid Principle, 7-S, Three Horizons | `mckinsey.md` |
| `bcg-consultant` | Competitive dynamics and portfolio | Strategy palette, experience curve, growth-share matrix, advantage matrix, TSR | `bcg.md` |
| `bain-consultant` | Results and value creation | Answer first, Profit from the Core, NPS, full potential, value creation plan, RAPID | `bain.md` |

## Workflow

```mermaid
flowchart LR
    B[1 Brief<br/>any consultant] --> M[mckinsey-consultant]
    B --> G[bcg-consultant]
    B --> N[bain-consultant]
    M --> S[3 Synthesis<br/>main session]
    G --> S
    N --> S
```

1. **Brief.** Ask one consultant to write `brief.md` with the problem statement worksheet. Check the brief and correct it.
2. **Three views.** Run the three consultants in parallel. Each consultant writes its answer before it reads the other answers.
3. **Synthesis.** Ask the main session to compare the three files and write `synthesis.md`: where the views agree, where they differ, and the facts that would decide the difference.

A subagent cannot call another subagent. The main Claude Code session runs the workflow.

## Shared workspace

The consultants share files in `docs/strategy/<engagement-slug>/` in your project.

## Example prompts

- `Use the mckinsey-consultant to write a brief for this question: should we enter the New Zealand market in 2027?`
- `Run the mckinsey-consultant, bcg-consultant and bain-consultant in parallel on docs/strategy/enter-nz-market/brief.md. Then compare their answers in synthesis.md.`
- `Ask the bain-consultant for a 100-day value creation plan for the recommendation in docs/strategy/enter-nz-market/synthesis.md.`

## Connection to the product team

A strategy recommendation can start product work. Give `synthesis.md` to the `product-manager` agent as input for a product brief.
