---
name: plan-tldr
description: Show a quick TL;DR of unfinished plans in ./plans (steps still open, superseded ones left out), with progress bars. Use when the user asks for the plan TL;DR, open or unfinished plans, "what's still open", or plan progress at a glance. Read-only; to work on a plan, use plan-executor instead.
---

# Plan TL;DR

A one-screen answer to "which plans still have open steps?". Read-only: never edit a plan.

## Gather

From the repo root:

1. `git fetch -q origin` (skip if there is no remote; say so if it fails).
2. `python3 -I ~/.claude/skills/plan-tldr/scripts/open_plans.py`

The script gives the facts, including each plan's `bar`. Use its bars and counts as they are.

## Decide what is still open

Steps aren't always done in order. When a plan has `open_steps`, those are the numbers still open. When `open_steps` is null, the plan only records a count (`done`), so read its `banner`, `outcome` and `steps` to say which steps remain.

- A step that was superseded, dropped or moved to another plan is **not** open. Leave it out of "Left".
- If the banner doesn't settle it, open the plan file. Don't guess; write "see plan".

## Render

One headline line, then up to three tables, in this order. Skip an empty table.

> **📋 N open plans** · 🟢 a active · 🔒 b waiting · 💤 c shelved

| Section | Which plans |
|---|---|
| `### 🔨 In motion` | in progress, or ready to start |
| `### 🔒 Waiting on a gate` | `blocked`, or a banner or note says it waits on something; name the gate in one line under the heading |
| `### 💤 Parked` | `shelved` |

Columns:

| | Plan | What | Progress | Left |
|---|---|---|---|---|
| 🟢 | **049** | Tidy the docs | `▰▰▱▱▱▱▱▱▱▱` 2/8 | Steps 2–5, 7, 8 |

- Icons: 🟢 in progress · 🔒 blocked · ⏸️ paused · ⚪ not started · 💤 shelved.
- "What" is at most six plain words, not the full title.
- "Left" is step numbers plus, at most, a few words.
- A plan with a `branch` gets "(branch only)" after its name.
- Within a table, most progressed first.

End with:

- `👉 **Next up:**` the one plan and step to do next, from `plans/ROADMAP.md` or `STATUS.md` if they say; otherwise the closest to done that isn't gated.
- A small footer: the source and commit, plus any superseded plans left out and any unreadable files.

No preamble, no closing summary, nothing else.
