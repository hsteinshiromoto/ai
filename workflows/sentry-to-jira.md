# Sentry to Jira bug triage

This workflow turns a Sentry issue into a Jira bug. Claude Code runs it in the main session. The workflow uses the Sentry MCP server to read the issue, and the Atlassian MCP server to write the ticket.

## Rules

1. Log the error as a standalone Bug. Do not attach the bug to an Epic.
2. Set the Component that owns the error, for example `AIML` or `Application`.
3. Add the label `sentry`. The squad board and the backlog filters use this label.
4. Put the Sentry event URL or the Sentry issue URL in the description.
5. If an application error starts in an AIML service, set the Component to `AIML`. Link the bug to the frontend ticket or to the app ticket under the cross-team resolution process.

Rule 1 keeps the bug in the backlog and off the sprint scope of an Epic. Rule 3 makes the bug visible to the squad. Rule 5 keeps one bug per team, and keeps the two bugs connected.

## Settings

The workflow needs five values. Fill them once per project. Keep them in the project `CLAUDE.md`, under a heading `Sentry to Jira settings`.

| Placeholder | Meaning | Example |
| --- | --- | --- |
| `<PROJECT-KEY>` | Jira project key for the squad board | `PLAT` |
| `<COMPONENTS>` | The Component names of the project | `AIML`, `Application`, `Data`, `Platform` |
| `<LABEL>` | The label that the board filters on | `sentry` |
| `<LINK-TYPE>` | The issue link type for the cross-team process | `Relates` |
| `<SENTRY-ORG>` | Sentry organization slug | `acme` |

Run the setup once, before the first triage. The triage stops if the settings are missing.

### Setup step 1: prefill from the Jira MCP server

Read the real values from Jira first. Do not ask the user a question that Jira can answer.

1. Call `mcp__atlassian__getAccessibleAtlassianResources`. Keep the `cloudId`.
2. Call `mcp__atlassian__getVisibleJiraProjects`. Collect the keys and the names. These are the candidates for `<PROJECT-KEY>`.
3. Call `mcp__atlassian__getJiraProjectIssueTypesMetadata` for each candidate project. Check that the project has the issue type `Bug`.
4. Call `mcp__atlassian__getJiraIssueTypeMetaWithFields` for the `Bug` issue type. Read three things from the field list:
   - the allowed values of the `components` field. These are the candidates for `<COMPONENTS>`.
   - the name of the field that holds the Epic, for example `parent` or `customfield_10014`. Step 6 of the triage must leave this field empty.
   - whether the `labels` field is on the create screen.
5. Call `mcp__atlassian__getIssueLinkTypes`. The names are the candidates for `<LINK-TYPE>`.
6. Call `mcp__atlassian__searchJiraIssuesUsingJql` with `project = <candidate> AND labels = sentry ORDER BY created DESC`. A result means the squad already uses the label `sentry`.
7. Call `mcp__sentry__find_organizations`. The slugs are the candidates for `<SENTRY-ORG>`.

Write a draft settings table from the results. Mark each value `found` or `unknown`. Say which Jira call gave each value.

### Setup step 2: confirm with /grill-me

The skill `grill-me` sets `disable-model-invocation: true`. The session cannot start it, and the session must not copy its method by other means. The user starts it.

Show the user the draft settings table. Then ask the user to type this line, and stop until the user answers.

```text
/grill-me Fill the settings table in workflows/sentry-to-jira.md. Use the Jira MCP results above as the pre-filled options.
```

The skill asks through the AskUserQuestion tool. Each question carries three pre-filled answers and a free-text slot. Map the draft table to the questions:

| Question | Three options come from |
| --- | --- |
| Which Jira project holds the squad board? | The project keys from call 2 |
| Which Component does an AIML error get? | The Component names from call 4 |
| Which Component does an application error get? | The Component names from call 4 |
| Which label do the board filters use? | `sentry`, plus any label that call 6 found |
| Which link type joins the AIML bug and the app ticket? | The link type names from call 5 |

A value that the Jira calls did not return stays a question. Never invent a Component name, a label or a link type. A wrong Component name makes `createJiraIssue` fail.

