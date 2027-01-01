# Reading effort test

This test compares how much effort people need to read replies with the plugin off and on. It measures the reading time, the mental effort (a rating from 1 to 9), and the correct answers to 3 questions. It does not measure stress.

## Run the test

1. Send `index.html` to each reader. It is 1 file, and it works offline.
2. Put half of the readers in group A and the other half in group B. Give each reader a code. Do not tell the readers what the 2 versions are.
3. Ask each reader to send you the result file.
4. Open `index.html`, select **Compare result files**, and choose all the result files together.

Use 8 readers or more. With fewer readers, the test can miss a real difference. Include readers who are not native English speakers.

## Read the results

- The plugin helps if the time or the effort decreases and the correct answers do not decrease.
- If the 95% range includes 0, the test does not show a difference.

## Limits

- Each reader sees only 1 version of each topic. Group A and group B see opposite versions.
- A reader who knows a topic can answer without the text.
- A reader who knows the style can recognize it. The maintainer of this plugin is not a neutral reader.
- The test uses single replies. It does not measure long conversations.
- The versions are visible in the source of the page and in the result files.

## Content

The page has 24 topics and 1 practice topic. `claude-sonnet-5-6` wrote the replies with version 0.2.2 and the questions. The replies are not edited. A second model run answered each question correctly from each version alone.

To generate the content again, replace the JSON in the `data` script element of `index.html` with `{}`, then run these commands:

```bash
python3 reading-test/generate.py replies
```

```bash
python3 reading-test/generate.py questions
```
