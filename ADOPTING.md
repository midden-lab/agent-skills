# Adopting outside skills

How to fold someone else's skill into this set. Improve this file each time it misses something.

1. **Read all of it,** including its references and scripts. Don't judge it from its outline or description.
2. **Look at our own work first.** Find where the topic has come up in our repositories: scripts, plans, past mistakes, rules already written down. That decides what is worth keeping.
3. **Decide where it goes.** It becomes its own skill if only some work needs it and it is useful alone. Otherwise add a line to an existing skill, or leave it out.
4. **Test the claims that matter.** Run the ones a mistake would make expensive, on something disposable. Test ours as well as theirs. Mark what was tested, with versions and date.
5. **Write it short, in our words.** Keep a rule only if it would change what Claude does. Details that few tasks need go in `references/`.
6. **Audit it** with the `skeptic` skill, including the fresh reviewer.
7. **Connect it** by name from the skills that need it. Update the README and credits, and link it.
8. **Use it on real work** soon after, and fix what goes wrong. Best of all, have a session that didn't write it follow it, without being told what you expect, and ask it to quote every line that was unclear or wrong.

## Extra questions for a skill

Run the `skeptic` skill on the draft, and also ask:

- Do any two rules contradict each other, another skill, or a repository's own rules?
- Does it fit a small project as well as a large one?
- Does our description of the source match what it says?

## Lessons so far

- `test-first`: one line looked like enough, until the whole source was read.
- `security`: trying it on real code found a gap that the source didn't cover.
- `migrate`: tests showed that even adding an optional column can block every read, and that a Django column with `default=` breaks the previous version's inserts. Our own audit found a check that could never pass. A second reviewer then found that rerunning the copy late destroys data, that merging the stages defeats them, and that we had misquoted the source.
- `skeptic`: past reviews in our own sessions were a better source than the outside skill. Trying it on a real plan step found three defects, and doubting the first result corrected one of them.
- `launch`: most of the source was checklists for large teams, so our own runbooks shaped it. Trying it on a real pull request showed that green checks can belong to a commit far behind the target branch.
- `docs`: the source calls a doc current if it was edited after its code. On a real project, a doc that passed still named the wrong Node version, so ours checks the claims and uses dates only to pick where to look.
- `observability`, `api-design`, `performance`: the sources are long and mostly suit larger systems. Ours start from who would notice, who calls it and who is waiting. A second reviewer found that our first rule for stuck repeat keys could have caused the double charge it was meant to prevent.
- All four again, followed by a session that didn't write them: `api-design` never asked where the caller gets each input, which became its top finding; `docs` checked what was written but not what was missing; and testing on a copy, as `observability` told it to, reached a real website.
- The whole set, by a reviewer looking only for contradictions: rules that were fine in one skill clashed with another. `plan-executor` counted a skipped step as done, and the prompt `skeptic` gives its reviewer left out its own safety rules. After adding a skill, read it beside the ones that call it.
- `plan-review`: ours, built from corrections recorded in our own past plans. We listed the known gaps first, then had fresh reviewers check the original plans (2026-12-23). The first draft found 7 of 12 on one plan and 2 of 2 on another. It checked what the plan said better than the code around it. After fixing that, a new reviewer found 9 of 12, but the draft had been changed to suit that plan, so only a new plan is a fair test. Neither run found that two database changes fail in one transaction: that takes running it, not reading it.
- `change-review`: we first skipped Addy's code review skill because Claude Code has its own. Then a step that wasn't marked for review was committed with real problems, so we went back to it. One fresh reviewer checked that commit (2026-12-23) against eight known problems. It found four, including all three test gaps by breaking the code on purpose. It noticed two more but judged them harmless, and missed two. We changed the wording for those four and haven't rerun it. The first draft named two of the answers, so read a draft for hints before testing it.
- `plan-review` and `change-review` on real work the same day: on a new plan, `plan-review` found tests that would have passed on broken code. On another, it found a test setup that could have opened a live database. The session skipped a second review it should have run, because "changes the approach" was too vague, so the rule now names what counts. `/code-review` ran beside `change-review` and mostly repeated it, so it's now optional.
