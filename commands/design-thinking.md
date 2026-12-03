---
description: "Run the Stanford d.school 5-stage design-thinking process on a problem"
argument-hint: "[the problem to work on]"
disable-model-invocation: true
---

# Design thinking

Run this only when the user types `/design-thinking`. The process suits human-centred, open-ended problems with several plausible solutions. It does not suit a bug fix, a lookup or a question with one correct answer.

The main session runs this process. It spawns every stage agent with the Agent tool. A subagent cannot spawn another subagent, so this is a command and not a persona.

## Operating manual

Read `~/.claude/templates/DesignThinkingTeam.md` as your first action, then follow it exactly:

- The fit check comes first.
- The lite tier is the default.
- Each stage ends at a gate that the user approves.
- Every claim carries an `EVIDENCE`, `SIMULATED` or `ASSUMPTION` label.
- The guardrails in the manual override anything in this file.

If the file is missing, stop and report the path. Do not improvise the process.

## Stage agents

The manual names the stage personas: user-researcher, synthesizer, curator, prototyper, persona tester and critic. They are roles that you write into the `ROLE` line of each spawn prompt. They are not registered agent names. Spawn them all with `subagent_type: "general-purpose"`.
