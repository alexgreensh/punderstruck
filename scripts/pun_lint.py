#!/usr/bin/env python3
"""Lint pun candidates and the final reply before anything is served.

The craft rules in SKILL.md are easy to state and easy to forget mid-generation:
the pun word has to land last, never appear in the setup, the topic's obvious
puns are banned, and none of the pipeline may leak into the reply. This script
checks the ones a machine can check, so the model spends its judgement on the
ones it cannot (is it funny, is it fresh).

Usage:
  python3 scripts/pun_lint.py candidates.json      # check candidates
  python3 scripts/pun_lint.py --reply reply.txt    # check the final reply
  echo '{...}' | python3 scripts/pun_lint.py -     # candidates on stdin

candidates.json:
  {"banned": ["arrested for battery", "shocking"],
   "candidates": [{"text": "...", "pun_word": "weight"},
                  {"text": "...", "pun_word": "credits", "callback": true}],
   "one_liner": true}

Exit 0 = clean, 1 = at least one FAIL (fix or drop that candidate), 2 = bad input.
Python standard library only.
"""

import json
import re
import sys

# Pipeline vocabulary that must never reach the user (the OUTPUT FIREWALL).
LEAKS = [
    r"\bdatamuse\b", r"\bhandles?\b:", r"\bpipeline\b", r"\bstep \d\b",
    r"^\s*mode:", r"\bscor(e|ing)\b.*\d+/30", r"\bcandidates?\s*#?\d", r"\bC[1-9]:",
    r"\bpolysemy\b", r"\bcognitive distance\b", r"\bprobe (output|line|returned)\b",
    r"^\s*(let me|first i'll|now i'll)\b",
]
GENERIC_OPENERS = [
    r"^why did the\b", r"^a (guy|man|woman|person)\b", r"^i told my\b",
]
STOPWORDS = {"a", "an", "the", "it", "its", "that", "this", "to", "of", "for",
             "on", "in", "me", "my", "up", "out", "all", "now", "again", "too"}


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def stems(word):
    """Forms a word could share with its relatives: raised -> {rais, raise}.

    The e is only restored after a suffix is stripped, so pun pairs such as
    pan/pane or cap/cape stay distinct.
    """
    word = word.lower().strip("'")
    for suffix in ("ings", "ing", "ers", "er", "es", "ed", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            base = word[: -len(suffix)]
            return {base, base + "e"} if suffix != "s" else {base}
    return {word}


def related(a, b):
    return bool(stems(a) & stems(b))


def check_candidate(cand, banned, one_liner):
    issues = []
    text = (cand.get("text") or "").strip()
    pun = (cand.get("pun_word") or "").strip().lower()
    if not text:
        return [("FAIL", "empty candidate text")]
    ws = words(text)
    if "—" in text:
        issues.append(("FAIL", "em-dash: use a comma or a period"))
    if pun:
        pun_last = pun.split()[-1]
        positions = [i for i, w in enumerate(ws) if related(w, pun_last)]
        if not positions:
            issues.append(("FAIL", f"pun word '{pun}' is not in the line"))
        else:
            tail = [w for w in ws[positions[-1] + 1:] if w not in STOPWORDS]
            if len(positions) > 1:
                if cand.get("callback"):
                    issues.append(("WARN", f"'{pun}' repeats on purpose (callback): make sure the last one carries the new meaning"))
                else:
                    issues.append(("FAIL", f"'{pun}' appears in the setup too: the Golden Rule, cut the early one (or mark a deliberate repeat \"callback\": true)"))
            if tail:
                issues.append(("WARN", f"pun word is not last; {len(tail)} word(s) after it dilute the reveal: {' '.join(tail)}"))
    else:
        issues.append(("WARN", "no pun_word given, so placement was not checked"))
    if one_liner and not 8 <= len(ws) <= 22:
        issues.append(("WARN", f"{len(ws)} words; one-liners land best at 8-20"))
    low = text.lower()
    for phrase in banned:
        p = phrase.strip().lower()
        if p and (p in low or (len(words(p)) == 1 and any(related(p, w) for w in ws))):
            issues.append(("FAIL", f"uses banned obvious pun '{phrase}'"))
    for pat in GENERIC_OPENERS:
        if re.search(pat, low):
            issues.append(("WARN", "generic subject: name a specific person or thing"))
    return issues


def check_reply(text):
    issues = []
    for line in text.splitlines():
        for pat in LEAKS:
            if re.search(pat, line, re.IGNORECASE):
                issues.append(("FAIL", f"pipeline leak ({pat}): {line.strip()[:80]}"))
    if "—" in text:
        issues.append(("FAIL", "em-dash in reply"))
    if re.search(r"^(here('| i)s|here are)\b", text.strip(), re.IGNORECASE):
        issues.append(("FAIL", "preamble: the first line must be the joke itself"))
    return issues


def report(rows):
    fails = 0
    for label, issues in rows:
        status = "FAIL" if any(s == "FAIL" for s, _ in issues) else ("WARN" if issues else "ok")
        fails += status == "FAIL"
        print(f"[{status}] {label}")
        for sev, msg in issues:
            print(f"    {sev}: {msg}")
    return 1 if fails else 0


def main(argv):
    if len(argv) >= 2 and argv[0] == "--reply":
        try:
            text = sys.stdin.read() if argv[1] == "-" else open(argv[1], encoding="utf-8").read()
        except OSError as e:
            print(f"Error: cannot read reply file: {e}. Pass a path or '-' for stdin.")
            return 2
        return report([("reply", check_reply(text))])
    if len(argv) != 1:
        print(__doc__)
        return 2
    try:
        raw = sys.stdin.read() if argv[0] == "-" else open(argv[0], encoding="utf-8").read()
        data = json.loads(raw)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Error: {e}. Expected JSON like {{\"banned\": [...], \"candidates\": [{{\"text\": ..., \"pun_word\": ...}}]}}.")
        return 2
    cands = data.get("candidates") or []
    if not cands:
        print("Error: no candidates in input.")
        return 2
    banned = data.get("banned") or []
    one_liner = data.get("one_liner", True)
    rows = [(c.get("text", "")[:70], check_candidate(c, banned, one_liner)) for c in cands]
    return report(rows)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
