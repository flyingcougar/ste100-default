# ste100-default

Clear technical replies from Claude Code: short sentences, plain words, and warnings before the risky step.

This Claude Code plugin tells Claude to write technical replies and documents that are easy to follow. Install it once, and it is on by default. It is for people who read a lot of agent output, and for readers whose first language is not English.

It uses ideas from [Simplified Technical English](#about-asd-ste100), a writing standard from aerospace maintenance.

## What you gain

- **Shorter sentences.** In a [small test](examples/README.md#measured-comparison), sentences over 20 words fell from 21% to 7%.
- **Usually less text.** In another small test, technical replies had about 14% fewer words. Replies about security or data loss change less, and some are longer.
- **Safer steps.** The style asks for one action in each step, and for a warning before the step.
- **The same meaning.** The style tells Claude to keep every condition, number, and "may" or "must".
- **Documents too.** The style also applies to specs, tickets, commit messages, and pull request descriptions.

For example, here is a part of each reply to "I committed a secret to git and pushed it. What do I do?":

| Plugin off | Plugin on |
|---|---|
| Once it's pushed, assume it's compromised. Removing it from history doesn't undo any copying that has already happened, and bots scan public repos within minutes. | Assume that someone has already copied it. Removing it from git does not make it safe again. |

See [7 full replies](examples/README.md) with the plugin off and on.

## Install

Run these commands in a terminal, one at a time:

```bash
claude plugin marketplace add flyingcougar/ste100-default
```

```bash
claude plugin install ste100@ste100-default
```

Then start a new Claude Code session.

**Note:** while the plugin is enabled, it overrides your `outputStyle` setting.

For Codex, Cursor, GitHub Copilot, and others, see [Other agents](#other-agents).

## Use

Ask technical questions as usual. The style applies automatically. It does not apply to casual conversation or marketing text.

To rewrite or check existing text, ask in plain words:

- "Rewrite this runbook in STE."
- "Check this spec for unclear wording."
- "Rewrite this in strict STE."

## Turn it off

Run this command in a terminal, then start a new session:

```bash
claude plugin disable ste100@ste100-default --scope user
```

To turn it off in one project only, run the command in that project with `--scope local`. To turn it on again, use `enable` in place of `disable`.

## Update

<a name="if-the-update-fails"></a>
Claude Code does not update this plugin automatically by default. See [how to update](docs/update.md), and what to do [if the update fails](docs/update.md#if-the-update-fails).

## Limits

- The style is an instruction to the model. Nothing enforces it.
- It does not apply to subagents, except forks.
- If two enabled plugins force an output style, Claude Code uses only one of them.

## Other agents

You can use the same rules in Codex, Cursor, Grok Build, GitHub Copilot, OpenCode, Antigravity, and Gemini CLI. Only Claude Code is fully tested, and the effect may be smaller in other agents. See [how to set them up](docs/other-agents.md).

## About ASD-STE100

[ASD-STE100](https://www.asd-ste100.org/) Simplified Technical English is a controlled language with writing rules and a dictionary of approved words. It started as a way to make aerospace maintenance documentation clear to readers who are not native English speakers.

This project is unofficial, and ASD does not endorse it. It does not include the dictionary, and it cannot make a text compliant with the standard. Simplified Technical English, ASD-STE100, is a copyright and a registered trademark of ASD, Brussels, Belgium.

## Acknowledgments

[danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) (MIT) is an inspiration for this project. The idea of a default mode and a strict mode, and the care to keep hedges, come from it. This project does not copy its text or code.

## License

[MIT](LICENSE)
