#!/usr/bin/env python3
"""Join blind judge verdicts back to the answer key and report per-arm results."""

from __future__ import annotations

import json
import pathlib
import re
import statistics
import sys

ROOT = pathlib.Path(__file__).resolve().parent


def load_verdicts(path: pathlib.Path) -> list[dict]:
    text = path.read_text()
    match = re.search(r"\[.*\]", text, re.S)
    if not match:
        raise SystemExit(f"no JSON array found in {path}")
    return json.loads(match.group(0))


def main() -> int:
    key = {item["id"]: item for item in json.loads((ROOT / "answer-key.json").read_text())}
    verdict_files = sorted(ROOT.glob("verdict-*.json"))
    if not verdict_files:
        raise SystemExit("no verdict-*.json files found")

    # per item id -> list of (funny, fresh, works) across judges
    pooled: dict[int, list[tuple[float, float, str]]] = {}
    for path in verdict_files:
        for row in load_verdicts(path):
            pooled.setdefault(int(row["id"]), []).append(
                (float(row["funny"]), float(row["fresh"]), str(row.get("works", "")).lower())
            )

    # Topics present in BOTH arms. Comparing across a mismatched topic mix would let an
    # easy or hard topic masquerade as a skill difference, so this subset is the headline.
    topics_by_arm: dict[str, set[str]] = {}
    for item_id in pooled:
        entry = key[item_id]
        topics_by_arm.setdefault(entry["arm"], set()).add(entry["topic"])
    shared = set.intersection(*topics_by_arm.values()) if topics_by_arm else set()

    def summarize(label: str, allowed_topics: set[str] | None) -> dict[str, dict[str, list[float]]]:
        arms: dict[str, dict[str, list[float]]] = {}
        for item_id, scores in pooled.items():
            entry = key[item_id]
            if allowed_topics is not None and entry["topic"] not in allowed_topics:
                continue
            bucket = arms.setdefault(entry["arm"], {"funny": [], "fresh": [], "works": []})
            bucket["funny"].append(statistics.mean(s[0] for s in scores))
            bucket["fresh"].append(statistics.mean(s[1] for s in scores))
            bucket["works"].append(sum(1 for s in scores if s[2].startswith("y")) / len(scores))

        print(f"\n== {label} ==")
        print(f"{'arm':<5}{'n':>4}{'funny':>9}{'fresh':>9}{'works':>9}")
        for arm in sorted(arms):
            b = arms[arm]
            print(
                f"{arm:<5}{len(b['funny']):>4}"
                f"{statistics.mean(b['funny']):>9.2f}"
                f"{statistics.mean(b['fresh']):>9.2f}"
                f"{statistics.mean(b['works']) * 100:>8.0f}%"
            )
        if "A" in arms and "B" in arms:
            for axis in ("funny", "fresh"):
                a, b = statistics.mean(arms["A"][axis]), statistics.mean(arms["B"][axis])
                delta = b - a
                print(f"  {axis}: A={a:.2f}  B={b:.2f}  delta={delta:+.2f} ({delta / a * 100:+.0f}%)")
        return arms

    print(f"judges: {len(verdict_files)}  items scored: {len(pooled)}")
    print(f"topics shared by both arms: {', '.join(sorted(shared))}")
    summarize(f"MATCHED TOPICS (headline, n={len(shared)} topics)", shared)
    arms = summarize("ALL ITEMS (includes unmatched topics)", None)

    if "A" in arms and "B" in arms:

        print("\nper-item, worst arm-B items first (sanity check for cherry-picking):")
        rows = [
            (statistics.mean(s[0] for s in pooled[i]), key[i]["arm"], key[i]["topic"], key[i]["text"])
            for i in pooled
        ]
        for funny, arm, topic, text in sorted(rows)[:6]:
            print(f"  {funny:.1f} [{arm}/{topic}] {text[:78]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
