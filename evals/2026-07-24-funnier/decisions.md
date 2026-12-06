# Implementation Notes: Punderstruck v2

## Design Decisions

1. **Fix the tool before the prose.** The skill text already said the right thing ("polysemy,
   ALWAYS TRY FIRST"); the probe simply never fetched word senses. Rewriting instructions to
   demand harder what the tool could not supply would have changed nothing. The probe now prints
   sections in mechanism order so the instruction and the data agree.

2. **A frequency floor rather than a bigger blocklist.** Filtering by corpus frequency plus the
   proper-noun tag removes the whole class of junk (surnames, respellings, dictionary
   curiosities) instead of naming instances. Threshold 0.45 per million, tunable via `--min-freq`.

3. **The Predictability Veto instead of a longer "overused" list.** The v1 list had seven entries
   (lettuce, thyme, dough...) and caught none of the actual failures, because every topic has its
   own clichés. Asking the model to name and ban the five obvious puns *before* the probe runs
   generalises to any topic. This is the Third-Association Rule made checkable.

4. **Freshness as a sixth scoring criterion with veto power.** The structural reason clichés
   survived is that the old rubric could not see them: "arrested for battery" scores near-perfect
   on activation, groan, brevity and funny. A novelty axis was the missing dimension, not a
   stricter threshold on the existing ones. Rubric moved 5 criteria/25 (min 17) to 6/30 (min 21).

5. **Specificity Pass and a runner-up cap.** Two cheap craft wins. Named subjects buy a laugh
   before the pun lands; capping runners-up at two stops a strong answer being dragged down by
   its weakest line.

6. **Double Reading Test.** `comedy-theory.md` already cited the EMNLP 2025 finding that models
   pattern-match pun *shape* without verifying a second reading exists, and the pipeline had no
   step that checked it. Now it does.

## Deviations

- **Did not weaken the OUTPUT FIREWALL.** Recall surfaced a correction from 2026-02-11 ("why are
  you still outputting the reasoning trace"). The new internal steps add work behind the
  firewall, none in front of it.
- **Did not touch bonus-modes.md or comedy-theory.md.** The rubric change left them unaffected;
  verified by review rather than assumed.
- **Did not push.** The repo is public (`github.com/alexgreensh/punderstruck`), so publishing is
  a gated action. Changes are local and uncommitted, awaiting Alex's call.

## Tradeoffs

- **Probe latency 0.5s -> 2.4s.** Five queries per handle instead of two, run concurrently. The
  extra two seconds buys mechanism 1, which was previously unreachable. Worth it.
- **Seeds off by default** changes documented behaviour. Measured hit rate was 0 of 5 topics
  besides coffee, so the call is to stop pretending it is an input. `--seeds` restores it and
  `--skip-seeds` still parses, so nothing breaks.
- **SKILL.md grew 164 -> 201 lines.** Against the previous eval's advice to hold size roughly
  steady. The additions are the veto, the rubric, and the serve rules, all load-bearing. Detail
  went into `pipeline-detailed.md` where progressive disclosure keeps it out of the hot path.
- **Compound embeddings skipped for handles under four characters.** Found by the correctness
  review: "ai" matched "sustain". Losing short-handle compounds is cheaper than serving noise.

## Open Questions

1. **Does the gain hold on a stronger engine?** Tested only on `gemini-3.1-pro`. A frontier model
   might already avoid clichés, which would shrink the delta; a weaker one might need the veto
   even more.
2. **Is the Double Reading Test earning its place?** The "works" rate was 98% in both arms, so
   this eval gives it no support. Keep for now (it is free at runtime), revisit with a harder set.
3. **The other five modes are untested end to end.** Roast, compose, remix, translate and dad joke
   inherit the upgraded pipeline and probe, and the probe material for roast topics is visibly
   better ("deck" as slides / to punch, "scope" as remit / colonoscopy, "crown" as dental / police
   slang), but no A/B was run on them.
4. **Freshness is self-assessed at runtime.** The model scoring its own novelty is exactly the
   weakness this eval was built to expose in the old rubric. The Banned Five mitigates it by
   forcing the clichés to be named up front, but a genuine external novelty check (a search, a
   corpus) would be stronger.
