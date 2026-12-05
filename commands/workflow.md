---
description: "Run the product and engineering personas through a phase-gated workflow"
argument-hint: "[what you want built, or: next]"
disable-model-invocation: true
---

# Workflow

Run this only when the user types `/workflow`. Multi-phase work earns it. A question, a typo fix or a single-file edit does not.

Every agent name in the phase map is a real registered `subagent_type`. Resolution is strict, so an unknown name fails with `Agent type '<name>' not found`. Do not invent roles.

This command owns the phase map. The team READMEs describe the teams; they do not define the sequence.

## Workspace

One run uses one slug for both folders:

- `docs/product/<slug>/` holds the product artefacts.
- `docs/engineering/<slug>/` holds the engineering artefacts.
- `docs/engineering/<slug>/status.md` holds the run state, for every phase.

Create `status.md` at triage, before any other file. The delivery-lead owns it from phase 6. Until then this command writes it.

Each agent reads every file in both folders before it starts. Each agent writes only the files it owns. All agents append to `decisions.md`.

## Resume

`/workflow` with no argument, or `/workflow next`, reads `status.md` and enters the first phase that is not `done`. `/workflow <phase>` re-enters a named phase.

`status.md` carries this table. Update it when a phase ends:

```markdown
# Status

| Phase | State | Verdict | Date |
| --- | --- | --- | --- |
| 0 Triage | done | SIMPLE | 2026-12-03 |
| 1 Frame | done | - | 2026-12-03 |
| 2 Discover | skipped | - | - |
| 3 Define | in progress | - | - |
```

A phase is `pending`, `in progress`, `done` or `skipped`.

## Phase map

| Phase | Agents | Writes | Gate |
| --- | --- | --- | --- |
| 0 Triage | `product-manager` | `status.md` | Complexity |
| 1 Frame | `product-manager` | `brief.md` | - |
| 2 Discover | `ux-researcher`, `product-analyst` | `research.md`, `metrics.md` | - |
| 3 Define | `product-manager`, `qa-engineer` | `prd.md`, `test-plan.md` | - |
| 4 Shape | `solutions-architect` | `solution-design.md` | - |
| 5 Design | `software-architect`, `security-engineer`, `product-designer` | `architecture.md`, `threat-model.md`, `design.md` | Plan |
| 6 Plan | `tech-lead`, `delivery-lead`, `devops-engineer`, `data-engineer` | `tech-plan.md`, `delivery-plan.md`, `ops-plan.md`, `data-notes.md` | - |
| 7 Build | `backend-engineer`, `frontend-engineer`, `data-engineer`, `ai-engineer`, `ml-engineer` | `*-notes.md` | - |
| 8 Review | `code-reviewer`, `security-engineer` | `review.md` | Build |
| 9 Test | `qa-engineer` | test results in `status.md` | Test |
| 10 Ship | `devops-engineer`, `delivery-lead`, `product-marketing-manager` | `status.md`, `launch.md` | - |
| 11 Close | this session | `README.md`, `CHANGELOG.md`, journal | - |

Run the agents within one phase in parallel. Issue their Agent tool calls in a single message.

Skip the phases the change does not need. Record every skip in `status.md`. A backend change inside one system needs phases 0, 5, 7, 8, 9 and 11.

## Gates

Three phases end with a verdict. The gating agent writes a `## Verdict` section with `PASS` or `NEEDS WORK` and the blocking findings.

| Gate | Agent | On NEEDS WORK |
| --- | --- | --- |
| Plan | `software-architect`, against its own checklist | Revise `architecture.md` and re-run phase 5 |
| Build | `code-reviewer` | Fix the findings and re-run phase 7 |
| Test | `qa-engineer`, which runs `/sanity-check` | Fix the failures and re-run phase 7 |

The `software-architect` reviews its own plan. Ask it for the checklist and the evidence for each item, not for an opinion.

The `qa-engineer` maps each test result to a requirement id from `prd.md`.

## Phase behaviour

**0 Triage.** The `product-manager` classifies the request as `SIMPLE` or `COMPLEX` and returns the brief and the verdict. A simple request goes straight to phase 5. A complex request with clear requirements continues to phase 1. For a complex request with unclear requirements, stop and ask the user to run `/grill-me` themselves. `grill-me` sets `disable-model-invocation`, so no agent can launch it and there is no workaround.

**3 Define.** The `product-manager` writes `prd.md` from `~/.claude/templates/ProductRequirementsDocument.md`. Requirements carry ids (`FR1`, `NFR2`). Every later phase refers to them by id.

**4 Shape.** Skip this phase for a change inside one system.

**6 Plan.** The `tech-lead` writes `tech-plan.md` from `~/.claude/templates/PLAN.md`. Changes carry ids (`Ch1.02`).

**7 Build.** One vertical slice at a time, each agent against its contract from `architecture.md`. The agents ask the user before they modify a file.

**11 Close.** Update the project `README.md` and `CHANGELOG.md`, then run the `journal` skill.

## Stop at every gate

End each phase with the artefacts it produced, the open questions and the verdict where there is one. Wait for the user before the next phase.

## Registered agents

`product-manager`, `ux-researcher`, `product-designer`, `tech-lead`, `product-analyst`, `qa-engineer`, `product-marketing-manager`, `solutions-architect`, `software-architect`, `delivery-lead`, `backend-engineer`, `frontend-engineer`, `data-engineer`, `ai-engineer`, `ml-engineer`, `devops-engineer`, `security-engineer`, `code-reviewer`, `general-purpose`, `Explore`.

`3d-engineer` is installed but has no phase. `/home-design` calls it for rooms, and the user calls it for 3D printing.

`sentry-triage` is installed but has no phase. It turns a production Sentry issue into a Jira bug, which starts from an alert and not from a feature request. Use `workflows/sentry-to-jira.md` for that path.

The strategy personas are not installed globally. Copy them into a project to use them.
