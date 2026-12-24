---
name: plan-review
description: Find what a plan gets wrong or leaves out before a person reviews it, by checking it against the code. Use after writing or substantially changing a plan in ./plans, before showing it to the user, or when asked to review a plan, find its gaps or check that it's ready to build. For other work, such as a decision, report or change, use skeptic instead.
---

# Plan Review

A plan's author can't see their own assumptions, so someone else checks them against the code. The user should then only have to judge what needs a person: whether this is the right thing to build, and any choices left open.

## 1. Choose the depth

- **Short:** the plan has one or two steps, and none is marked `**Requires review:** true` or touches security, permissions, stored data, a public interface, deletion or deployment. Do part 2 yourself.
- **Full:** everything else, or whenever you're unsure. Start one new subagent.

Give the subagent the plan's path, the repository's path and the requirements the user agreed to. Leave out your reasoning, your doubts and anything you already suspect. To review only some steps, name them, and include the parts of the plan that apply to every step and any step they rely on. Ask:

> Review this plan before a person sees it. Assume the author is overconfident. Read part 2 of `~/.claude/skills/plan-review/SKILL.md` and make every check in it against the code. Report only what would make someone build the wrong thing, get stuck, break something or believe a false result. Skip style, and anything the builder would settle correctly alone. Merge findings that share a cause. Only read: don't edit files, contact outside services other than official documentation, or start anything. For each finding give the step, the gap, your evidence as a file and line or a link, what would go wrong, and the smallest change to the plan. Mark it FACT if the evidence settles the fix, or DECISION if it changes scope, behavior, cost or risk. Put the worst first. Then list what you checked and found sound, and what you couldn't check.

## 2. Make the checks

1. **Every value.** For each field, status or result a rule depends on, find the code that writes it and list what it can hold, including empty, several at once, and names nobody listed. Does the rule handle each one? Then look at the data already stored, including rows left by older versions. What happens to it, and to the people relying on it, on the day this ships?
2. **Every fact.** Open each file, function, flag and command the plan names. Does it exist, is it in use, and does it do what the plan says? Check claims about libraries and services in the official documentation for the installed version.
3. **The code around it.** Read the whole of each function and form the plan changes, not only the lines it mentions. Does anything else there defeat the plan's goal, such as another input of the same kind that nobody checks, or an error that shows raw text? Does the plan answer a case differently from similar code nearby?
4. **Every caller.** Walk through each new interface as the person or program using it. Where does each input come from, and can they see it? Is there another way to do what the plan forbids?
5. **Everything it touches.** Search for whatever uses the things that change: callers, existing tests, scheduled jobs, rulebooks, help pages, and later steps that rely on this one's output. Which would break or become wrong, and does the plan say so? Could building or testing it set off something live?
6. **Every choice.** Where could two careful builders do different things that a user would notice? Watch for "if needed", "if possible" and cases the plan doesn't mention.
7. **Every proof.** For each acceptance check, name a broken version that would still pass. Is every part of the goal covered by a step, and every step by a check?

If the plan changes stored data, also check it against `~/.claude/skills/migrate/SKILL.md` and the traps in its `references/databases.md`; for permissions or untrusted input, against the Design part of `~/.claude/skills/security/SKILL.md`. Check that it follows the repository's plan conventions, and that risky steps are marked for review.

## 3. Settle the findings

Confirm each one yourself at the file and line given. Drop what you can't support.

- **FACT:** correct the plan. Keep each fix as short as the text around it.
- **DECISION:** leave the plan's intent alone, and prepare a question with your recommendation. If you can't tell which it is, treat it as a decision.

**After changing a reviewed plan,** for whatever reason, recheck only what you changed. Run one more full review if the change adds a step, or a rule, status or behavior that the reviewer didn't see. The user's own answers can do that too. If the second review still finds serious gaps, don't run a third: tell the user the plan needs splitting or rethinking.

## 4. Hand it to the user

Before asking for their review, tell them:

- **Reviewed by:** a fresh reviewer, or you alone
- **Corrected:** one line each, saying what was wrong
- **For you to decide:** each choice, numbered, with your recommendation, so the user can answer them all in one message
- **Not checked:** what couldn't be confirmed, and what would settle it

A clean result is a good result, so don't pad it. This review never approves a plan or replaces the user's own.
