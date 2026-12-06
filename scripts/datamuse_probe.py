#!/usr/bin/env python3
"""Fetch pun-construction raw material from Datamuse, ranked by usable signal.

The point of this probe is not to dump everything Datamuse knows. It is to hand
back the small set of collisions a human comedy writer would actually reach for,
sorted by the mechanism hierarchy the skill uses (polysemy first, phrase
collisions next, then compounds and homophones).

Example:
    python3 scripts/datamuse_probe.py \
      --topic "marketing and AI" \
      --handle marketing --handle funnel --handle model --handle lead
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import sys
import urllib.parse
import urllib.request

# Words below this corpus frequency (occurrences per million) are surnames,
# typos, or dictionary curiosities. They cannot carry a pun because the
# listener has never heard them.
MIN_FREQ = 0.45

# A sense carrying one of these markers sits in a different world from the
# handle's everyday meaning, which is exactly where cognitive distance lives.
DOMAIN_MARKERS = (
    "slang", "informal", "figuratively", "collective", "nautical", "finance",
    "computing", "music", "military", "sports", "law", "medicine", "poker",
    "cricket", "baseball", "chess", "printing", "typography", "geology",
    "botany", "zoology", "archaic", "derogatory", "obsolete",
    "card games", "heraldry", "mining", "knitting", "cooking", "climbing",
)

USER_AGENT = "punderstruck (github.com/alexgreensh/punderstruck)"


def fetch_json(url: str, headers: dict[str, str] | None = None):
    try:
        req = urllib.request.Request(url)
        req.add_header("User-Agent", USER_AGENT)
        for key, value in (headers or {}).items():
            req.add_header(key, value)
        with urllib.request.urlopen(req, timeout=8) as response:
            return json.loads(response.read())
    except Exception:
        return None


def frequency(item: dict) -> float:
    for tag in item.get("tags", []):
        if tag.startswith("f:"):
            try:
                return float(tag[2:])
            except ValueError:
                return 0.0
    return 0.0


def is_proper_noun(item: dict) -> bool:
    return "prop" in item.get("tags", [])


def normalize(word: str) -> str:
    return re.sub(r"[^a-z]", "", word.lower())


def is_trivial_variant(word: str, handle: str) -> bool:
    """Inflections and respellings of the handle are not collisions."""
    left, right = normalize(word), normalize(handle)
    if left == right:
        return True
    for suffix in ("s", "es", "ed", "ing", "er", "ers", "d"):
        if left == right + suffix or right == left + suffix:
            return True
    # Same first four letters and near-identical length is a respelling, not a pun.
    if len(right) >= 4 and left[:4] == right[:4] and abs(len(left) - len(right)) <= 1:
        return True
    return False


def usable(item: dict, handle: str) -> bool:
    word = item.get("word", "")
    if not word or is_proper_noun(item):
        return False
    if is_trivial_variant(word, handle):
        return False
    return frequency(item) >= MIN_FREQ


def distinct_senses(defs: list[str], limit: int = 5) -> list[str]:
    """Pick senses that are far apart, not five rewordings of the first one.

    Datamuse returns senses grouped by part of speech and ordered from most to
    least common, so the first five are usually synonyms of each other. Prefer
    one sense per part of speech, promote anything carrying a domain marker,
    then spread the remainder across the whole list.
    """
    if not defs:
        return []
    picked: list[str] = []
    seen_pos: set[str] = set()

    def add(entry: str) -> None:
        if entry not in picked and len(picked) < limit:
            picked.append(entry)

    for entry in defs:
        pos = entry.split("\t", 1)[0]
        if pos not in seen_pos:
            seen_pos.add(pos)
            add(entry)
    for entry in defs:
        if any(marker in entry.lower() for marker in DOMAIN_MARKERS):
            add(entry)
    if len(picked) < limit and len(defs) > limit:
        step = max(1, len(defs) // limit)
        for entry in defs[::step]:
            add(entry)
    return picked


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Rank pun-usable collisions for a topic and its handles."
    )
    parser.add_argument("--topic", default="", help="Topic label, used for seed lookup.")
    parser.add_argument(
        "--handle",
        action="append",
        dest="handles",
        default=[],
        help="Handle to probe. Repeat for multiple handles.",
    )
    parser.add_argument(
        "--seeds",
        action="store_true",
        help="Also query icanhazdadjoke. Off by default: it returns nothing for most topics.",
    )
    parser.add_argument(
        "--skip-seeds",
        action="store_true",
        help="Accepted for backwards compatibility. Seeds are already off by default.",
    )
    parser.add_argument(
        "--expand",
        action="store_true",
        help="Also fetch means-like terms, for widening a thin handle set.",
    )
    parser.add_argument(
        "--min-freq",
        type=float,
        default=MIN_FREQ,
        help=f"Corpus frequency floor per million. Default {MIN_FREQ}.",
    )
    parser.add_argument(
        "--raw",
        action="store_true",
        help="Disable filtering. Diagnostic only.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    global MIN_FREQ
    MIN_FREQ = args.min_freq

    handles = [handle.strip() for handle in args.handles if handle and handle.strip()]
    if not handles:
        print("Error: provide at least one --handle", file=sys.stderr)
        return 1

    jobs: dict[str, tuple[str, dict[str, str] | None]] = {}

    if args.topic and args.seeds and not args.skip_seeds:
        topic = urllib.parse.quote(args.topic)
        jobs["seeds"] = (
            f"https://icanhazdadjoke.com/search?term={topic}&limit=3",
            {"Accept": "application/json"},
        )

    for handle in handles:
        quoted = urllib.parse.quote(handle)
        jobs[f"sl:{handle}"] = (f"https://api.datamuse.com/words?sl={quoted}&max=25&md=fp", None)
        jobs[f"cns:{handle}"] = (f"https://api.datamuse.com/words?rel_cns={quoted}&max=25&md=fp", None)
        jobs[f"hom:{handle}"] = (f"https://api.datamuse.com/words?rel_hom={quoted}&max=8&md=fp", None)
        jobs[f"def:{handle}"] = (f"https://api.datamuse.com/words?sp={quoted}&md=d&max=1", None)
        # Short handles match as incidental letter runs ("ai" inside "sustain"), so the
        # compound query is only meaningful once the handle is a word in its own right.
        if len(normalize(handle)) >= 4:
            jobs[f"cmp:{handle}"] = (f"https://api.datamuse.com/words?sp=*{quoted}*&max=20&md=fp", None)
        if args.expand:
            jobs[f"ml:{handle}"] = (f"https://api.datamuse.com/words?ml={quoted}&max=10&md=fp", None)

    results: dict[str, object] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(32, len(jobs) or 1)) as pool:
        future_map = {
            pool.submit(fetch_json, url, headers): key
            for key, (url, headers) in jobs.items()
        }
        for future in concurrent.futures.as_completed(future_map):
            results[future_map[future]] = future.result()

    def keep(key: str, handle: str) -> list[dict]:
        data = results.get(key)
        if not isinstance(data, list):
            return []
        if args.raw:
            return data
        return [item for item in data if usable(item, handle)]

    reachable = any(isinstance(results.get(f"sl:{h}"), list) for h in handles)
    if not reachable:
        print("DATAMUSE UNREACHABLE. Fall back to comedy theory and phonetic intuition.")
        return 2

    # 1. Polysemy: one spelling, two worlds. The strongest mechanism, so it leads.
    print("POLYSEMY (mechanism 1 -- same word, different worlds. TRY THESE FIRST):")
    any_poly = False
    for handle in handles:
        data = results.get(f"def:{handle}")
        defs = data[0].get("defs", []) if isinstance(data, list) and data else []
        senses = distinct_senses(defs)
        if len(senses) < 2:
            continue
        any_poly = True
        print(f"- {handle} ({len(defs)} senses on record):")
        for sense in senses:
            print(f"    * {sense.replace(chr(9), '. ').strip()}")
    if not any_poly:
        print("- (none: handles are single-sense. Lean on phrase collisions below.)")

    # 2. Phrase collisions: a word that sounds like several words. Rare and lethal.
    print()
    print("PHRASE COLLISIONS (mechanism 2 -- one word sounds like a whole phrase. HIGH VALUE):")
    any_phrase = False
    for handle in handles:
        found: list[str] = []
        for key in (f"sl:{handle}", f"cns:{handle}"):
            for item in keep(key, handle):
                word = item["word"]
                if " " in word or "-" in word:
                    if word not in found:
                        found.append(word)
        if found:
            any_phrase = True
            print(f"- {handle} -> {', '.join(found[:6])}")
    if not any_phrase:
        print("- (none)")

    # 3. Compound splits: the word already contains a smaller word.
    print()
    print("COMPOUND EMBEDDINGS (mechanism 3 -- split the word to expose a hidden one):")
    for handle in handles:
        if len(normalize(handle)) < 4:
            print(f"- {handle} -> (skipped: too short to embed meaningfully)")
            continue
        words = [
            item["word"]
            for item in keep(f"cmp:{handle}", handle)
            if normalize(handle) in normalize(item["word"])
        ]
        print(f"- {handle} -> {', '.join(words[:8]) if words else '(none)'}")

    # 4. Homophones and near-misses, frequency-ranked so real words win.
    print()
    print("SOUND-ALIKES (mechanism 4 -- ranked by how often people actually say them):")
    for handle in handles:
        pool_items = {}
        for key in (f"hom:{handle}", f"sl:{handle}", f"cns:{handle}"):
            for item in keep(key, handle):
                word = item["word"]
                if " " in word or "-" in word:
                    continue  # already surfaced as a phrase collision
                pool_items[word] = max(pool_items.get(word, 0.0), frequency(item))
        ranked = sorted(pool_items.items(), key=lambda pair: -pair[1])[:8]
        rendered = ", ".join(f"{word} ({freq:.0f})" for word, freq in ranked)
        print(f"- {handle} -> {rendered if ranked else '(none)'}")

    if args.expand:
        print()
        print("MEANS-LIKE (for widening a thin handle set):")
        for handle in handles:
            words = [item["word"] for item in keep(f"ml:{handle}", handle)][:8]
            print(f"- {handle} -> {', '.join(words) if words else '(none)'}")

    if args.seeds and not args.skip_seeds:
        print()
        print("SEED JOKES:")
        seed_data = results.get("seeds")
        if isinstance(seed_data, dict) and seed_data.get("results"):
            for joke in seed_data["results"][:3]:
                print(f"- {joke.get('joke', '')}")
        else:
            print("- (none)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
