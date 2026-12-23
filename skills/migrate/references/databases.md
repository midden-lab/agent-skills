# Database traps

Those marked **tested** were reproduced on PostgreSQL 16 and 18, Django 6.1 and SQLite 3.55 in December 2026. Check the others against the documentation for your version.

## PostgreSQL

- **A quick change can still stop the site.** `ALTER TABLE` waits for open transactions, and every later query waits behind it. A plain `SELECT` was blocked until an idle reader finished. Set `lock_timeout` (such as `2s`) and retry. **Tested.**
- Creating an index blocks writes. On a table that matters, use `CREATE INDEX CONCURRENTLY`. It can't run inside a transaction, and a failed run leaves an invalid index to drop.
- Add a constraint as `NOT VALID`, clean up the rows, then `VALIDATE CONSTRAINT` in a later migration.
- Changing rows and then altering the same table in one transaction can fail with "pending trigger events". It depends on the data: it failed on a table with a foreign key when one row was updated twice, and passed when each row was updated once. Put cleanup and constraints in separate migrations. **Tested** (16 only).
- Changing a column's type may rewrite the whole table under a lock. Use a new column and stages.

## Django

- **`default=` doesn't protect the old code.** Django applies it to existing rows, then removes it from the database. The previous version's inserts then fail with a not-null error. For a new required column use `db_default=` (Django 5.0 and later), or make it nullable. **Tested.**
- Django names every model field in its queries, so dropping a column breaks any version whose model still has it, even if nothing uses the field.
- To remove a field in stages, take it out of the model with `SeparateDatabaseAndState` (state only) in one release, and drop the column in a later one. Make it nullable or give it a `db_default` first, or inserts fail in between.
- `RenameField` and `RenameModel` change the database in place. They need the one-stop route. To rename only in Python, keep the name with `db_column` or `db_table`.
- `RunPython` needs a reverse. Get models through `apps.get_model`, not imports.
- On PostgreSQL each migration is one transaction, so batches inside it hold their locks to the end. Set `atomic = False` for a batched backfill, and for `AddIndexConcurrently`.

## SQLite

- `ADD COLUMN ... NOT NULL DEFAULT x` keeps its default, so old inserts still work. **Tested.**
- **Copying only the main file can lose recent writes.** In WAL mode they may still be in the `-wal` file. Use `.backup` or `VACUUM INTO`, or stop the app and copy all the files together. **Tested.**
- Most other changes mean building a new table, copying, and swapping names in one transaction. Follow the documented order, and run `PRAGMA foreign_key_check` afterwards.
- There is one writer at a time, so a long backfill blocks the app's writes.
