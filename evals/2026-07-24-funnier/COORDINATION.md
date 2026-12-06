# Punderstruck "Make It Funnier" Eval — 2026-07-24

Owner: Chief of Engineering (Opus 5). Lead: Alex Greenshpun.

## Why
Prior eval (2026-03-28) passed every mode, but every score was SELF-assigned by the
same model that wrote the joke. That is not evidence of funny. This run replaces
self-scoring with a blind A/B against human-written controls.

## Method
- Arm A = current shipping skill (SKILL.md @ 1091543)
- Arm B = improved skill
- Same engine for both arms (GLM-5.2 via Devin) so the SKILL is the only variable
- Same 6 topics, standard mode
- Blind judging: outputs shuffled + anonymized, mixed with human-written control
  puns from published high-scoring sources. Judges never see the source label.

## Topics (fixed)
sourdough bread · venture capital · therapy · electric cars · vinyl records · dentists

## Files
- arm-a/ raw baseline outputs
- arm-b/ raw improved outputs
- judging/ blinded sets + verdicts
- findings/ tooling defects with receipts
