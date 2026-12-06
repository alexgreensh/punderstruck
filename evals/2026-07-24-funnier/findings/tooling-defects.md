# Tooling Defects Found in v1, With Receipts

Date: 2026-07-24. Every claim below was reproduced live against the shipping v1 probe.

---

## D1. The probe returned mostly unusable words (severity: high)

`datamuse_probe.py` queried `sl=WORD&max=8` with no metadata and no filtering. Datamuse's
sounds-like endpoint is ranked by phonetic proximity alone, so surnames, foreign spellings,
and dictionary curiosities outranked real words.

Live v1 output, topic "coffee":

```
- brew -> bru, breaux, brue, broo, baru, brou
- bean -> been, bein, bien, beene, beane, beine
- grind -> grand, grinned, grande, grained, grinde, greened
```

Of eighteen returned words, roughly four are usable in a joke. The skill's Construction
Provenance rule requires every pun to trace to a probe result, so the model faced a choice
between building a pun out of "breaux" or quietly violating provenance. The eval outputs
suggest it chose the latter.

**Root cause**: no frequency floor, no proper-noun filter, no inflection filter.

**Fix**: query with `md=fp`, drop `prop`-tagged words, drop inflections and respellings of the
handle, and apply a corpus frequency floor of 0.45 per million. Sound-alikes now print with
their usage frequency so the model can see which collisions a listener would actually
recognise.

Same query, v2:

```
- bean -> been (429), bone (46), beam (22), burn (12), ban (6), bin (6)
- grind -> ground (97), grant (31), grinned (5), grained (3)
```

---

## D2. Mechanism 1 had no tooling at all (severity: high)

`SKILL.md` ranks polysemy first and says "ALWAYS TRY FIRST". The taxonomy file backs this with
Reddit data: polysemy is 35% of top posts at an average score of 42,000, the strongest mechanism
by a wide margin.

The v1 probe never queried word senses. It returned sounds-like, homophones, and means-like
only. So the tool fed the model mechanisms 3, 4 and 5 exclusively while the skill text insisted
on mechanism 1. The model could only satisfy both by inventing polysemy from training data,
which is precisely what the provenance rule forbids.

**Fix**: added a `sp=WORD&md=d` query per handle and a POLYSEMY block printed first. Senses are
deliberately spread rather than taken in order, because Datamuse returns near-synonyms first.
Senses carrying a domain marker (slang, finance, nautical, collective) are promoted, since a
domain marker is a reliable proxy for the cognitive distance the pipeline is hunting for.

Material this surfaces that v1 could never reach:

```
crash  -> a car accident / a market collapse / a group of rhinoceroses
board  -> a plank / a committee / regular meals in a lodging
exit   -> leaving a place / a computing operation / death (euphemistic)
burn   -> fire injury / an effective insult / prison slang for tobacco
deck   -> a pack of cards / a ship's floor / to punch someone
scope  -> the extent of a project / a colonoscopy
```

---

## D3. Phrase collisions were being discarded (severity: medium)

Datamuse returns multi-word results, which are the funniest thing it produces, and v1's
`max=8` cutoff plus lack of ranking meant they were usually crowded out by surnames.

Verified live:

```
quota       -> "quite a"     (frequency 22)
stakeholder -> "take hold"
deadline    -> "dead on"
model       -> "made dull", "made ill"
pipeline    -> "pipe in", "pile on"
```

"made dull" for "model" came from `rel_cns`, an endpoint v1 never called.

**Fix**: added `rel_cns`, raised `max` to 25 before filtering, and gave multi-word hits their
own promoted section.

---

## D4. Compound splits were documented but not tooled (severity: medium)

`SKILL.md` listed `sp=*WORD*` under API URLs, and the taxonomy ranks compound splits as the
second-strongest mechanism at 18% of top posts. The probe never issued that query, so using it
required the model to hand-run curl, which the OUTPUT FIREWALL discourages.

**Fix**: added the query and a COMPOUND EMBEDDINGS section.

---

## D5. The seed-joke source was mostly empty (severity: low)

icanhazdadjoke was called on every run and is named in the skill as a provenance source.
Measured hit rate:

```
coffee     total=2
marketing  total=0
ai         total=0
consultant total=0
pipeline   total=0
```

One network call per run, returning "(none)" for the large majority of topics, while the skill
text treats it as a real input.

**Fix**: made it opt-in behind `--seeds`, off by default, and set a proper User-Agent. Provenance
language now points at probe output rather than seeds.

---

## D6. No handling for Datamuse being unreachable (severity: low)

v1 caught exceptions per request and returned `None`, then printed empty sections. A total
outage looked identical to a topic with no collisions, and `SKILL.md` has a specific fallback
behaviour for "Datamuse down" that could never trigger because nothing told the model it was down.

**Fix**: the probe now detects that no handle returned data and prints an explicit
`DATAMUSE UNREACHABLE` line, exiting 2.

---

## Performance

v2 issues five queries per handle instead of two or three, run concurrently.
Measured: eight handles, forty requests, **2.4 seconds** wall clock. v1 with the same handle
count was roughly 0.5 seconds. The extra two seconds buys mechanism 1, which is the whole game.
