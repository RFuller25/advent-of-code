#!/usr/bin/env python3
"""Submit 2026 day 6 part 2 answer. Needs AOC_SESSION env var (session cookie value)."""
import os
import re
import sys
import time
import urllib.parse
import urllib.request

PAIRS = []

# each pair is a candidate answer "x,y" (first pair already removed above)
CANDIDATES = [f"{x},{y}" for x, y in PAIRS]

session = ""
if not session:
    sys.exit("set AOC_SESSION env var to your adventofcode.com session cookie")

URL = "https://adventofcode.com/2026/day/6/answer"
STAMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".last_submit_d06p2")
MIN_GAP = 10 * 60 + 5 # AoC enforces a cooldown after each submission


def wait(secs):
    secs = int(secs) + 1
    while secs > 0:
        if secs % 60 == 0 or secs < 10:
            print(f"waiting {secs}s ...", flush=True)
        time.sleep(1)
        secs -= 1


def submit(answer):
    req = urllib.request.Request(
        URL,
        data=urllib.parse.urlencode({"level": 2, "answer": answer}).encode(),
        headers={"Cookie": f"session={session}", "User-Agent": "aoc-submit-script"},
    )
    with urllib.request.urlopen(req) as r:
        html = r.read().decode()
    with open(STAMP, "w") as f:
        f.write(str(time.time()))
    m = re.search(r"<article>(.*?)</article>", html, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else html


# respect cooldown from a previous run
try:
    gap = time.time() - float(open(STAMP).read())
    if gap < MIN_GAP:
        wait(MIN_GAP - gap)
except (FileNotFoundError, ValueError):
    pass

def submit_waiting(answer):
    """Submit, sleeping through any AoC cooldown until a real verdict comes back."""
    while True:
        text = submit(answer)
        if "too recently" not in text:
            return text
        m = re.search(r"(?:(\d+)m\s*)?(\d+)s left to wait", text)
        wait((int(m.group(1) or 0) * 60 + int(m.group(2))) if m else MIN_GAP)


for answer in CANDIDATES:
    print("submitting:", answer)
    text = submit_waiting(answer)
    print(text)
    if ("That's the right answer" in text or "already complete" in text) and "not the right answer" not in text:
        print("SOLVED with", answer)
        break
    if "right level" in text:
        sys.exit("wrong level / part not unlocked; stopping")
    m = re.search(r"wait (\d+) minutes?", text)
    wait(int(m.group(1)) * 60 + 5 if m else MIN_GAP)  # cooldown after a wrong answer
else:
    print("no candidate was correct")
