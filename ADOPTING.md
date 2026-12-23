# Adopting outside skills

How to fold someone else's skill into this set. Improve this file each time it misses something.

1. **Read all of it,** including its references and scripts. Don't judge it from its outline or description.
2. **Look at our own work first.** Find where the topic has come up in our repositories: scripts, plans, past mistakes, rules already written down. That decides what is worth keeping.
3. **Decide where it goes.** It becomes its own skill if only some work needs it and it is useful alone. Otherwise add a line to an existing skill, or leave it out.
4. **Test the claims that matter.** Run the ones a mistake would make expensive, on something disposable. Test ours as well as theirs. Mark what was tested, with versions and date.
5. **Write it short, in our words.** Keep a rule only if it would change what Claude does. Details that few tasks need go in `references/`.
6. **Audit it as a skeptic** before committing (below).
7. **Connect it** by name from the skills that need it. Update the README and credits, and link it.
8. **Use it on real work** soon after, and fix what goes wrong.

## Skeptic audit

Assume the draft is wrong and look for where.

- Follow its steps literally on a real or disposable case. Does each one work, in that order?
- What does it promise that nothing checks? What happens when the safety net itself fails?
- Do any two rules contradict each other, or another skill, or a repository's own rules?
- Does it fit a small project as well as a large one?
- Which statements came from memory or from the source, and were never tested?
- Does our description of the source match what it says? Check the quote.

Then get a second reviewer who didn't write it, and check each of their findings against the code or a test. Reviewers are sometimes wrong too.

Report the findings worst first, then what held up, then what is still unproven. Fix the real ones, and rerun whatever they touched.

## Lessons so far

- `test-first`: one line looked like enough, until the whole source was read.
- `security`: trying it on real code found a gap that the source didn't cover.
- `migrate`: tests showed that even adding an optional column can block every read, and that a Django column with `default=` breaks the previous version's inserts. Our own audit found a check that could never pass. A second reviewer then found that rerunning the copy late destroys data, that merging the stages defeats them, and that we had misquoted the source.
