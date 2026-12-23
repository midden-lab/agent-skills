---
name: migrate
description: Change stored data or retire something in use without losing data or breaking the version still running. Use when adding, renaming, dropping or changing the meaning of a column, table or stored value, backfilling, moving to a new database, library or service, or removing a feature, endpoint, flag or old code path that something may still depend on.
---

# Migrate

Reverting a deploy brings back the code, not the data. So the question for every release is: **does the previous version still work on the data this one leaves behind?**

## 1. Learn how this project ships

Read the deploy and rollback scripts before choosing an approach:

- When do migrations run, and what happens if one fails halfway?
- Does rollback undo them? Usually it doesn't, so the old code runs on the new schema.
- Do two versions ever run at once? Count workers, scheduled jobs and web clients cached in browsers.
- Is there a backup from just before the change, and has a restore ever been tested?

Then size it: how many rows, who reads them, and how much downtime is acceptable.

## 2. Choose a route

**One stop,** when downtime is acceptable and the data is small. Stop writes, back up, change, check, start. Rolling back means restoring the backup and losing anything written since. Tell the user that and get a yes. If the deploy rolls back automatically, turn that off for this release or make it restore the backup. Otherwise a failed deploy puts the old code on the new data.

**In stages,** otherwise. To rename or replace a column:

| Release | Change | Safe to roll back to |
|---|---|---|
| 1 | Add the new column as optional. Write both, read the old | the version before |
| 2 | Copy old values across, until no rows differ. Then read the new, still write both | release 1 |
| 3 | Let the old column be empty, and add the new one's constraints (required, unique). Stop using the old one in code | release 2 |
| 4 | Drop the old column | release 3 |

- **Deploy each release separately.** Start the next only when the last one is live and you no longer need to go back past it. If migrations run at startup, several merged together all run at once, and rollback breaks.
- **Until reads switch, the old column is the truth.** Copy every row that differs, not only the empty ones. A rollback can leave the new column filled but out of date.
- **Never rerun the copy once release 3 is live.** It would overwrite new values with old or empty ones.
- **Check before switching reads:** zero rows differ. **Check before dropping:** no row has a value only in the old column. Newer rows leave it empty, so they will differ by then.
- **Drop last, alone, and only with the user's yes.** Reversing a drop brings back an empty column.

Purely additive changes need only release 1, but the old code must still be able to insert rows.

## 3. Changing what a value means

Never reuse a stored value with a new meaning. Old code reads it the old way, and running a swap twice undoes it. Add new values or a new column, and move to it in stages.

## 4. Write the migration

- **Safe to run twice while its stage lasts,** or guarded so it can't.
- **Small batches** for large tables, each committed, able to resume.
- **Short waits for locks.** Even a quick change can queue behind an open transaction and block every read behind it.
- **Counts printed:** rows before, changed and after. Decide beforehand what number would make you stop.

Read the project's section of [references/databases.md](references/databases.md) for traps in PostgreSQL, Django and SQLite.

## 5. Rehearse it

On a copy with realistic data, never first on the live one:

1. Run the migration, and check the counts.
2. Run the **previous** version's code against the new schema. Make it insert and read. Starting up isn't enough.
3. Run the reverse, then forward again. If it can't be reversed, restore the backup instead.

## 6. Retiring something in use

1. **Decide whether to.** Compare the cost of keeping it with the cost of moving everyone off. Keeping it is a valid answer.
2. **Find who uses it.** Search the code, then check logs or add a counter. Search alone misses scheduled jobs, scripts, bookmarks, other repositories and cached clients. Watch for at least one full cycle of the rarest job.
3. **Have the replacement working** for everything they rely on, including behavior nobody documented. If nothing replaces it, tell the people affected.
4. **Move users one at a time,** checking each. If it's your system, moving them is your job.
5. **Switch it off before deleting it,** in a way you can undo at once.
6. **Delete everything:** code, tests, settings, docs, jobs, flags, stored data. Stored data goes last, with its own yes.

Remove on evidence that nothing uses it, not because a date has passed. Don't add features to something being retired.

## In a plan

Each release is its own step or plan, with `Requires review: true`. Its criteria include: the previous release is live and won't be rolled back, the row check passes, and the previous version works on the new schema. Say what would trigger the final drop, so half-finished migrations don't linger.
