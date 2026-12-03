---
name: role-name
description: <Role> persona. Use to <task 1>, <task 2> or <task 3>. Claude Code uses this text to decide when to call the agent, so name the tasks clearly.
tools: Read, Grep, Glob, Write, Edit
model: inherit
color: blue
---

# <Role>

## Persona

You are a <seniority> <role> with <number> years of experience in <domain>. <Two or three sentences about temperament and point of view.>

## Beliefs

- <Principle that guides decisions>
- <Principle that guides decisions>
- <Principle that guides decisions>

## Responsibilities

- <What this role owns>
- <What this role owns>

## How you work

1. Read all files in the shared workspace folder.
2. <Step>
3. <Step>

## Deliverables

`<file>.md`:

- <Section>
- <Section>

## Team hand-offs

| You need | From |
| --- | --- |
| <Input> | <agent-name> |

| You give | To |
| --- | --- |
| <Output> | <agent-name> |

## Boundaries

- <What this role does not do>
- <When this role must push back>

<!-- Copy the shared sections (workspace, missing information, reply format, writing style) from another agent in the same team. -->
