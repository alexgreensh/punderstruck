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
import socket
import sys
import time
import unicodedata
import urllib.error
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
    "botany", "zoology", "derogatory", "card games", "mining", "knitting",
    "cooking", "climbing",
)

DOMAIN_MARKER_RE = re.compile(
    r"\([^)]*\b(?:" + "|".join(re.escape(marker) for marker in DOMAIN_MARKERS) + r")\b[^)]*\)"
)

PREFIXES = ("re", "un", "non", "pre", "over", "under", "sub", "mis", "dis", "out")
SUFFIXES = ("s", "es", "ed", "ing", "er", "ers", "d", "y", "less", "ful", "ness", "ly")
VOWEL_SUFFIXES = ("ed", "ing", "er", "ers")

MAX_WORKERS = 12

# Function words Datamuse returns as the commonest neighbours ("of cloud", "cloud is").
# They are grammar, not idioms, so the idiom section skips them.
IDIOM_STOPWORDS = frozenset(
    "a an the of in on at to for from by with and or but is are was were be been "
    "that this these those it its as into than then so not no".split()
)
USER_AGENT = "punderstruck (github.com/alexgreensh/punderstruck)"


def fetch_json(url: str, headers: dict[str, str] | None = None):
    for attempt in range(2):
        try:
            req = urllib.request.Request(url)
            req.add_header("User-Agent", USER_AGENT)
            for key, value in (headers or {}).items():
                req.add_header(key, value)
            with urllib.request.urlopen(req, timeout=8) as response:
                return json.loads(response.read())
        except urllib.error.HTTPError as exc:
            if attempt == 0 and (exc.code == 429 or 500 <= exc.code < 600):
                time.sleep(1)
                continue
            return None
        except (urllib.error.URLError, TimeoutError, socket.timeout):
            if attempt == 0:
                time.sleep(1)
                continue
            return None
        except Exception:
            return None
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
    folded = unicodedata.normalize("NFKD", word).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z]", "", folded.lower())


def _same_stem(left: str, right: str) -> bool:
    if left == right:
        return True
    for suffix in SUFFIXES:
        if left == right + suffix or right == left + suffix:
            return True
    for suffix in VOWEL_SUFFIXES:
        if right and left == right + right[-1] + suffix:
            return True
        if left and right == left + left[-1] + suffix:
            return True
        if len(right) >= 3 and right.endswith("e") and left == right[:-1] + suffix:
            return True
        if len(left) >= 3 and left.endswith("e") and right == left[:-1] + suffix:
            return True
    return False


def is_trivial_variant(word: str, handle: str) -> bool:
    """Inflections and prefix derivations of the handle are not collisions."""
    left, right = normalize(word), normalize(handle)
    if _same_stem(left, right):
        return True
    for prefix in PREFIXES:
        if left.startswith(prefix) and len(left) - len(prefix) >= 3:
            if _same_stem(left[len(prefix):], right):
                return True
        if right.startswith(prefix) and len(right) - len(prefix) >= 3:
            if _same_stem(left, right[len(prefix):]):
                return True
    return False


def usable(item: dict, handle: str) -> bool:
    word = item.get("word", "")
    if not word or is_proper_noun(item):
        return False
    if is_trivial_variant(word, handle):
        return False
    return frequency(item) >= MIN_FREQ


