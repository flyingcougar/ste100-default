# ste100-default

Simplified Technical English for Claude Code, on by default for technical work.

This project is unofficial. It is inspired by [ASD-STE100](https://www.asd-ste100.org/). ASD does not endorse it. It does not include the ASD-STE100 dictionary, and it cannot make a text compliant with the standard.

## What you get

- **Output style `STE100`:** applies to technical replies and to technical text that Claude writes. It does not apply to casual conversation or marketing text.
- **Skill `ste100:ste100`:** rewrites or checks existing text. It has a strict mode.

## Install

In Claude Code, run these commands one at a time:

```
/plugin marketplace add flyingcougar/ste100-default
/plugin install ste100@ste100-default
```

Then start a new session.

## Before you install

- The plugin forces its output style while it is enabled. It **overrides your `outputStyle` setting**. To go back, disable the plugin.
- If two enabled plugins force an output style, Claude Code uses only one of them.
- The style is an instruction to the model. Nothing enforces it.
- The style does not apply to subagents, except forks. A document that a subagent writes may not follow it.

## Use the rewrite skill

Ask in plain words, for example:

- "Rewrite this runbook in STE."
- "Check this spec for unclear wording."
- "Rewrite this in strict STE."

## Other tools

For tools that read `AGENTS.md`, copy the text in [snippets/AGENTS.md](snippets/AGENTS.md) into your own `AGENTS.md`. For claude.ai, paste the same text into your personal preferences.

## License

[MIT](LICENSE)
