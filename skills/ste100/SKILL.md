---
name: ste100
description: Rewrite or check text against Simplified Technical English (inspired by ASD-STE100). Use when the user asks to rewrite text in STE, to make technical text simpler or less ambiguous, to check a document, spec or ticket for unclear wording, or to apply strict STE.
---

# STE rewrite and check

Use this skill to change or check text that already exists.

## Modes

- **Default mode:** follow the spirit of STE. Sentence length is a guide, not a limit.
- **Strict mode:** use only when the user asks for strict STE. A procedural sentence has 20 words at most. A descriptive sentence has 25 words at most. A paragraph has 6 sentences at most. Do not claim that the result complies with ASD-STE100. This skill does not include the approved dictionary.

## Rules

- Use one idea in each sentence.
- Use the active voice and simple tenses.
- Put one action in each step. Start each step with a command verb.
- Put a warning before the step that it applies to.
- Use one term for one thing.
- Use plain words. Remove idioms and filler.
- Keep articles. Do not stack more than 3 nouns.

## Rewrite

1. Read the full text for meaning. Do not rewrite before you know what it must say.
2. Find each place that breaks a rule.
3. Rewrite each place. Keep every fact, condition, number, hedge, and scope qualifier. Keep the strength of each obligation: "escalation should take place" becomes "ops should escalate", not "ops must escalate".
4. Show the result. For a short text, show only the new text. For many changes, add a table with 3 columns: rule, original, rewrite.
5. If the text already follows the rules, say so. Do not change it.
6. List each place that you did not simplify, with the reason.

## Check

When the user asks for a check only, do not rewrite the file. List each problem with its location, the rule, and a proposed fix. Put the problems that can change the meaning first.

## Keep these unchanged

- Code, identifiers, commands, config, log lines, and quoted error messages.
- Required templates, field names, headings, heading levels, and spec formats (OpenSpec: `## ADDED Requirements` in a change, then `### Requirement:` and `#### Scenario:`, with `WHEN` / `THEN`).
- The obligation words `must`, `shall`, `should`, and `may`, in any letter case.

## Examples

**Explanation**

Before: "Basically, what's happening under the hood is that when your request hits the load balancer, it gets forwarded to whichever backend is deemed healthy, and if none are available the client ends up with a 503."

After: "The load balancer receives the request. It sends the request to a backend server that is healthy. If no backend server is healthy, the client receives a 503 error."

**Procedure**

Before: "Just SSH in, pull the latest image and bounce the service, then check that it came up fine."

After:

1. Connect to the server with SSH.
2. Pull the latest image: `docker pull myapp:latest`
3. Restart the service: `systemctl restart myapp`
4. Check the service status: `systemctl status myapp`
   The status must show `active (running)`.

Step 3 assumes that the service uses the new image after a restart. Some container setups must create the container again. Tell the user when a rewrite depends on such an assumption.

**Consistent terms**

Before: "Create a new token. After the key is generated, copy the credential and store the secret safely."

After: "Create a new token. Copy the token. Store the token in a safe place."

## Final check

1. Does the new text keep the full meaning of the original?
2. Does each step have one action?
3. Does each thing have only one name?
4. Is any idiom or filler left?
