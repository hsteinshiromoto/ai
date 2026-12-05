---
description: "Run the home team and the 3d-engineer through a phase-gated room or whole home design"
argument-hint: "[the room or home to design, or: next]"
disable-model-invocation: true
---

# Home design

Run this only when the user types `/home-design`. A room design or a whole home plan earns it. A question about one product or one DIY job does not. For one job, use the `home-diy-job` skill. For one product, use the `purchase-research` skill.

Every agent name in the phase map is a registered `subagent_type`. In the claude.ai plugin, the names carry the prefix `hsteinshiromoto-ai:`, for example `hsteinshiromoto-ai:interior-designer`. Use the name that the Agent tool lists. Do not invent roles.

This command owns the phase map. `agents/home-team/README.md` describes the team. It does not define the sequence.

## Workspace

One run uses one folder: `docs/home/<project-slug>/`. In the whole home mode, each room has its own folder `docs/home/<project-slug>/<room-slug>/`.

- Run this command in a private project. If the current repository is public, stop and ask the user for a private folder.
- `docs/home/<project-slug>/status.md` holds the run state.
- Each agent reads every file in the folder before it starts. Each agent writes only the files it owns. All agents append to `decisions.md`.

## Resume

`/home-design` with no argument, or `/home-design next`, reads `status.md` and enters the first phase that is not `done`. `/home-design <phase>` enters a named phase again.

`status.md` carries this table. Update it when a phase ends:

```markdown
# Status

Mode: one room | whole home
Room: <room-slug>, or the room order for a whole home

| Phase | State | Verdict | Date |
| --- | --- | --- | --- |
| 0 Intake | done | - | 2026-12-06 |
| 1 Survey | skipped | - | - |
| 2 Design | in progress | - | - |
```

A phase is `pending`, `in progress`, `done` or `skipped`.

## Phase map

| Phase | Agents | Writes | Gate |
| --- | --- | --- | --- |
| 0 Intake | this session | `status.md`, intake answers | User confirms the brief |
| 1 Survey | `interior-designer` | `layout/` | - |
| 2 Design | `interior-designer`, `home-compliance-advisor` | `brief.md`, `design.md`, `layout/`, `shopping-list.md`, `compliance.md` | User approves the design |
| 3 Script | `3d-engineer` | `blender/`, `scene-notes.md` | - |
| 4 Script review | `code-reviewer` | `review.md` | Scripts |
| 5 Render | `3d-engineer` | `renders/`, `scene-notes.md` | User approves the draft |
| 6 Review | `interior-designer`, `handyperson`, `home-compliance-advisor` | `design.md`, `jobs.md`, `compliance.md` | Review |
| 7 Close | this session | `home-plan.md` check, summary | - |

Run the agents within one phase in parallel. Issue their Agent tool calls in a single message.

## Phase behaviour

**0 Intake.** Load the `home-decor` skill. Ask its intake questions with AskUserQuestion, in rounds. The first question is the mode: one room or the whole home. Let the user choose. Do not choose for the user. If the goal itself is not clear, stop and ask the user to run `/grill-me`. `grill-me` sets `disable-model-invocation`, so no agent can start it. If the user wants a 3D model, ask which asset sources it can use, from the `home-decor` skill, and record them under "Asset sources". Write the confirmed answers into `status.md` under "Intake", and give them to the `interior-designer` in phase 1 or 2.

**1 Survey.** Skip this phase if a plan to scale exists. The `interior-designer` draws or reads the plan with `drawio-floorplan`. Ask the user for each measurement that the plan needs. Do not let an agent assume a ceiling height.

**2 Design.** The `interior-designer` writes the brief, the design, the layout and the shopping list. The `home-compliance-advisor` checks the brief and the planned work at the same time. Show the design to the user and wait for approval.

**3 Script.** Skip phases 3, 4 and 5 if the user does not want a 3D model, or if the session has no MCP for Blender tools. Record the reason in `status.md`. Tell the `3d-engineer` to write the scripts and not to run them.

**4 Script review.** The `code-reviewer` reviews `blender/*.py` against the script limits of the `blender-scene` skill: no `os`, `subprocess`, `socket`, `shutil` or `urllib`, no network connection, no file outside the workspace folder, one named collection for each script, and a second run that gives the same scene.

**5 Render.** When the `3d-engineer` asks for a generator, ask the user for that one item, with the cost. Give the answer back. Tell the `3d-engineer` to save the `.blend` file, run the reviewed scripts, check the keeps and render the draft. Show the draft renders to the user and wait for approval. Then the `3d-engineer` renders the final images and exports the GLB.

**6 Review.** The three home personas review in parallel. Each one ends its file with `## Verdict`.

**7 Close.** In the whole home mode, check that `home-plan.md` lists the room order, the trades, the approvals, the budget and the time. If more rooms remain, set the next room in `status.md` and go back to phase 1 for that room. Then give the user the summary: the renders, the total cost against the budget, the approvals to start first, and the first job. Offer to plan each DIY job with `home-diy-job`.

## Gates

| Gate | Agent | On NEEDS WORK |
| --- | --- | --- |
| Scripts | `code-reviewer` | The `3d-engineer` fixes the scripts. Run phase 4 again. |
| Review | `interior-designer`, `handyperson`, `home-compliance-advisor` | The owner of each finding fixes it. Run the phase of that owner again, then phase 6. |

A gate passes only when every gating agent writes `PASS`.

## Stop at every gate

End each phase with the files it produced, the open questions and the verdict where there is one. Wait for the user before the next phase.

## Registered agents

`interior-designer`, `handyperson`, `home-compliance-advisor`, `3d-engineer`, `code-reviewer`.

The home team must be installed for this command to work. In the claude.ai plugin, it is part of the plugin.
