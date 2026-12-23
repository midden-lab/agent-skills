---
name: performance
description: Make something faster or lighter by measuring first and keeping only changes that help. Use when a page, query, job, build or test run is slow, when memory or cost keeps growing, when a change may have slowed something down, or when a plan sets a speed target. Also use when the fix looks obvious.
---

# Performance

Measure, change one thing, then measure again. Most guesses about what is slow are wrong, and every speedup adds something to maintain.

## 1. Agree what "fast enough" means

Ask what feels slow, to whom, and what would be good enough. If nobody is affected and no limit is being reached, say so and stop, unless they only want a baseline.

For an API or a job, use the target the user gives, or report numbers without a verdict. For a web page with no other target, aim for these, for three visits out of four: main content within 2.5 seconds, a response to a tap within 200 ms, and layout shift under 0.1.

## 2. Measure

- Measure what the user waits for, with realistic data and a realistic device or network. A fast laptop with ten rows shows nothing. When comparing sizes, give each its own database, because other people's rows slow the small case too.
- Repeat it, and note the middle value and the spread. Record the exact command, so you can run it again the same way.
- Note what differs from the live system, such as hardware, emulation, connection reuse or compression.
- Treat the first run separately, because later ones may use a cache.
- Don't load-test a live system without asking.

## 3. Find where the time goes

Split the total into parts and follow the largest: network, server, database, browser. Profile that part. Don't start from a list of usual suspects.

- **Database:** read the real plan. In PostgreSQL that's `EXPLAIN (ANALYZE, BUFFERS)`. **It runs the statement,** so wrap a write in a transaction and roll it back, on a test copy. In SQLite, `EXPLAIN QUERY PLAN` shows the plan without running it, so time the query separately.
- **Many small queries:** count the queries for one request. If the number grows with the rows, fetch them together.
- **Everything slow at once:** look for something shared, such as connections, locks, memory or CPU.
- **Page load:** check what is downloaded, how large it is, whether it's compressed and whether it's cached.

## 4. Fix the largest part

Prefer doing less work over doing it faster: fewer rows, fewer requests, smaller files.

- **An index** must match how the query searches. One on `email` doesn't help `lower(email)`, and one on a value most rows share is ignored. Each index slows writes. If the plan doesn't change, remove it.
- **A cache** is for work that is slow and repeated. Include everything that changes the answer in its key, above all who is asking, or one user sees another's data. Decide how old an answer may be, and limit its size. Never cache permissions or balances to gain speed.
- **More connections** usually move the queue into the database. Find what is holding them first.

## 5. Keep it or undo it

Change one thing, then measure the same way.

| Result | Do |
|---|---|
| Clearly better than the spread, tests pass | keep it |
| Within the spread | undo it, even though it's written |
| Worse, or a test fails | undo it |

It doesn't count as faster if it skips a check, drops data or shows something stale that must be current.

## 6. Hold the gain

Give the before and after numbers, the spread and the command. List what you tried that didn't work, so nobody repeats it. If it matters, add the measurement to "Must not get worse" in `QUALITY.md`, with room for normal variation.
