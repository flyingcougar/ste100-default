# Examples

Each file shows 1 prompt and 2 replies, with the plugin off and on. Short replies are side by side. Long replies are one above the other, and you can close each one.

The replies are real model output. They are not edited. Each prompt ran 3 times for each case, and each file shows the first run. A new run gives different text. Read the replies as samples, not as proof.

Model: `claude-sonnet-5-6`. Plugin version: 0.2.2.

| Example | Words in the file, off | Words in the file, on | Average of 3 runs, off | Average of 3 runs, on |
|---|---|---|---|---|
| [Explanation](01-explanation.md) | 358 | 258 | 383 | 273 |
| [Debugging](02-debugging.md) | 178 | 141 | 198 | 148 |
| [Code review](03-code-review.md) | 248 | 182 | 236 | 211 |
| [Procedure](04-procedure.md) | 262 | 346 | 283 | 351 |
| [Specification](05-spec.md) | 213 | 178 | 190 | 190 |
| [Rewrite](06-rewrite.md) | 45 | 27 | 43 | 41 |
| [Casual chat](07-casual.md) | 27 | 25 | 23 | 21 |

The word counts include code. The procedure replies are longer with the plugin on. That prompt is about a leaked secret, and the style asks for complete replies about security.

## Measured comparison

This comparison uses the first 6 prompts in the table, 3 runs each. It does not include the casual chat.

| Measure | Off | On |
|---|---|---|
| Average words in a sentence | 13.3 | 11.7 |
| Sentences over 20 words | 21% | 7% |
| Sentences over 25 words | 5% | 0% |

The sentence counter is approximate. It does not count code, tables, or headings. No person has tested whether the replies are easier to read.

A separate test of version 0.2.2 measured reply length. It used 7 technical prompts, 3 runs each.

| Prompts | Fewer words with the plugin on |
|---|---|
| All 7 prompts | about 14% |
| 4 ordinary prompts | about 22% |
| 3 prompts about security, data loss, or production risk | about 5% |

For the last group, the style asks for complete replies.

## Run a comparison yourself

Run a prompt without the plugin:

```bash
claude -p --setting-sources "" "How does a load balancer work?"
```

Run the same prompt with the plugin, from a clone of this repository:

```bash
claude -p --setting-sources "" --plugin-dir . "How does a load balancer work?"
```
