# Other agents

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

## Rules (always on)

Add the text of [snippets/AGENTS.md](../snippets/AGENTS.md) to 1 of these files:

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

## Skill (optional)

The [`skills` CLI](https://github.com/vercel-labs/skills) installs the skill for many agents. Run this command, then select your agents:

```bash
npx skills add flyingcougar/ste100-default -g
```

The skill alone does **not** make the style always on.
