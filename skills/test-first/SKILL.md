---
name: test-first
description: Change behavior by writing a failing test before the code. Use when adding logic, changing behavior or fixing a bug in code that a repository can test, even when the change looks small or obvious. Not for documentation, configuration, infrastructure or pure styling.
---

# Test First

1. **Find how this repository tests:** the command for one test, the command for all, and where neighboring tests live. Don't assume a default. If they need a database or service, check what else starting it would wake up, such as a worker that contacts real sites.
2. **Write the test and run it.** It must fail, and for the reason you expect. A test that passes straight away proves nothing, and neither does one that fails on a missing file or a crash in its own setup. If the code doesn't exist yet, add an empty version first, so that each test fails on the result it checks. For a bug, the test reproduces the bug.
3. **Write the least code that makes it pass.**
4. **Tidy up,** then run the related tests again. Run the full suite before calling the work finished, or say why you didn't.

## A good test

- Checks the result, not which internal functions were called
- Covers one behavior, and its name says which
- Uses real code where it can. Mock only what is slow, unpredictable or outside your control.
- Stands alone, so it passes in any order
- Runs at the lowest level that can catch the problem. Keep end-to-end tests for the journeys that matter most.

## Rules

- Never skip, delete or weaken a test to get past a failure. If the test is wrong, say why before changing it.
- If the code can't reasonably be tested, say so and show the evidence you used instead.
- For anything a person sees, also look at the running result. Passing tests don't show that it looks right.
- Don't rerun a passing check unless something has changed.
