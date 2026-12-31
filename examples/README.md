# Examples

Each file shows 1 prompt and 2 replies, with the plugin off and on. Short replies are side by side. Long replies are one above the other, and you can close each one.

The replies are real model output. They are not edited. Each prompt ran 1 time for each case, except where the example says otherwise, so a new run gives different text. Read the replies as samples, not as proof.

Model: `claude-sonnet-5-6`. The "on" reply in the specification example is from version 0.2.0. The other "on" replies are from version 0.1.0.

| Example | Words, off | Words, on |
|---|---|---|
| [Explanation](01-explanation.md) | 306 | 354 |
| [Debugging](02-debugging.md) | 164 | 164 |
| [Code review](03-code-review.md) | 228 | 249 |
| [Procedure](04-procedure.md) | 333 | 347 |
| [Specification](05-spec.md) | 197 | 197 |
| [Rewrite](06-rewrite.md) | 20 | 44 |
| [Casual chat](07-casual.md) | 31 | 28 |

## Measured comparison

An earlier test used 15 technical prompts, 1 run each, before the last rule changes.

| Measure | Off | On |
|---|---|---|
| Average words in a sentence | 15.2 | 10.6 |
| Sentences over 20 words | 24% | 5% |
| Sentences over 25 words | 11% | 0% |

The sentence counter is approximate.

## Run a comparison yourself

Run a prompt without the plugin:

```bash
claude -p --setting-sources "" "How does a load balancer work?"
```

Run the same prompt with the plugin, from a clone of this repository:

```bash
claude -p --setting-sources "" --plugin-dir . "How does a load balancer work?"
```
