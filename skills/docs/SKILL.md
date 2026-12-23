---
name: docs
description: Record why a decision was made, and write or correct documentation so it matches the code. Use when making a technical choice that is expensive to reverse, when asked for a decision record, ADR, README, runbook or changelog, when a change makes existing docs wrong, or when asked whether docs are out of date.
---

# Docs

Write down what the code can't show: why it is this way, what was rejected, and what will catch someone out. Leave out what a reader could see by opening the file.

## Where it goes

Give each fact one home and link to it from elsewhere. Two copies will disagree. Follow the project's own layout first. Otherwise:

| What | Where |
|---|---|
| Why we chose this | a decision record |
| How to run the project | `README.md` |
| What an agent must know every session | `CLAUDE.md`, kept short |
| A trap in one piece of code | a comment beside it |
| How to do an operation, or recover from a failure | a runbook |
| What changed for users | the changelog, if there is one |

## Record a decision

Write one when changing course later would be expensive: a database, a framework, a login method, a data format, a hosting choice. Small choices don't need one.

Continue the project's existing folder, numbering and headings. If there are none, use `docs/adr/NNNN-short-title.md`, a page at most:

```markdown
# NNNN: <The decision, as a statement>

**Status:** accepted, YYYY-MM-DD

## Context
<What forced a choice, and the limits on it.>

## Decision
<What we'll do.>

## Rejected
<Each real alternative, and why not.>

## Consequences
<What gets easier, what gets harder, and what would make us reconsider.>
```

Only the user can accept a decision. Until they do, mark it `proposed`. Record only reasons that someone gave or that you can show. If nobody knows why an old choice was made, say so instead of inventing one.

**Don't rewrite an accepted record.** When the decision changes, write a new one, and mark the old one `superseded by NNNN`.

## Find docs that are out of date

Dates only tell you where to look. A doc edited yesterday can still have a wrong line, and an old one can be right.

1. Start with docs whose code changed after them, and with instructions people follow under pressure, such as recovery steps.
2. List the claims that can be checked: commands, paths, versions, settings, defaults, counts, addresses. Include comments that describe how something works, such as the header of a workflow file.
3. Check each one against the code or by running it. Don't run commands that deploy, delete, cost money, change the user's setup or start background work.
4. Walk through the task as the reader. List what they need that the doc never says, such as a missing setting or how to tell that it worked.

Report each gap, and each wrong claim with its line, what is true now, and how you know. List what you couldn't check. If the same kind of mistake keeps returning, suggest an automatic check.

## Write it

- Say what to do first, then why. Give commands that can be copied, and run them before you publish. Mark any you couldn't run safely as not run.
- Keep every name, number, limit and "unless" when you shorten something. Clearer wording must not change the meaning.
- Explain why in comments, not what. Delete commented-out code, because Git keeps it.
- Remove a number that will go stale, such as a test count, unless someone needs it.
- When you change behavior, search the docs for its old name and fix them in the same change.
