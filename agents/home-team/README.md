# Home team

Three Claude Code subagents that design and plan home decoration and renovation in NSW. They work with the `3d-engineer` of the engineering team for 3D models in Blender, and with the `code-reviewer` for the review of the Blender scripts.

Claude Code does not load this README as an agent, because it has no `name` field.

> The output is a plan for a human decision. It is not legal advice, and it does not replace a licensed trade, a builder, an engineer or the strata manager.

## Members

| Agent | Role | Writes |
| --- | --- | --- |
| `interior-designer` | Brief, style, palette, lighting, layout, shopping list, home plan, render review | `brief.md`, `design.md`, `layout/`, `shopping-list.md`, `home-plan.md` |
| `handyperson` | Installation jobs, fixings, equipment, steps, time, cost, buildability review | `jobs.md` |
| `home-compliance-advisor` | NSW licences, strata by-laws, tenancy, asbestos and lead, approvals | `compliance.md` |
| `3d-engineer` (engineering team) | Blender scene from scripts, renders, GLB, 3D printing | `scene-notes.md`, `blender/`, `renders/` |
| `code-reviewer` (engineering team) | Review of the Blender scripts before they run | `review.md` |

All agents append to `decisions.md`. Each home persona ends its file with a `## Verdict` section when the main session asks for a review.

## Workflow

The `/home-design` command runs this workflow. It owns the phase map.

```mermaid
flowchart LR
    I[0 Intake<br/>main session] --> S[1 Survey<br/>interior-designer]
    S --> D[2 Design<br/>interior-designer<br/>home-compliance-advisor]
    D --> SC[3 Script<br/>3d-engineer]
    SC --> SR[4 Script review<br/>code-reviewer]
    SR --> R[5 Render<br/>3d-engineer]
    R --> V[6 Review<br/>interior-designer<br/>handyperson<br/>home-compliance-advisor]
    V --> C[7 Close<br/>main session]
```

Phases 3 to 5 need Claude Code and the MCP for Blender server. Without them, the workflow skips to phase 6 and reviews the plan without renders.

A subagent cannot call another subagent. The main Claude Code session runs the workflow.

## Shared workspace

The team shares files in `docs/home/<project-slug>/` in your project. In the whole home mode, each room has its own folder `docs/home/<project-slug>/<room-slug>/`. Use a private project, because the folder holds your floor plan.

## Skills

| Agent | Loads |
| --- | --- |
| `interior-designer` | `home-decor`, `drawio-floorplan` |
| `handyperson` | `home-diy-job` |
| `3d-engineer` | `blender-scene` |

## Example prompts

- `/home-design style the living room`
- `/home-design plan the renovation of the whole apartment`
- `Use the handyperson to write the jobs for docs/home/living-room/design.md.`
- `Use the home-compliance-advisor to check docs/home/apartment-2027/home-plan.md against the strata by-laws in by-laws.pdf.`
- `Use the 3d-engineer to model a PACKOUT insert for the tool in photo.jpg, and export a 3MF.`
