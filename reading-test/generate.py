#!/usr/bin/env python3
"""Generate the replies and the comprehension questions for the reading test.

Usage: python3 reading-test/generate.py replies | questions
Output: the JSON in the `data` script element of reading-test/index.html
Each step keeps the items that exist already. Delete an item to generate it again.
"""
import concurrent.futures as cf
import json
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
PAGE = HERE / "index.html"
DATA = re.compile(r'(<script type="application/json" id="data">)(.*?)(</script>)', re.S)
MODEL = "claude-sonnet-5-6"
WORKERS = 14

# The first topic is for practice. The page does not count it.
TOPICS = [
    ("practice", "What is the difference between `git fetch` and `git pull`?"),
    ("index", "Our Postgres table `orders` has 80 million rows and is live in production. I need to add an index on `customer_id`. How do I do it safely?"),
    ("queue", "Should I use a message queue or direct HTTP calls between our order service and our email service?"),
    ("oom", "My Kubernetes pod is in CrashLoopBackOff with exit code 137. What should I check?"),
    ("refresh", "How does OAuth refresh token rotation work, and why would I use it?"),
    ("leak", "I committed an AWS secret key to a public GitHub repo 10 minutes ago. What do I do?"),
    ("wal", "My Postgres server disk is full because pg_wal is huge. Can I delete the old files in pg_wal?"),
    ("stampede", "What is a cache stampede and how do I prevent it?"),
    ("idempotency", "Why does our payment API need idempotency keys, and how should the server handle them?"),
    ("isolation", "Explain the difference between the read committed and repeatable read isolation levels in Postgres."),
    ("probes", "What is the difference between a liveness probe and a readiness probe in Kubernetes?"),
    ("cors", "My browser blocks a request with a CORS error, but the same request works in curl. Why?"),
    ("float", "Why is 0.1 + 0.2 not equal to 0.3 in JavaScript, and what should I use for money?"),
    ("rebase", "My teammates use the same feature branch as me. Is it safe to rebase it and force push?"),
    ("nplus1", "Our page with 50 blog posts makes 51 SQL queries. What is happening and how do I fix it?"),
    ("dns", "I changed the DNS record for our site an hour ago, but some users still reach the old server. Why?"),
    ("jwt", "Should I store a JWT in localStorage or in a cookie?"),
    ("retry", "How should a client retry failed requests without overloading the server?"),
    ("deadlock", "Two of our transactions sometimes fail with `deadlock detected`. What causes it and how do I prevent it?"),
    ("column", "How do I rename a database column without downtime while the application is running?"),
    ("bluegreen", "What is the difference between a blue-green deployment and a canary deployment? Which one fits a small team?"),
    ("closure", "Why does this print 3 three times?\n\nfor (var i = 0; i < 3; i++) {\n  setTimeout(() => console.log(i), 0);\n}"),
    ("pool", "Our app opens a new database connection for each request and gets slow under load. What should we do?"),
    ("replica", "Users save their profile and then see the old data for a second. We read from a Postgres replica. What can we do?"),
    ("ratelimit", "How does a token bucket rate limiter work?"),
]


def claude(prompt, *args):
    with tempfile.TemporaryDirectory() as cwd:
        run = subprocess.run(
            ["claude", "-p", "--no-session-persistence", "--setting-sources", "",
             "--model", MODEL, "--tools", "", *args],
            input=prompt, capture_output=True, text=True, cwd=cwd, check=True)
    return run.stdout.strip()


def load():
    return json.loads(DATA.search(PAGE.read_text()).group(2))


def save(data):
    ordered = {key: data[key] for key, _ in TOPICS if key in data}
    # "<\\/" keeps a closing tag in a reply from ending the script element.
    text = json.dumps(ordered, indent=1, ensure_ascii=False).replace("</", "<\\/")
    PAGE.write_text(DATA.sub(lambda m: m[1] + text + m[3], PAGE.read_text(), count=1))


def replies():
    data = load()
    for key, prompt in TOPICS:
        data.setdefault(key, {})["prompt"] = prompt
    jobs = [(k, v) for k, _ in TOPICS for v in ("off", "on") if v not in data[k]]

    def job(item):
        key, version = item
        plugin = ["--plugin-dir", str(HERE.parent)] if version == "on" else []
        return item, claude(data[key]["prompt"], *plugin)

    with cf.ThreadPoolExecutor(WORKERS) as pool:
        for (key, version), text in pool.map(job, jobs):
            data[key][version] = text
    save(data)
    for version in ("off", "on"):
        words = [len(data[k][version].split()) for k, _ in TOPICS[1:]]
        print(version, "mean words", round(sum(words) / len(words)))


WRITE = """You write comprehension questions for a reading test. Two replies answer the same user question. \
Each reader sees only ONE of them, so each question must be fully answerable from EITHER reply.

Write 5 multiple-choice questions about different facts that BOTH replies state. Rules:
- Test a cause, a condition, a warning, or an action. Do not test wording or trivia.
- Use neutral wording that does not copy a phrase that only one reply uses.
- Give 4 options of similar length. Exactly 1 is correct according to both replies. The wrong options must be plausible.
- Do not ask something that a person can answer from the user question alone.

Output JSON only: {"questions":[{"q":"...","options":["...","...","...","..."],"answer":0}]}"""

CHECK = """Answer each multiple-choice question using ONLY the text below. Do not use your own knowledge. \
If the text does not clearly support exactly one option, answer -1.
Output JSON only: {"answers":[0]}"""


def parse(text):
    return json.loads(re.search(r"\{.*\}", text, re.S).group(0))


def questions():
    data = load()

    def job(key):
        item = data[key]
        for _ in range(3):
            try:
                made = parse(claude(f"{WRITE}\n\nUSER QUESTION:\n{item['prompt']}\n\nREPLY 1:\n{item['off']}\n\nREPLY 2:\n{item['on']}"))["questions"]
                listed = "\n".join(f"{n}. {q['q']}\n" + "\n".join(f"  {i}: {o}" for i, o in enumerate(q["options"])) for n, q in enumerate(made))
                checks = [parse(claude(f"{CHECK}\n\nTEXT:\n{item[v]}\n\nQUESTIONS:\n{listed}"))["answers"] for v in ("off", "on")]
                good = [q for n, q in enumerate(made) if all(c[n] == q["answer"] for c in checks)]
            except (ValueError, AttributeError, KeyError, IndexError):
                continue
            if len(good) >= 3:
                return key, good[:3]
        return key, None

    todo = [k for k, _ in TOPICS if "questions" not in data[k]]
    with cf.ThreadPoolExecutor(WORKERS) as pool:
        for key, good in pool.map(job, todo):
            if good:
                data[key]["questions"] = good
            else:
                print("NO QUESTIONS for", key)
    save(data)
    print("topics with questions:", sum("questions" in item for item in data.values()))


if __name__ == "__main__":
    {"replies": replies, "questions": questions}[sys.argv[1]]()