### Setup step 3: save the answers

Write the answers into the project `CLAUDE.md`, under the heading `Sentry to Jira settings`. Add the name of the Epic field, and the note that the field stays empty. The next triage reads this section and skips the setup.

## Steps

Before step 1, read the section `Sentry to Jira settings` in the project `CLAUDE.md`. If the section does not exist, run the setup above and stop.

1. Read the Sentry issue. Call `mcp__sentry__get_sentry_resource` with the Sentry URL, or call `mcp__sentry__get_issue_details` with the issue ID. Get the title, the culprit, the service, the first stack frame in your own code, the event count, and the user count.
2. Find the service that raises the error. Use the stack trace, not the page that shows the error. A frontend page that calls a model service is not the source of a model error.
3. Pick one Component from `<COMPONENTS>`. If the source service is a model service or an inference service, pick `AIML`. If the source is a web service or an API service, pick `Application`.
4. Search for a duplicate bug. Call `mcp__atlassian__searchJiraIssuesUsingJql` with `project = <PROJECT-KEY> AND labels = <LABEL> AND text ~ "<error class>"`. If a bug exists, add a comment with the new Sentry URL. Stop here.
5. Write the description from the template below.
6. Create the bug. Call `mcp__atlassian__createJiraIssue` with the project key `<PROJECT-KEY>`, the issue type `Bug`, the Component from step 3, and the label `<LABEL>`. Do not set a parent field. A parent field makes the bug a child of an Epic.
7. If step 3 gives the Component `AIML`, and a frontend ticket or an app ticket exists for the same user problem, call `mcp__atlassian__createIssueLink` with the link type `<LINK-TYPE>`. Link the new bug to that ticket.
8. If no frontend ticket exists, write the user-facing symptom in the description, and say which team sees it. The squad creates the other ticket.
9. Link the Jira issue back to Sentry. Call `mcp__sentry__link_issue` with the Sentry issue ID and the new Jira issue key.
10. Report the Jira key, the Component, the label, and the link to the user.

## Description template

```text
h3. What happens

<One sentence. What the user sees, or what the service fails to do.>

h3. Sentry

* Issue: <https://sentry.io/organizations/<SENTRY-ORG>/issues/<id>/>
* Event: <https://sentry.io/organizations/<SENTRY-ORG>/issues/<id>/events/<event-id>/>
* First seen: <date>
* Events: <count>   Users affected: <count>
* Release: <release>   Environment: <environment>

h3. Error

{code}
<error class>: <error message>
  at <file>:<line>  (<function>)
{code}

h3. Source

Service: <service name>
Component: <AIML | Application | ...>

h3. Cross-team

<Jira key of the frontend ticket or the app ticket, or: none yet.>
```

## Checklist

Check each item before you report the ticket to the user.

- [ ] The issue type is `Bug`.
- [ ] The bug has no parent and no Epic link.
- [ ] The bug has one Component.
- [ ] The bug has the label `<LABEL>`.
- [ ] The description holds the Sentry URL.
- [ ] An AIML bug links to the frontend ticket, or the description says that no ticket exists.

## Cross-team resolution

An application error that starts in an AIML service gets two tickets. The AIML bug holds the fix. The frontend ticket or the app ticket holds the user-facing symptom and the workaround.

| Ticket | Component | Owner | Holds |
| --- | --- | --- | --- |
| AIML bug | `AIML` | The AIML squad | The root cause and the fix |
| App ticket | `Application` | The squad that owns the surface | The symptom, the workaround, the release check |

The two tickets stay linked with `<LINK-TYPE>`. Each squad closes its own ticket. The app ticket closes after the AIML fix reaches production.

## Example prompts

- `Triage https://sentry.io/organizations/acme/issues/5512345678/ with the Sentry to Jira workflow.`
- `Create the Jira bug for Sentry issue 5512345678. The stack trace starts in the ranking service, so use the AIML component.`
- `Triage the top five unresolved Sentry issues from the last 7 days. Stop before you create each ticket and show me the draft.`
