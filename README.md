# ste100-default

Claude Code replies that are written to be understood on the first read: short sentences, plain words, and one name for each thing. Warnings and conditions stay in.

This plugin applies ideas from Simplified Technical English to technical replies and documents, and it is on by default. It is for people who read a lot of agent output, and for readers whose first language is not English. In a [small test](examples/README.md#measured-comparison), sentences over 20 words fell from 21% to 7%.

[Other agents](#other-agents) use a rule file and a skill.

This project is unofficial. It is inspired by [ASD-STE100](#about-asd-ste100). ASD does not endorse it. It does not include the ASD-STE100 dictionary, and it cannot make a text compliant with the standard.

## Example

Prompt: "I committed a secret to git and pushed it. What do I do?"

These are the parts of the 2 replies about the git history:

<table>
<tr>
<th width="50%">Plugin off</th>
<th width="50%">Plugin on</th>
</tr>
<tr>
<td valign="top">

4. **Optionally, scrub the history.** This matters less once the secret is dead. Use [git-filter-repo](https://github.com/newren/git-filter-repo) on a fresh clone:

   ```sh
   # replacements.txt contains the old secret, one per line
   git filter-repo --sensitive-data-removal --replace-text ../replacements.txt
   git push --force --mirror origin
   ```

   `--sensitive-data-removal` needs a recent version (2.47+). A force push rewrites shared history, so tell collaborators first. They should re-clone, because merging from an old clone can bring the secret back. Delete `replacements.txt` afterwards.

</td>
<td valign="top">

**Warning:** This rewrites history and needs a force push. It can destroy other people's work, so tell your team first and ask them to push their work and stop pushing.

1. Install [`git-filter-repo`](https://github.com/newren/git-filter-repo).
2. Make a fresh clone, and `cd` into it.
3. Create a file `../replacements.txt`, outside the repository, that contains the secret on one line.
4. Run `git filter-repo --replace-text ../replacements.txt`. To remove a whole file instead, run `git filter-repo --invert-paths --path path/to/file`.
5. Add the remote again with `git remote add origin <url>`, because `git filter-repo` removes it.
6. Run `git push --force --all origin`.
7. Run `git push --force --tags origin`.
8. Delete `../replacements.txt`.
9. Tell your team to clone again. A push from an old clone can bring the secret back.

</td>
</tr>
</table>

With the plugin on, the warning comes before the force push, and most steps have 1 action. With the plugin off, the warning comes after the command.

See [examples](examples/README.md) for 7 full replies with the plugin off and on.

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
- Replies are usually shorter. In a separate test of version 0.2.2 with 7 technical prompts and 3 runs each, replies had about 14% fewer words. The difference was about 22% for the 4 ordinary prompts, and about 5% for the 3 prompts about security, data loss, or production risk. For those topics, the style asks for complete replies. Some of them are longer with the plugin on, such as the reply about a leaked secret in the [examples](examples/04-procedure.md). If you want more detail, ask for it.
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

## About ASD-STE100

ASD-STE100 Simplified Technical English is a controlled language. It has writing rules and a dictionary of approved words. It started as a way to make aerospace maintenance documentation clear to readers who are not native English speakers. ASD, the Aerospace, Security and Defence Industries Association of Europe, maintains it.

- [Official site](https://www.asd-ste100.org/): you can request the standard there.

This project applies a small part of those ideas to the replies and documents of coding agents.

## Acknowledgments

- [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) (MIT) is an inspiration for this project. The idea of a default mode and a strict mode, and the care to keep hedges, come from it. This project does not copy its text or code.
- ASD-STE100 is the work of ASD and its STE Maintenance Group. Simplified Technical English, ASD-STE100, is a copyright and a registered trademark of ASD, Brussels, Belgium.

## License

[MIT](LICENSE)
