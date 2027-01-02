# Update

Claude Code does not update this plugin automatically by default. To get a new version, run these commands in a terminal:

```bash
claude plugin marketplace update ste100-default
```

```bash
claude plugin update ste100@ste100-default
```

Then start a new session.

To get new versions automatically, run `/plugin` in a Claude Code session, open **Marketplaces**, select `ste100-default`, and enable auto-update.

## If the update fails

The first command can fail with this message:

```
Not updated: GitHub didn't say whether this is still the same repository. Try again later.
```

This is a [known problem in Claude Code](https://github.com/anthropics/claude-code/issues/117873) with repositories that use SHA-256 commit IDs, such as this one. A later try does not help. Auto-update can fail for the same reason.

To get the new version, remove the marketplace and install the plugin again. The first command also uninstalls the plugin. Run these commands one at a time:

```bash
claude plugin marketplace remove ste100-default
```

```bash
claude plugin marketplace add flyingcougar/ste100-default
```

```bash
claude plugin install ste100@ste100-default
```

Then start a new session.
