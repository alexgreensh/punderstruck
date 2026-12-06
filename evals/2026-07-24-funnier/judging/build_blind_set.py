#!/usr/bin/env python3
"""Build a blinded, shuffled judging set from the two eval arms.

The judge must not be able to tell which skill version produced a line, so every
pun is stripped of its framing (sign-offs, "a few more" headers) and emitted as a
bare numbered item. The answer key is written separately and is never shown to a
judge.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
ARMS = {
    # Arm A was generated from a pristine export of the pre-change skill, outside this repo,
    # so the improved SKILL.md and probe could not leak into the baseline. Its outputs are here.
    "A": ROOT.parent / "arm-a-baseline-v1",
    "B": ROOT.parent / "arm-b",
}

# Deterministic shuffle: no Math.random, no wall clock, reproducible by anyone.
SALT = "punderstruck-2026-07-24"

SKIP_PATTERNS = (
    r"^a few more",
    r"^one more",
    r"^want ",
    r"^ready for",
    r"^i'?ll see myself out",
    r"^i regret nothing",
    r"^#",
    r"^```",
)


def is_pun_line(line: str) -> bool:
    stripped = line.strip()
    if len(stripped) < 15:
        return False
    lowered = stripped.lower()
    return not any(re.search(pattern, lowered) for pattern in SKIP_PATTERNS)


def collect(arm: str, directory: pathlib.Path) -> list[dict]:
    items = []
    if not directory.exists():
        return items
    for path in sorted(directory.glob("*.md")):
        for line in path.read_text().splitlines():
            if is_pun_line(line):
                items.append({"arm": arm, "topic": path.stem, "text": line.strip()})
    return items


def main() -> int:
    items: list[dict] = []
    for arm, directory in ARMS.items():
        found = collect(arm, directory)
        print(f"arm {arm}: {len(found)} puns from {directory}", file=sys.stderr)
        items.extend(found)

    if not items:
        print("No puns collected. Did the arms finish?", file=sys.stderr)
        return 1

    # Stable pseudo-shuffle keyed on content, so the ordering carries no arm signal.
    items.sort(key=lambda item: hashlib.sha256((SALT + item["text"]).encode()).hexdigest())

    key = []
    lines = []
    for index, item in enumerate(items, start=1):
        lines.append(f"{index}. [topic: {item['topic']}] {item['text']}")
        key.append({"id": index, **item})

    (ROOT / "blind-set.txt").write_text("\n".join(lines) + "\n")
    (ROOT / "answer-key.json").write_text(json.dumps(key, indent=2) + "\n")
    print(f"wrote {len(items)} blinded items", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
