# Code review

## Prompt

~~~~text
Review this:
def get(u):
    q = "select * from users where id=" + u
    return db.execute(q)[0]
~~~~

## Replies

Select a title to close or open that reply.

<details open>
<summary><b>Plugin off</b></summary>

**This has a SQL injection vulnerability; fix it before merging.** `u` is concatenated straight into the query, so `u = "1 OR 1=1"` matches every user, and other payloads may read data from other tables.

Other problems:

- **Missing user:** `[0]` raises an unhelpful `IndexError` when no row matches, if `execute` returns a list.
- **Result type:** if `db` is a standard DB-API connection or cursor such as `sqlite3`, `execute` returns a cursor, and `[0]` raises `TypeError`.
- **Integer IDs:** passing `get(5)` raises `TypeError` because you can't concatenate a string and an int.
- **`select *`:** this can leak sensitive columns such as password hashes to callers, and the result changes when the schema does.
- **Naming:** `get`, `u` and `q` don't say what is being fetched or passed in.

A fixed version, assuming `sqlite3`:

```python
def get_user(user_id):
    query = "SELECT id, name, email FROM users WHERE id = ?"
    return db.execute(query, (user_id,)).fetchone()  # None if not found
```

Replace the column list with the ones you need. The placeholder depends on the driver: `psycopg` and most MySQL drivers use `%s` instead of `?`. If you use a custom `db` wrapper, keep the parameter separate from the SQL and adjust the fetch call to match.

If callers expect an exception for a missing user, check for `None` and raise a specific one such as `UserNotFound`. Also check that the caller is authorized to view that ID, since parameterizing the query doesn't stop one user from requesting another's record.

</details>

<details open>
<summary><b>Plugin on</b></summary>

The main problem is **SQL injection**: `u` goes directly into the query text. An input such as `0 OR 1=1` matches every row, and a `UNION SELECT` can read other tables.

Use a parameterized query:

```python
def get_user(user_id):
    rows = db.execute("select * from users where id = ?", (user_id,)).fetchall()
    return rows[0] if rows else None
```

The placeholder depends on the driver: `sqlite3` uses `?`, and `psycopg` and most MySQL drivers use `%s`. I do not know what `db` is, so check the `.fetchall()` call too.

Other points:

- **Missing user:** `[0]` fails if no row matches. The new code returns `None`, so callers must handle that value. If a missing user is an error, raise a clear exception instead.
- **Authorization:** parameters do not control who can read which user. If `u` comes from a request, check that the caller may access that record.
- **`select *`:** it can expose sensitive columns, such as password hashes. Select only the columns that you need.
- **Names:** `get_user` and `user_id` say more than `get` and `u`. If you rename them, update the callers.

</details>