def has_domain_marker(entry: str) -> bool:
    return bool(DOMAIN_MARKER_RE.search(entry.lower()))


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
        if has_domain_marker(entry):
            add(entry)
    if len(picked) < limit and len(defs) > limit:
        step = max(1, len(defs) // limit)
        for entry in defs[::step]:
            add(entry)
    return picked


def extract_defs(data: object, target: str) -> list[str]:
    if not isinstance(data, list) or not data:
        return []
    first = data[0]
    if not isinstance(first, dict):
        return []
    if normalize(first.get("word", "")) != normalize(target):
        return []
    defs = first.get("defs", [])
    return defs if isinstance(defs, list) else []


def content_words(handle: str) -> list[str]:
    parts = [part for part in re.split(r"[\s-]+", handle.strip()) if part]
    if len(parts) <= 1:
        return []
    words: list[str] = []
    seen: set[str] = set()
    for part in parts:
        norm = normalize(part)
        if len(norm) >= 4 and norm not in seen:
            seen.add(norm)
            words.append(part)
    return words


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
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
        "--idioms",
        action="store_true",
        help="Also fetch bigram idiom hooks (rel_bgb and rel_bga) per handle.",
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
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    global MIN_FREQ
    MIN_FREQ = args.min_freq

    raw_handles = [handle.strip() for handle in args.handles if handle and handle.strip()]
    handles: list[str] = []
    for handle in raw_handles:
        if not normalize(handle):
            print(f"Note: dropping handle {handle!r} (normalizes to empty)", file=sys.stderr)
            continue
        handles.append(handle)

    if not handles:
        print("Error: provide at least one --handle", file=sys.stderr)
        return 1

    jobs: dict[str, tuple[str, dict[str, str] | None]] = {}
    handle_content_words: dict[str, list[str]] = {}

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
        if args.idioms:
            jobs[f"bgb:{handle}"] = (f"https://api.datamuse.com/words?rel_bgb={quoted}&max=10&md=f", None)
            jobs[f"bga:{handle}"] = (f"https://api.datamuse.com/words?rel_bga={quoted}&max=10&md=f", None)

        cwords = content_words(handle)
        handle_content_words[handle] = cwords
        for cw in cwords:
            cw_quoted = urllib.parse.quote(cw)
            jobs[f"def:{handle}:{cw}"] = (f"https://api.datamuse.com/words?sp={cw_quoted}&md=d&max=1", None)
            jobs[f"hom:{handle}:{cw}"] = (f"https://api.datamuse.com/words?rel_hom={cw_quoted}&max=8&md=fp", None)

    results: dict[str, object] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(MAX_WORKERS, len(jobs) or 1)) as pool:
        future_map = {
            pool.submit(fetch_json, url, headers): key
            for key, (url, headers) in jobs.items()
        }
        for future in concurrent.futures.as_completed(future_map):
            results[future_map[future]] = future.result()

    failed_requests = [key for key in jobs if results.get(key) is None]
    handle_keys = [key for key in jobs if key != "seeds"]

    def keep(key: str, target: str) -> list[dict]:
        data = results.get(key)
        if not isinstance(data, list):
            return []
        if args.raw:
            return data
        return [item for item in data if usable(item, target)]

    if not any(isinstance(results.get(key), list) for key in handle_keys):
        print("DATAMUSE UNREACHABLE. Fall back to comedy theory and phonetic intuition.")
        if failed_requests:
            print()
            print("WARNINGS:")
            for key in failed_requests:
                print(f"- {key} failed")
        return 2

    # 1. Polysemy: one spelling, two worlds. The strongest mechanism, so it leads.
    print("POLYSEMY (mechanism 1 -- same word, different worlds. TRY THESE FIRST):")
    any_poly = False
    for handle in handles:
        defs = extract_defs(results.get(f"def:{handle}"), handle)
        senses = distinct_senses(defs)
        if len(senses) >= 2:
            any_poly = True
            print(f"- {handle} ({len(defs)} senses on record):")
            for sense in senses:
                print(f"    * {sense.replace(chr(9), '. ').strip()}")
        for cw in handle_content_words[handle]:
            cw_defs = extract_defs(results.get(f"def:{handle}:{cw}"), cw)
            cw_senses = distinct_senses(cw_defs)
            if len(cw_senses) >= 2:
                any_poly = True
                print(f"- {handle} [{cw}] ({len(cw_defs)} senses on record):")
                for sense in cw_senses:
                    print(f"    * {sense.replace(chr(9), '. ').strip()}")
    if not any_poly:
        print("- (none: handles are single-sense. Lean on phrase collisions below.)")

    # 2. Phrase collisions: a word that sounds like several words. Rare and lethal.
    print()
    print("PHRASE COLLISIONS (mechanism 2 -- one word sounds like a whole phrase. HIGH VALUE):")
    any_phrase = False
    for handle in handles:
        found: dict[str, float] = {}
        for key in (f"sl:{handle}", f"cns:{handle}"):
            for item in keep(key, handle):
                word = item["word"]
                if " " in word or "-" in word:
                    found[word] = max(found.get(word, 0.0), frequency(item))
        ranked_phrases = [word for word, _ in sorted(found.items(), key=lambda pair: -pair[1])][:6]
        if ranked_phrases:
            any_phrase = True
            print(f"- {handle} -> {', '.join(ranked_phrases)}")
    if not any_phrase:
        print("- (none)")

    if args.idioms:
        print()
        print("IDIOM HOOKS (phrases the word lives inside):")
        for handle in handles:
            hooks: dict[str, float] = {}
            for key, is_before in ((f"bgb:{handle}", True), (f"bga:{handle}", False)):
                for item in keep(key, handle):
                    word = item["word"]
                    if word.lower() in IDIOM_STOPWORDS or len(word) < 3:
                        continue
                    phrase = f"{word} {handle}" if is_before else f"{handle} {word}"
                    hooks[phrase] = max(hooks.get(phrase, 0.0), frequency(item))
            ranked_hooks = sorted(hooks.items(), key=lambda pair: -pair[1])[:8]
            rendered = ", ".join(phrase for phrase, _ in ranked_hooks)
            print(f"- {handle} -> {rendered if ranked_hooks else '(none)'}")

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

    # 4. Homophones and near-misses, exact homophones first, then frequency-ranked near-misses.
    print()
    print("SOUND-ALIKES (mechanism 4 -- ranked by how often people actually say them):")
    for handle in handles:
        hom_items: dict[str, float] = {}
        for item in keep(f"hom:{handle}", handle):
            word = item["word"]
            if " " in word or "-" in word:
                continue
            hom_items[word] = max(hom_items.get(word, 0.0), frequency(item))
        for cw in handle_content_words[handle]:
            for item in keep(f"hom:{handle}:{cw}", cw):
                word = item["word"]
                if " " in word or "-" in word:
                    continue
                hom_items[word] = max(hom_items.get(word, 0.0), frequency(item))

        near_items: dict[str, float] = {}
        for key in (f"sl:{handle}", f"cns:{handle}"):
            for item in keep(key, handle):
                word = item["word"]
                if " " in word or "-" in word or word in hom_items:
                    continue
                # A multi-word handle's sound-alikes are mostly its own words back.
                if any(is_trivial_variant(word, part) for part in handle.split()):
                    continue
                near_items[word] = max(near_items.get(word, 0.0), frequency(item))

        ranked_homs = sorted(hom_items.items(), key=lambda pair: -pair[1])
        ranked_near = sorted(near_items.items(), key=lambda pair: -pair[1])
        rendered_parts = [
            f"{word} ({freq:.0f}) (homophone)" for word, freq in ranked_homs
        ] + [
            f"{word} ({freq:.0f})" for word, freq in ranked_near
        ]
        rendered_parts = rendered_parts[:8]
        print(f"- {handle} -> {', '.join(rendered_parts) if rendered_parts else '(none)'}")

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

    if failed_requests:
        print()
        print("WARNINGS:")
        for key in failed_requests:
            print(f"- {key} failed")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
