---
name: skeptic
description: Try to prove a plan, change, decision or report wrong before relying on it, by checking its claims against the code and running what can be run. Use when the user asks for a skeptic review or audit, to red-team, stress-test or poke holes in something, or what gaps or mistakes it has, and before a step that is hard to undo. For a finished code change, use change-review instead. For the routine check of a plan in ./plans before the user reads it, use plan-review.
---

# Skeptic

Assume the work is wrong and look for where. Rereading it isn't a review: every claim that matters gets checked against something outside the document.

**What the user asked for sets what happens next:**

- "Review it": report only, and change nothing.
- "Review it, then proceed": fix clear mistakes, tell the user what you changed, and carry on. Stop if a finding changes the goal, scope, cost or risk they agreed to.
- "Brief": check only the claims that would hurt most if wrong.
- Nobody asked, but the next step is hard to undo: report, and ask before changing the work.

## 1. Pin it down

Say what is under review, and what it must achieve. For code, name the commit and check that the working copy matches it. If the requirements are missing, that is the first finding.

## 2. List what it depends on

Pick out the claims it can't survive without, including the ones it never states. Start with those that are hard to undo, or that nobody would notice failing.

## 3. Try to break each one

Use the strongest check available: run it on a disposable copy with outgoing calls blocked or faked, then read the real code or live settings, then official documentation. Your memory isn't a check.

- **Will it work as written?** Follow the steps in order. Does each file, function, flag and command exist and do what the text says? Could each acceptance check pass, and would it fail if the work were wrong?
- **What does the safety net miss?** Would the tests, health check, backup or rollback notice the likeliest failure? Does the rollback share the fault?
- **What is missing?** Callers, scheduled jobs, existing data, a fresh install, the live rollout.
- **What should go?** Steps that solve a problem with no evidence behind it, or that repeat something already done.
- **Are the facts right?** Recompute numbers from the source. Open the cited page. Check that it says what it's quoted as saying.

On a live system only look, unless the user has agreed to more. Ask before anything that costs money.

## 4. Get a fresh pair of eyes

If the work was written in this conversation and is hard to undo, also start one new subagent. Skip this for a brief review. Give it the work, the requirements and any evidence against it. Leave out your reasoning, your findings and your opinion. Ask:

> Find what is wrong with this. Assume the author is overconfident. Check claims against the code and quote your evidence. Don't summarize or praise. If you find nothing, say what you checked. Don't edit anything. Run things only on a disposable copy with outgoing calls blocked, and only look at live systems.

## 5. Doubt the findings too

Confirm each finding yourself, including the reviewer's, with a file, line or test result. When a test fails, vary it to learn exactly when it fails, and make sure the fault isn't in your test. Drop what you can't support, or list it as unproven. Don't invent findings to look thorough: "I found nothing serious" is a good result when the checks were real.

## 6. Report

Start with the verdict in one sentence: go, go after fixes, or stop. Then list, worst first:

1. **Blockers:** it fails or does harm as written
2. **Worth fixing**
3. **Worth cutting**
4. **Checked and fine:** briefly, with how you checked
5. **Not proven:** what you couldn't check, and what would settle it

Each finding gives the evidence, what would go wrong, and the fix. Leave out empty groups. End by recommending which to fix now.

After fixes, recheck only what they touched. If a third round still finds blockers, the work needs rethinking, not another round. Say so.
