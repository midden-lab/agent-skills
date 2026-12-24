---
name: change-review
description: Review a finished code change against what it was meant to do, by trying to break the code and its tests. Use after building a plan step or any other code change, before committing it or showing the diff, or when asked whether a change is ready to merge. Also use for dependency updates. For bugs alone, use code-review; for a plan, use plan-review.
---

# Change Review

Passing tests show that the author's own checks pass. This review asks what those checks miss. A change is good enough when it does what was asked and leaves the code healthier. It needn't be perfect, or be how you would have written it.

## 1. Choose the depth

- **Skip it** if no code, tests, configuration or dependencies changed.
- **Short:** a small change that is easy to undo and doesn't touch security, permissions, stored data, a public interface, deletion, deployment, or how failures are noticed. Do part 2 yourself.
- **Full:** everything else, or whenever you're unsure. Start one new subagent. Run Claude Code's `/code-review` as well only if the user asks: in our trial it nearly doubled the cost and mostly found the same things.

**Prepare a disposable copy first,** so that breaking code on purpose can't touch the user's files. Put the exact change in it, and include new files. Take out anything that records what earlier reviews found, such as outcome notes, so the reviewer looks for itself. Work out how to run its tests safely: starting a project's own database or services can wake a worker that contacts real sites, so use a throwaway database with outgoing calls blocked or faked. Remove both afterwards.

Give the subagent the copy's path, how to see the change, how to run the tests, and the requirements: the plan step and its criteria, or what the user asked for. Leave out your reasoning and your doubts. Ask:

> Review this change before a person sees it. Assume the author is overconfident. Read part 2 of `~/.claude/skills/change-review/SKILL.md` and make every check in it, by running things where you can. Work only in this copy, put back whatever you break, and never contact a live system. Report only what would matter to the user. Before you report a finding, check it against the callers, guards and tests around it, and drop it if they rule it out. For each one give the file and line, the input or state that triggers it, what goes wrong, and the smallest fix. Mark it REQUIRED, OPTIONAL, or EXISTING if the fault was there before this change. Merge findings that share a cause, worst first. Then list what you checked and found sound, with how you checked, and what you couldn't check. Finding nothing is a good result.

## 2. Make the checks

1. **Does it do what was asked?** Compare it with the requirements, not with the author's summary. List what is missing, what was added, and where a requirement itself gives a wrong result.
2. **Can it mislead?** For each result the code reports, look for a real situation where the result is wrong: it says fine when it's broken, or gives a reason that doesn't fit. List everything that writes the data it reads, including commands run by hand, dry runs, missing rows and old versions, then try the likely cases. If you think something else would put a wrong result right, prove that by running it, or report the case.
3. **Would the tests notice?** For each rule the change adds, break it in the code: reverse a condition, drop a case, return early. Run the tests, then restore the file. If they still pass, name the missing test. Start with the rules that would hurt most if wrong.
4. **What does it affect?** Check callers, shared data, docs and later plan steps. Does the plan's own text still match what was built? Who receives each new output, do they need every part of it, and could it carry secrets or text from outside?
5. **Is there a simpler shape?** Look for a helper that already exists, a special case added to unrelated code, a wrapper that adds nothing, or code this change left unused. Name the simpler version, not just the problem. Moving complexity elsewhere isn't removing it.
6. **Security and speed, where they apply.** For permissions, untrusted input or secrets, follow the Review part of `~/.claude/skills/security/SKILL.md`. Look for a query inside a loop, and for loading without a limit.

**For a dependency update:** read the changelog, not only the version number. Update one package or a small related group at a time, so a failure has one cause. Read the lockfile changes. Run the tests before and after. If the tests barely use the package, that gap is the finding.

## 3. Settle the findings

Confirm each finding yourself. Drop what you can't reproduce or trace in the code.

- **REQUIRED:** fix it, with a test that fails first. If the fix changes what the plan or the user asked for, ask instead.
- **OPTIONAL:** fix it only if it's small and inside this change. Otherwise list it.
- **EXISTING:** don't fix it here. Tell the user, and say if this change makes it matter more.

Ask before deleting code that the change left unused. After fixes, run the tests again and recheck only what you changed. If a second round still finds REQUIRED problems, tell the user the approach needs rethinking.

## 4. Tell the user

Say who reviewed it, what was fixed, what they need to decide, what already existed, and what couldn't be checked. This review doesn't approve the change. The user does.
