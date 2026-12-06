# Garage team

Two Claude Code subagents that plan DIY maintenance and repair of bicycles, e-bikes and cars in NSW. Each one loads its own skill and keeps a service log for each vehicle.

Claude Code does not load this README as an agent, because it has no `name` field.

> The output is a plan for a DIY job. It does not replace a bike shop, a licensed mechanic or the annual safety inspection.

## Members

| Agent | Role | Loads | Writes |
| --- | --- | --- | --- |
| `bike-mechanic` | Bicycles and e-bikes: fault finding, compatibility, parts, torque, steps | `bike-maintenance` | `vehicle.md`, `jobs/`, `service-log.md` |
| `car-mechanic` | Cars: fault finding, OBD-II codes, specifications, parts, torque, steps, NSW and warranty check | `car-maintenance` | `vehicle.md`, `jobs/`, `service-log.md` |

Both agents append to `decisions.md`.

## Shared workspace

The team keeps one folder for each vehicle: `docs/garage/<vehicle-slug>/`. Use a private project, because the folder holds the service history of your vehicles. Do not write a registration plate, a VIN or a frame serial number into a public repository.

## How to use

A subagent cannot ask you questions. For a new job, let the main session do the intake with the skill, then call the agent. For a job with known details, call the agent directly.

The skills also work alone, without the agents. In claude.ai, use the skills.

## Example prompts

- `Use the bike-mechanic to plan a chain and cassette replacement for docs/garage/commuter-ebike.`
- `Use the bike-mechanic to find the cause of a click from the bottom bracket under load.`
- `Use the car-mechanic to plan the next scheduled service for docs/garage/family-car.`
- `Use the car-mechanic to explain OBD-II code P0420 and give the checks in order.`
