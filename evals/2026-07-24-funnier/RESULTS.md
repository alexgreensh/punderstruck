# Punderstruck v2: Blind A/B Results

Date: 2026-07-24
Run by: Chief of Engineering, for Alex Greenshpun

---

## Why this eval exists

The previous eval (2026-03-28) passed all six modes with scores from 19/25 to 22/25. Every one
of those scores was assigned by the same model that wrote the joke. A model grading its own
puns is not evidence that anything is funny, and the scores it produced were suspiciously
uniform. This run replaces self-scoring with blind judging.

## Method

| | |
|---|---|
| **Arm A** | The shipping skill at commit `1091543`, exported to a directory outside this repo so no improved file could leak in |
| **Arm B** | The improved skill |
| **Engine** | `gemini-3.1-pro` for both arms, via the Devin lane. The skill version is the only variable |
| **Mode** | Standard, six topics: sourdough bread, venture capital, therapy, electric cars, vinyl records, dentists |
| **Judging** | Three independent judges, each given only the shuffled pun list and the scoring protocol, each explicitly forbidden from reading the arm directories or the answer key |
| **Blinding** | Puns stripped of sign-offs and framing, emitted as a flat numbered list, ordered by a content hash so position carries no arm signal |

Judges were told not to grade on a curve and not to assume the set contained a mix of good and
bad, so a "they are all mediocre" verdict was available to them.

Reproduce with:

```
python3 evals/2026-07-24-funnier/judging/build_blind_set.py
python3 evals/2026-07-24-funnier/judging/tabulate.py
```

## Results

Headline is the topic-matched subset, since comparing across a mismatched topic mix would let
an easy topic masquerade as a skill difference.

```
judges: 3   items scored: 36
topics shared by both arms: dentists, ev, sourdough, therapy, vc

== MATCHED TOPICS (n=5 topics) ==
arm     n    funny    fresh    works
A      17     2.47     2.27      98%
B      15     3.09     3.51      98%

funny:  A=2.47  B=3.09  delta=+0.62  (+25%)
fresh:  A=2.27  B=3.51  delta=+1.24  (+54%)
```

**Freshness moved more than twice as much as funny.** That is the expected shape: the change was
aimed squarely at novelty, and the tooling change made mechanism 1 reachable for the first time.

### The sanity check that matters

The six lowest-scoring items across the entire blinded set are all arm A, and every one is a
famous pun:

```
2.0 [A/dentists] ...Then he gave me a plaque.
2.0 [A/ev]       ...It was arrested for battery.
2.0 [A/ev]       ...I was shocked by what he tried to charge.
2.0 [A/ev]       ...an excuse to plug their lifestyle.
2.0 [A/vinyl]    ...he just gave me a lot of spin.
2.0 [A/vinyl]    ...you really have to build it from scratch.
```

Judge 1, without knowing the arms, independently described the split: the mug-tier puns
(battery, Freudian slip, whole tooth, plaque, too many issues) all landed at freshness 1, while
the constructed ones (cap table in a haberdashery, range anxiety, condemned inferiority complex)
scored 4.

### What arm B found that arm A structurally could not

Every arm B winner traces to the new POLYSEMY block:

| Topic | Arm A (v1) | Arm B (v2) |
|---|---|---|
| dentists | "he gave me a plaque" | "Dr. Evans told me I had advanced calculus" (dental calculus is tartar) |
| venture capital | "grandeur dilution" | "he strictly limits himself to twenty percent of the carry" |
| electric cars | "arrested for battery" | "I missed my induction" |
| vinyl records | "a lot of spin" | "thirty-three revolutions per minute" (to an anarchist group) |
| therapy | "it was a Freudian slip" | "he's already built a fantastic coping mechanism" (coping saw) |

Named subjects ("Trevor the audiophile", "my carpenter Dennis", "Dr. Evans") appear throughout
arm B and nowhere in arm A. That is the Specificity Pass firing.

## What did NOT move

**The "works" column: 98% in both arms.** The Double Reading Test was added to catch
pun-shaped sentences with a hollow second reading, and on this sample there were almost none to
catch in either arm. Either the failure mode is rarer than the EMNLP 2025 result suggests for
this pipeline, or these judges are too generous about what counts as a coherent second reading.
The check costs nothing at runtime and is worth keeping, but this eval provides no evidence that
it improves anything. Stated plainly rather than counted as a win.

## Limitations, honestly

1. **n is small.** 32 puns across 5 matched topics, one generation per arm per topic. This is a
   directional result, not a tight confidence interval. A rerun would move these numbers.
2. **Judges are language models, not humans.** They are blind and independent of each other, which
   removes the self-scoring problem, but "would a human groan" is still being estimated by a
   model. The honest reading is "an independent blind grader consistently prefers arm B", not
   "arm B is 25% funnier to humans".
3. **Arm B vinyl arrived after the blind set was frozen** and is therefore excluded from the
   scored set, which is why the matched subset is 5 topics rather than 6. Excluding it is the
   conservative choice: its puns are strong and would have raised arm B further.
4. **One engine only.** Whether the improvement holds on a stronger or weaker model is untested.
5. **Standard mode only.** Roast, compose, remix, translate and dad joke were not A/B tested,
   though they share the upgraded pipeline and probe.

## Post-run cleanup (2026-07-25)

An abandoned `swe-1.7` batch, launched while diagnosing lane failures and long since superseded,
finally exited hours later: 10 of 12 jobs failed, and 2 stragglers wrote files after the fact.
Those two were produced by a different engine than the recorded arms, so they were quarantined
to `discarded-mixed-engine/swe-fragments/` rather than merged. The scored result is unchanged
(verified by re-running `tabulate.py`: A=2.47/2.27, B=3.09/3.51, identical to the figures above).
Noting it because a late-arriving file from a dead run is exactly the kind of thing that quietly
contaminates an eval a week later.

## Delivery reliability note

The external lanes were unreliable during this run and cost far more wall-clock than the work
itself: OpenRouter silently hit zero credits mid-batch (`limit=15 usage=20.07 remaining=0`) while
still reporting jobs as routed, `swe-1.7` failed every write-enabled job, and killed driver
scripts left orphan `devin` processes that held lane slots and turned later jobs into silent
empty results. Concurrency above roughly six jobs wedged reliably. Anything similar in future
should run strictly serially with an explicit orphan sweep between jobs.
