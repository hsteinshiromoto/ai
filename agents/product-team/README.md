# Product team

Seven Claude Code subagents that work as a product team. Each agent is a persona with a role, beliefs, a process, a deliverable and boundaries.

Claude Code does not load this README as an agent, because it has no `name` field.

## Members

| Agent | Role | Writes |
| --- | --- | --- |
| `product-manager` | Problem, outcome, scope, priorities | `brief.md`, `prd.md` |
| `ux-researcher` | User evidence and usability tests | `research.md` |
| `product-designer` | Flows, specs, states, microcopy | `design.md` |
| `tech-lead` | Feasibility, architecture, estimates | `tech-plan.md` |
| `product-analyst` | Metrics, sizing, experiments | `metrics.md` |
| `qa-engineer` | Testability, test plan, readiness | `test-plan.md` |
| `product-marketing-manager` | Positioning, launch, enablement | `launch.md` |

All agents append to `decisions.md`.

## Workflow

```mermaid
flowchart LR
    F[1 Frame<br/>product-manager] --> D[2 Discover<br/>ux-researcher<br/>product-analyst]
    D --> P[3 Define<br/>product-manager<br/>qa-engineer]
    P --> B[4 Design and plan<br/>product-designer<br/>tech-lead<br/>product-analyst]
    B --> V[5 Validate<br/>ux-researcher<br/>qa-engineer]
    V --> L[6 Launch<br/>product-marketing-manager<br/>qa-engineer]
```

1. **Frame.** The product-manager writes `brief.md`.
2. **Discover.** The ux-researcher and the product-analyst work in parallel. They supply evidence, the baseline and the sizing.
3. **Define.** The product-manager writes `prd.md`. The qa-engineer reviews the acceptance criteria.
4. **Design and plan.** The product-designer, the tech-lead and the product-analyst work in parallel.
5. **Validate.** The ux-researcher tests the design. The qa-engineer writes the test plan.
6. **Launch.** The product-marketing-manager writes `launch.md`. The qa-engineer writes the readiness report.

A subagent cannot call another subagent. The main Claude Code session runs the workflow. Tell it which agents to call, in sequence or in parallel.

## Shared workspace

The agents share files in `docs/product/<feature-slug>/` in your project. Each agent reads all files in the folder before it starts. Each agent edits only the files that it owns.

## Example prompts

- `Use the product-manager agent to write a brief for bulk invoice export.`
- `Ask the ux-researcher to write an interview guide for the riskiest assumptions in docs/product/bulk-invoice-export/brief.md.`
- `Run the product team on bulk invoice export. Do the six workflow phases in order. Run the agents in each phase in parallel. Stop after each phase and show me the open questions.`
