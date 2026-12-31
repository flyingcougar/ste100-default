# Debugging

## Prompt

~~~~text
why is this slow? SELECT * FROM orders WHERE DATE(created_at) = '2026-01-01';
~~~~

## Replies

Select a title to close or open that reply.

<details open>
<summary><b>Plugin off</b></summary>

Wrapping the column in `DATE()` usually stops the database from using an index on `created_at`, so it computes `DATE(created_at)` for every row and scans the whole table.

Filter on a range over the raw column instead:

```sql
SELECT * FROM orders
WHERE created_at >= '2026-01-01'
  AND created_at <  '2026-01-02';
```

If there's no index on `created_at` yet, add one, since the rewrite won't help much without it:

```sql
CREATE INDEX idx_orders_created_at ON orders (created_at);
```

- **Time zones:** if `created_at` is timezone-aware (e.g. `timestamptz` in Postgres), "January 1" depends on the session time zone. Put explicit offsets in the bounds if you mean a specific zone.
- **`SELECT *`:** this is a smaller cost, but list only the columns you need if the rows are wide.

To confirm the fix, run `EXPLAIN` on both versions. You should see a full or sequential scan change to an index or range scan. If it's still slow, send me the plan, your database and the table definition.

</details>

<details open>
<summary><b>Plugin on</b></summary>

`DATE(created_at)` applies a function to the column, so the database usually cannot use a normal index on `created_at`. It must then compute the date for each row in `orders`.

Compare the column to a range instead:

```sql
SELECT * FROM orders
WHERE created_at >= '2026-01-01'
  AND created_at <  '2026-01-02';
```

If `created_at` has no index, add one. The new query alone does not prevent a full table scan.

```sql
CREATE INDEX idx_orders_created_at ON orders (created_at);
```

- **Time zones:** If `created_at` is time zone aware (for example, `timestamptz` in PostgreSQL), the session time zone sets where the day starts and ends.
- **Large results:** If many rows match, the query can stay slow, and the database may choose a full scan. `SELECT *` adds cost, so select only the columns that you need.

To confirm the cause, run `EXPLAIN` on both queries (`EXPLAIN QUERY PLAN` in SQLite). If the new query is still slow, send me the plan and the name of your database.

</details>
