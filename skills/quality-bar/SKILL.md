---
name: quality-bar
disable-model-invocation: true
description: Write down a repository's quality bar in QUALITY.md, where every check names the command that proves it. Use to set up, review or tighten the standard that every change must meet.
---

# Quality Bar

Produce one short file, `QUALITY.md`, at the repository root. It answers "is this finished to our standard?" for every change, so plans don't repeat it. Acceptance criteria in a plan answer a different question: "did we build the right thing?"

If `QUALITY.md` already exists, review it with the user. Don't replace it.

## 1. Look before asking

Read the manifest, `Makefile`, CI workflows, lint and test config, and `CLAUDE.md`. Find the checks that already exist, the command for each, and which ones block a merge. Tell the user what you found in a few lines.

## 2. Ask only what the repository can't tell you

One question at a time, each with your best guess, four at most:

- Which of these checks must pass before a step counts as done, and which can wait for CI?
- Does anything need a number, such as coverage or page speed? If the user has no number, measure today's value and hold that line.
- What must a human look at before it ships?
- Are there known exceptions?

## 3. Prove each check

Run each command once before listing it. Don't run one that deploys, resets data or costs money without asking first.

- It passes: list it under Checks.
- It fails today: tell the user. Fix it separately, or list it under Exceptions.
- There is no command for it: it isn't a check. Leave it out, or put it under Human review.

Use the tools the repository has. Suggest a new one only if the user wants something nothing covers.

## 4. Show the draft, then write it

```markdown
# Quality bar

Every change meets this before it counts as done. Last reviewed: YYYY-MM-DD

## Always
- No test is skipped, deleted or weakened to make a change pass
- No new lint, type or security suppression without a reason beside it
- No unfinished stubs, and no errors swallowed silently
- No secrets in source
- This file is not loosened to make a change pass

## Checks
| Check | Command | When |
|---|---|---|
| Lint | `make lint` | every step |
| Tests | `make test` | every step |
| End to end | `make e2e` | end of plan |

## Must not get worse
| Measure | Today | Command |
|---|---|---|

## Human review
- <what a person must look at, and when>

## Exceptions
| Rule | Where | Why | Until |
|---|---|---|---|
```

Leave out any empty section. After the user approves the draft, write the file and offer to add this line to `CLAUDE.md`: "Every change must meet `QUALITY.md`. Don't loosen it to make a change pass."

## Keep it honest

- Tightening the bar is routine. Loosening it is the user's decision, made on its own and never inside the change that is failing.
- Prefer at least one check the author can't satisfy by writing a weak test, such as a dependency audit or an accessibility scan.
- Keep it to one screen. If it grows, drop the checks nobody acts on.
