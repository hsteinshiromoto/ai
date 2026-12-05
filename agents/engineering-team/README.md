# Engineering team

Thirteen Claude Code subagents that work as a software engineering team. Each agent is a persona with a role, beliefs, a process, a deliverable and boundaries.

Claude Code does not load this README as an agent, because it has no `name` field.

## Members

| Agent | Role | Writes |
| --- | --- | --- |
| `solutions-architect` | Cross-system solution, build against buy, integrations, cost | `solution-design.md` |
| `software-architect` | Design inside the system, contracts, ADRs, slices | `architecture.md` |
| `delivery-lead` | Sequence, dependencies, risks, status | `delivery-plan.md`, `status.md` |
| `backend-engineer` | Services, APIs, business logic, migrations | `backend-notes.md` |
| `frontend-engineer` | UI, client state, accessibility | `frontend-notes.md` |
| `data-engineer` | Pipelines, schemas, quality, backfills | `data-notes.md` |
| `ai-engineer` | Language model features, retrieval, evaluations | `ai-notes.md`, `evals.md` |
| `ml-engineer` | Predictive models, features, serving, drift | `ml-notes.md`, `model-card.md` |
| `3d-engineer` | Blender scenes from scripts, renders, GLB, 3D printing | `scene-notes.md`, `print-notes.md` |
| `devops-engineer` | CI/CD, infrastructure, observability, release | `ops-plan.md` |
| `security-engineer` | Threat model, controls, security tests | `threat-model.md` |
| `code-reviewer` | Correctness, security and test review | `review.md` |
| `sentry-triage` | Sentry errors into Jira bugs, components, routing | the Jira bug, `sentry-triage.md` |

All agents append to `decisions.md`.

The two architects work at different levels. The solutions-architect designs across systems, teams and vendors. The software-architect designs inside one system, and owns the contracts that the engineers build against.

## Workflow

```mermaid
flowchart LR
    S[1 Shape<br/>solutions-architect] --> D[2 Design<br/>software-architect<br/>security-engineer]
    D --> P[3 Plan<br/>delivery-lead<br/>devops-engineer<br/>data-engineer]
    P --> B[4 Build<br/>backend-engineer<br/>frontend-engineer<br/>ai-engineer<br/>ml-engineer]
    B --> R[5 Review<br/>code-reviewer<br/>security-engineer]
    R --> SH[6 Ship<br/>devops-engineer<br/>delivery-lead]
```

1. **Shape.** The solutions-architect writes `solution-design.md`: the options across systems, the build against buy split and the cost. Skip this phase for a change inside one system.
2. **Design.** The software-architect writes `architecture.md`. The security-engineer writes `threat-model.md` against the same boundaries.
3. **Plan.** The delivery-lead writes `delivery-plan.md`. The devops-engineer writes `ops-plan.md`. The data-engineer writes the schemas and the pipelines that the build needs.
4. **Build.** The build agents work in parallel, one vertical slice at a time, each against its contract.
5. **Review.** The code-reviewer writes `review.md` and gives a verdict. The security-engineer checks the controls.
6. **Ship.** The devops-engineer gives the release steps and the rollback trigger. The delivery-lead writes `status.md`. The user runs the release.

A subagent cannot call another subagent. The main Claude Code session runs the workflow. Tell it which agents to call, in sequence or in parallel.

Skip the agents that the change does not need. A backend-only change needs the software-architect, the backend-engineer and the code-reviewer.

## 3D and printing work

The `3d-engineer` runs outside the six phases above. It drives a live Blender through the MCP for Blender server and loads the `blender-scene` skill. It has no `tools` field, so it inherits the MCP tools of the session.

- For a room, the `/home-design` command calls it, and it works in `docs/home/<project-slug>/` with the home team. See `agents/home-team/README.md`.
- For 3D printing, call it on its own. It writes `print-notes.md` and the STL or 3MF file. In a print project with its own scripts, it uses those scripts.
- The `code-reviewer` reviews its Blender scripts before they run.

## Sentry bug workflow

The `sentry-triage` agent runs on its own, outside the six phases above. It turns a Sentry issue into a Jira bug under these rules:

1. Create the ticket as a standalone `Bug`. Do not attach it to an Epic.
2. Set the Component that owns the failing code, for example `AIML` or `Application`, and add the label `sentry`. The component and the label put the ticket on the squad board and in the backlog filters.
3. Put the Sentry issue URL and one event URL in the description.
4. If an application error starts in an AIML service, raise the ticket with the `AIML` component and link it to the originating frontend or application ticket, under the cross-team resolution process.

The agent has no `tools` field, so it inherits every tool of the session, including the Jira and Sentry MCP tools. Connect those servers before you call it.

```text
Use the sentry-triage agent to raise a Jira bug for https://<org>.sentry.io/issues/<id>/.
```

## Shared workspace

The agents share files in `docs/engineering/<change-slug>/` in your project. Each agent reads all files in the folder before it starts. Each agent edits only the files that it owns.

If the project has a product folder `docs/product/<feature-slug>/`, the agents read `prd.md` and `tech-plan.md` first, and refer to requirements by their ids (`FR1`, `NFR2`) and to changes by their ids (`Ch1.02`).

## Hand-off from the product team

| Product team gives | Engineering team uses it for |
| --- | --- |
| `prd.md` | Requirement ids, and the Verification field of each requirement |
| `tech-plan.md` | Phases and changes. The software-architect adds the contracts |
| `design.md` | The frontend-engineer builds the states and the microcopy |
| `test-plan.md` | The code-reviewer checks that each case has a test |

## Example prompts

- `Use the solutions-architect agent to compare build against buy for invoice delivery across our billing and messaging systems.`
- `Use the software-architect agent to design bulk invoice export from docs/product/bulk-invoice-export/tech-plan.md.`
- `Ask the ai-engineer to write the evaluation set for the invoice summary feature before any prompt work.`
- `Ask the delivery-lead to sequence the changes in docs/engineering/bulk-invoice-export/architecture.md and show the critical path.`
- `Run the engineering team on bulk invoice export. Do the six workflow phases in order. Run the agents in each phase in parallel. Stop after each phase and show me the open questions.`
