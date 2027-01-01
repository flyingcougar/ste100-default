# Debugging

## Prompt

~~~~text
why is this slow? SELECT * FROM orders WHERE DATE(created_at) = '2026-01-01';
~~~~

## Replies

Select a title to close or open that reply.

<details open>
<summary><b>Plugin off</b></summary>

Wrapping the column in `DATE()` usually stops the database from using an index on `created_at`, so it computes `DATE(created_at)` for every row and scans the whole table. Compare the raw column against a range instead:

```sql
SELECT * FROM orders
WHERE created_at >= '2026-01-01'
  AND created_at <  '2026-01-02';
```

If there's no index on `created_at` yet, add one, or the rewrite won't help much:

```sql
CREATE INDEX idx_orders_created_at ON orders (created_at);
```

- **Time zones:** if `created_at` is timezone-aware (e.g. Postgres `timestamptz`), "January 1" depends on the session time zone. Put explicit offsets in the bounds if you mean a particular zone, such as `'2026-01-01 00:00:00+00'`.
- **Checking it:** run `EXPLAIN` on both versions. You should see a full or sequential scan change to an index range scan, though on a small table the planner may reasonably still scan.
- **`SELECT *`:** this is a smaller cost, but listing only the columns you need reduces I/O and can allow an index-only scan.

If it's still slow after this, send me the `EXPLAIN` output and which database you're using.

</details>

<details open>
<summary><b>Plugin on</b></summary>

`DATE(created_at)` applies a function to the column in every row. The database usually cannot use a normal index on `created_at` for this condition, so it scans the full table.

Compare the column to a range instead:

```sql
SELECT * FROM orders
WHERE created_at >= '2026-01-01'
  AND created_at <  '2026-01-02';
```

If `created_at` has no index, add one. Without it, the new query still scans the full table:

```sql
CREATE INDEX idx_orders_created_at ON orders (created_at);
```

On a large production table, a plain `CREATE INDEX` can block writes. Use the online option of your database, for example `CREATE INDEX CONCURRENTLY` in PostgreSQL.

If `created_at` is a `timestamptz` or stores UTC, make sure that the range limits match the time zone that you mean by "2026-01-01".

If the query is still slow, send me the `EXPLAIN` output and the name of your database.

</details>
