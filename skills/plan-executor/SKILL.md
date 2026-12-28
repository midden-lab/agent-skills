---
name: plan-executor
description: Execute implementation plans from the ./plans/ directory step by step. Use when asked to "work on the next feature", "continue the current plan", "execute plan", or any reference to picking up planned work. Implements one step at a time, proves it, respects review gates and tracks progress. For a progress summary, use plan-tldr.
---

# Plan Executor

Build one plan step at a time, as written, and prove each one. If the repository documents its own plan conventions, such as `plans/README.md`, they win over this file. A field here that they don't mention, such as `done_steps`, isn't a conflict: keep it.

**Ask with `AskUserQuestion` whenever you need a decision,** except while a diff or plan is open for review (part 6). Then list the choices in your message, numbered, with your recommendations. A question in plain text looks like a finished turn, and work stalls unnoticed. Give the context first, make each option say what will happen, and ask one decision at a time unless they're small and separate.

## 1. Pick the plan and step

Use the plan the user named. Otherwise read only the frontmatter of the files in `./plans/`, and take the `in-progress` plan, or else the `pending` one with the lowest `priority` number. If several are in progress, ask which. Don't pick up `blocked`, `shelved` or `superseded` plans unless asked.

The step is the lowest number not in `done_steps`, unless the user names another. List the plan's headings with line numbers, then read from the top through the sections that apply to every step, any Notes, and this step. Read the whole plan if it's short or the user asks.

**No `done_steps`?** A `steps_completed` of 0 means none are done, and one equal to `steps_total` means all are. Anything between doesn't say which: work it out from the plan's notes and the code, confirm the list with the user, and add `done_steps`.

## 2. Stop at review gates

If the step has `**Requires review:** true`, show its title, instructions and criteria, then ask: **Proceed**, **Skip this step** or **Discuss first**. Do this every time. Standing approval never covers a review gate.

## 3. Build it

- Change only the files the step lists, plus tests it needs and docs it makes wrong. Read them first.
- Check any `UNVERIFIED` claim before relying on it.
- **Before starting the project's database or services,** find out what else would wake up. A background worker may start contacting real sites. If you can't rule it out, use a throwaway database on another port, and remove it afterwards.
- Use the `test-first` skill when behavior changes, the `debug` skill when something breaks, and the `docs` skill when the change makes existing docs wrong.
- Write the simplest thing that meets the criteria. In a large step, get one piece working before the next.
- Leave unrelated problems alone, and list them as "Noticed, not touched".

**If the plan is wrong or doesn't match the code, stop and ask.** Offer to follow it as written, apply your suggested change, or revise the plan. Don't quietly fix it. Treat a missing dependency, or a cause outside the step, the same way.

If the step deploys, or merges something that deploys, follow the `launch` skill before doing it. **Run remaining** isn't a go-ahead to deploy.

## 4. Prove it

- Run the command, or look at the result, that proves each criterion. "Should work" isn't evidence.
- Meet `QUALITY.md` if there is one. Otherwise run the repository's tests, lint and build.
- Check `git status` and `git diff`: only this step's files, its tests, docs it made wrong and the plan should have changed because of you.
- **If the step changed code,** run the `change-review` skill before the user sees the diff. For a step marked `**Requires review:** true`, always do its full review.

Tick what you proved, with the evidence on the same line: `- [x] Returns 401 when the token has expired (auth.test.ts, 14 passed)`. An unproven criterion means the step isn't done, so ask how to proceed.

## 5. Record it

Add the step to `done_steps` (sorted, inline), set `steps_completed` to its length, and set `status` to `in-progress`, or to `complete` when every step is done. Before marking a plan complete, check its **Success** line if it has one.

For a skipped step, leave its criteria unticked and add `Skipped by user, YYYY-MM-DD` under its title. Don't add it to `done_steps`: a skipped step isn't done. If only skipped steps remain, name them and ask whether to close the plan. If the user agrees, set `complete` and list them at the top of the plan. Set `blocked` only if the user agrees nothing can move.

Apart from this and any record the repository's conventions ask for, such as an outcome note, don't edit the plan. What it asks for is the user's decision.

## 6. Show the diff

Record first, so the user reviews the plan's changes along with the code. Then open the uncommitted changes in a popup when a review step changed code, before any commit, or when the user asks to see them. Under **Run remaining**, also do it once the plan is finished.

```bash
REPO=$(git rev-parse --show-toplevel)
herdr plugin pane open --plugin annotate --entrypoint doc --placement popup \
  --width 90% --height 85% --focus --cwd "$REPO" \
  --env PLANNOTATOR_TUI_REVIEW=uncommitted --env PLANNOTATOR_TUI_REPO="$REPO" \
  --env PLANNOTATOR_TUI_DELIVER_TO="$HERDR_PANE_ID"
```

- **Don't use `AskUserQuestion` here.** The popup covers the question, and comments can't arrive while one is waiting. Say what changed, ask the user to review it, and end your turn.
- Their comments arrive as your next message. Make those changes, correct the record if they affect it, then show the diff again. Neither comments nor closing the popup is approval: commit only when they say so.
- For work already committed, replace `uncommitted` with `commit:<sha>` or `base:<branch>`.
- If `HERDR_ENV` isn't `1` or the command fails, say why and suggest `/diff` or `git diff`. Don't install anything without asking.

## 7. Report and continue

Say what changed, the evidence, anything surprising, and what you noticed but didn't touch. Then ask: **Continue** with the next open step (name it, and say if it has a review gate), **Run remaining**, or **Pause here**. When the plan is finished, report that and ask before starting another.

**Run remaining** is standing approval for this plan only. It skips the question between steps, but never review gates, blockers or conflicts with the plan.
