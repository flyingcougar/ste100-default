# ste100-default

Simplified Technical English for coding agents, on by default for technical work. It installs as a Claude Code plugin. [Other agents](#other-agents) use a rule file and a skill.

This project is unofficial. It is inspired by [ASD-STE100](https://www.asd-ste100.org/). ASD does not endorse it. It does not include the ASD-STE100 dictionary, and it cannot make a text compliant with the standard.

## Example

Prompt: "Make this clearer: 'In the event that the job has not been able to be completed, it may potentially be re-run by ops, provided the lock was released, otherwise escalation should take place.'"

| Plugin off | Plugin on |
|---|---|
| "If the job didn't complete, ops can re-run it as long as the lock was released. If it wasn't, escalate." | "If the job could not be completed and the lock was released, ops may re-run it. If the lock was not released, ops should escalate." |

The reply with the plugin keeps the strength of "may" and "should". The original does not say who should escalate. The reply assumes that it is ops, and a note after it (not shown here) tells the user to check this.

See [examples](examples/README.md) for 7 full replies with the plugin off and on.

## About ASD-STE100

ASD-STE100 Simplified Technical English is a controlled language. It has writing rules and a dictionary of approved words. It started as a way to make aerospace maintenance documentation clear to readers who are not native English speakers. ASD, the Aerospace, Security and Defence Industries Association of Europe, maintains it.

- [Official site](https://www.asd-ste100.org/): you can request the standard there.

This project applies a small part of those ideas to the replies and documents of coding agents.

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

## Update

Claude Code does not update this plugin automatically by default. To get a new version, run these commands in a terminal:

```bash
claude plugin marketplace update ste100-default
```

```bash
claude plugin update ste100@ste100-default
```

Then start a new session.

To get new versions automatically, run `/plugin`, open **Marketplaces**, select `ste100-default`, and enable auto-update.

### If the update fails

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

## Turn it off

To turn off the plugin in one project, run this command in that project:

```bash
claude plugin disable ste100@ste100-default --scope local
```

To turn off the plugin everywhere, run this command:

```bash
claude plugin disable ste100@ste100-default --scope user
```

Then start a new session. To turn it on again, use `enable` in place of `disable` in the same command.

## Before you install

- The plugin forces its output style while it is enabled. It **overrides your `outputStyle` setting**. To go back, [turn it off](#turn-it-off).
- If two enabled plugins force an output style, Claude Code uses only one of them.
- The style is an instruction to the model. Nothing enforces it.
- Replies are usually shorter. In a test of version 0.2.2 with 7 prompts and 3 runs each, replies had about 14% fewer words. The difference was about 22% for the 4 ordinary prompts, and about 5% for the 3 prompts about security, data loss, or production risk. For those topics, the style asks for complete replies. If you want more detail, ask for it.
- The style does not apply to subagents, except forks. A document that a subagent writes may not follow it.

## Use the rewrite skill

Ask in plain words, for example:

- "Rewrite this runbook in STE."
- "Check this spec for unclear wording."
- "Rewrite this in strict STE."

## Other agents

Other agents need 2 things. The **rules** make the style always on. The **skill** is optional and rewrites or checks text.

The paths below come from each tool's documentation, and the tools may change them.

| Agent | Tested |
|---|---|
| Claude Code | Yes |
| GitHub Copilot CLI 1.0.129 | Partly. It loads `AGENTS.md`, `.github/copilot-instructions.md` and the skill from `.agents/skills/`. The global file is not tested. |
| Grok Build CLI 2.0.31 (the `cursor-agent` command) | Partly. It loads `.cursor/rules/ste100.mdc`, `AGENTS.md` and the skill from `.agents/skills/`. Global files are not tested. |
| Cursor editor, claude.ai, and all other agents | No |

The rules may change replies less in other agents and with other models. These were short tests, with 3 prompts and 1 run each:

- With the default model in Copilot CLI, the rules made a small difference. In 1 rewrite, the reply with the rules changed the meaning of a condition. Check rewrites before you use them.
- With Grok 4.7 in Grok Build, the rules made a small difference.

### Rules (always on)

Add the text of [snippets/AGENTS.md](snippets/AGENTS.md) to 1 of these files:

| Agent | All your projects | One project |
|---|---|---|
| OpenAI Codex | `~/.codex/AGENTS.md` | `AGENTS.md` |
| Cursor and Grok Build | Customize → Rules (paste the text) | `.cursor/rules/ste100.mdc` or `AGENTS.md` |
| GitHub Copilot | `~/.copilot/copilot-instructions.md` (Copilot CLI) | `AGENTS.md` or `.github/copilot-instructions.md` |
| OpenCode | `~/.config/opencode/AGENTS.md` | `AGENTS.md` |
| Antigravity | `~/.gemini/AGENTS.md` | `AGENTS.md` |
| Gemini CLI (replaced by Antigravity CLI) | `~/.gemini/GEMINI.md` | `GEMINI.md` |

The documentation for Cursor rules is now part of the [Grok Build documentation](https://docs.grok.com/build/agents-window/rules). The file paths are the same.

**Warning for OpenCode:** OpenCode reads `~/.claude/CLAUDE.md` only if `~/.config/opencode/AGENTS.md` does not exist. If you create that `AGENTS.md` file, OpenCode stops reading your global `CLAUDE.md`. If you need those instructions in OpenCode, copy them into the new file too.

For example, this command adds the rules for all your Codex projects. Run it only once, because it appends the text each time.

```bash
mkdir -p ~/.codex && curl -fsSL https://raw.githubusercontent.com/flyingcougar/ste100-default/main/snippets/AGENTS.md >> ~/.codex/AGENTS.md
```

This command adds the rule file for Cursor and Grok Build to the current project:

```bash
mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/flyingcougar/ste100-default/main/snippets/cursor/ste100.mdc -o .cursor/rules/ste100.mdc
```

For claude.ai, paste the text of `snippets/AGENTS.md` into your personal preferences. This is not tested.

### Skill (optional)

The [`skills` CLI](https://github.com/vercel-labs/skills) installs the skill for many agents. Run this command, then select your agents:

```bash
npx skills add flyingcougar/ste100-default -g
```

The skill alone does **not** make the style always on.

## Acknowledgments

- [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) (MIT) is an inspiration for this project. The idea of a default mode and a strict mode, and the care to keep hedges, come from it. This project does not copy its text or code.
- ASD-STE100 is the work of ASD and its STE Maintenance Group. Simplified Technical English, ASD-STE100, is a copyright and a registered trademark of ASD, Brussels, Belgium.

## License

[MIT](LICENSE)
