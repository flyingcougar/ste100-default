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

**This has a SQL injection vulnerability, so fix that before merging.** `u` is concatenated straight into the query. Passing `"1 OR 1=1"` returns an arbitrary user, and depending on the database and driver, `UNION` or stacked queries could expose or destroy other data.

```python
def get_user_by_id(user_id: int):
    rows = db.execute("select * from users where id = ?", (user_id,))
    return next(iter(rows), None)
```

The placeholder varies by driver: `?` for sqlite3, `%s` for psycopg and most MySQL drivers. With SQLAlchemy, use `text("... where id = :id")` and pass `{"id": user_id}`. I've assumed `db.execute` returns an iterable of rows. If it returns a DB-API cursor, `.fetchone()` is cleaner (and `cursor[0]` in your version would fail).

Other issues:

- **Missing user:** `[0]` raises a bare `IndexError` when nothing matches. Return `None`, as above, or raise a specific "user not found" error, and check that callers handle it.
- **Integer IDs:** `"..." + u` raises `TypeError` if `u` is an `int`. Parameterizing fixes this.
- **`select *`:** this can leak sensitive columns such as password hashes to callers, and the row shape changes with the schema. List the columns you need.
- **Naming:** `get` and `u` say nothing about what is fetched or what's expected.
- **Authorization:** if `u` comes from a request, check that the caller is allowed to read that user. Parameterizing won't stop someone from requesting another user's ID.

</details>

<details open>
<summary><b>Plugin on</b></summary>

**This code has a SQL injection vulnerability. Fix it before you use the code.**

### Problems

1. **SQL injection (critical).** The function adds `u` directly to the query text. If `u` is `"0 OR 1=1"`, the query matches every user, and the function returns one of them. An attacker may also be able to read other data with `UNION`.
2. **No handling for a missing user.** If no row matches, `[0]` raises `IndexError` (if `execute` returns a list).
3. **The return type of `execute` matters.** Many drivers return a cursor, which does not support `[0]`. With such a driver, use `.fetchone()`.
4. **`select *` returns every column.** This can include sensitive data, such as password hashes. It is safer to name the columns that you need.
5. **Unclear names.** `get` and `u` do not show that the function gets a user by ID.

### Suggested fix

```python
def get_user_by_id(user_id: int):
    query = "SELECT id, name FROM users WHERE id = ?"  # use your own column names
    return db.execute(query, (user_id,)).fetchone()  # None if no user matches
```

The `?` placeholder works with `sqlite3`. Other drivers may use a different placeholder, for example `%s` in `psycopg`. The `.fetchone()` call also depends on your `db` object.

The type hint `int` does not check the value at run time. If `user_id` comes from a request, validate it there.

Also check that the caller has permission to read this user. This function does not check permission, so the check must occur somewhere else.

</details>
