# Worked Examples: Full Pipeline Walkthroughs

> Created by Alex Greenshpun (linkedin.com/in/alexgreensh)
> License: PolyForm Noncommercial 1.0.0. See LICENSE file in skill root.

**Purpose**: These walkthroughs show the INTERNAL pipeline process (the Punderstruck pipeline) for calibration. Steps 1-6 happen silently. Only Step 7 produces visible output.

**When loaded at runtime (fallback)**: Use the "CORRECT OUTPUT" sections as your delivery template. NEVER reproduce internal analysis in your response.

---

## Contents
- Example 1: standard pun (coffee)
- Example 2: dad joke (bears)
- Example 3: roast (software engineers)
- Example 4: remix (philosophy)

## Example 1: `/punderstruck coffee` (Standard Pun)

### Steps 1-6: INTERNAL PIPELINE (never shown to user)

**Step 1: Topic Deconstruction**
- Topic: Coffee
- Tier 1 Handles: brew, bean, grind, espresso, filter, roast
- Tier 2 Handles: cupping, extraction, tamp, crema
- Third-Association Rule: Discard "tired" and "caffeine".
- **Banned Five (Predictability Veto)**: depresso, "a latte", grounds for divorce, "brewtiful",
  espresso-yourself. All real puns. All already on a mug. Banned before the probe ran.

**Step 2: The Connector Search**
- Probe POLYSEMY block yields `drip` (coffee brewed by dripping / slang for great style) and
  `extraction` (pulling an espresso shot / getting a soldier out of hostile territory).
- `mug` (cup / to rob) is also there, and it is a trap: "report a mugging" is on a mug. The
  Cover-Up Test kills it: hide the last word of "a coffee cup walked into a police station to
  report a..." and everyone says "mugging".
- Winner: `drip` (widest gap that everyone under 70 owns: a kitchen appliance -> street style).

**Step 3: Map the Two Stories**
- 1st Story (Target Assumption): an old man's sad, ancient coffee maker.
- 2nd Story (Reinterpretation): the old man is secretly the most stylish person in the room.

**Step 4: Drafting**
- Punchline First: "the man has incredible drip."
- Setup Backward: name a specific grandpa and a specific, unglamorous machine.
- Check: "drip" does not appear in the setup (Golden Rule preserved).

**Step 5: Refinement & Tightening**
- Draft: "Grandpa Walter still uses the Mr. Coffee he bought in 1987. Honestly, the man has
  incredible drip." 17 words, ends on the pun word. Lint: clean.

**Step 6: Critique**
- Activation 4, Surprise 4, Groan 4, Brevity 4, Funny 4, Freshness 4. 24/30.
- Runner-up: the ex-Marine barista (`extraction`), 22/30. "A depresso" was drafted and killed
  by the Freshness veto (1/5, it is on the Banned Five).

### Step 7: CORRECT OUTPUT (what the user actually sees)

```
Grandpa Walter still uses the Mr. Coffee he bought in 1987. Honestly, the man has incredible drip.

Also in the running:
My barista Theo did two tours with the Marines. He still calls every espresso shot an extraction.

Fresh pot's on if you want another round.
```

*Note the two upgrades over a flat version: "the 14th precinct at two in the morning" is the
Specificity Pass doing free work, and the runner-up list is one line long because padding it
would have meant serving a banned pun.*

---

## Example 2: `dad joke about bears` (Dad Joke Mode)

### Steps 1-6: INTERNAL PIPELINE (never shown to user)

**Banned five (from the topic alone):** "bear with me", "unbearable", "grizzly" as grisly, "bear
necessities", "beary". Every one of these is on a t-shirt.

**Syllable breakdown:** "hibernate" (hi-ber-nate) splits into "Hi, Bear-Nate". It came from the insider
handle list (what bears actually do all winter), and it is in nobody's top five.

**Two stories:** 1st, a bear greeting a friend. 2nd, the seasonal sleep everyone knows.

**Drafting:** punchline first ("Hi, Bear-Nate!"), then a contrived setup that names Nate early,
because a dad-joke setup is built to telegraph. That is why the Cover-Up Test runs on the topic,
not the setup, for dad jokes: "hibernate" is not what a stranger guesses from "bears".

**Critique:** Activation 5, Surprise 3, Groan 5, Brevity 4, Funny 4, Freshness 4. 25/30.

**Rejected on the way:** "What do you call a bear with no teeth? A gummy bear." Clean, scores
high on everything except Freshness, which is 1. It is the most famous bear joke there is.

### Step 7: CORRECT OUTPUT (what the user actually sees)

```
What does a grizzly say in October when his roommate Nate finally gets home?

...Hi, Bear-Nate!

He'll be in his room until March. Want another eye-roll?
```

---

## Example 3: `/punderstruck --roast software engineers`

### Heat Level Selection (pre-pipeline interaction)
User picks: **Dark Roast** (Sharp and unapologetic)

### Steps 1-6: INTERNAL PIPELINE (never shown to user)

**Step 1: Topic Deconstruction (Association Technique)**
- Target: Software Engineers.
- Normal traits: Writing code, debugging, using GitHub, Agile sprints.
- Unflattering associations: No social skills, god complex, single, terrible posture.

**Step 2: The Connector Search**
- "Pull request" (a code review vs having any romantic pull at all). "Commit" was on the table and rejected: "commitment issues" is the banned construction for this topic.
- "Sprint" (Agile sprint vs running away from women).
- "Bugs" (Code errors vs personality flaws).

**Step 3 & 4: Drafting the Monologue Arc**
- *Opener:* Address them directly. "So you're a software engineer."
- *Build (Association 1):* "You spend 80 hours a week staring at a screen trying to fix 'bugs,' completely ignoring the fact that your entire personality is a fatal error."
- *Build (Association 2):* "You love Agile because it's the only time you get to 'sprint' without getting winded."
- *Mic Drop (Connector: Pull request):* "But hey, you're great at GitHub. It's the only place anyone has ever approved your pull request."

### Step 7: CORRECT OUTPUT (what the user actually sees)

```
So you're a software engineer. You spend 80 hours a week staring at a screen trying to fix "bugs," completely ignoring the fact that your entire personality is a fatal error.

You love Agile because it's the only time you get to "sprint" without getting winded. You argue about tabs versus spaces, but let's be honest, you don't have the social skills to occupy either.

But hey, you're great at GitHub. It's the only place anyone has ever approved your pull request.
```

*Note: No sign-off for roasts. The mic drop IS the closer.*

---

## Example 4: `/punderstruck --remix about philosophy` (Remix Mode)

Remix was the weakest mode in the 2026-03-28 eval: it kept defaulting to the most famous
possible reframe without actually changing any words. This example exists to fix that.

### Steps 1-6: INTERNAL PIPELINE (never shown to user)

**Step 1: Banned Five (Predictability Veto)**
- "I think, therefore I am" returned verbatim with a shrug. Banned: that is a reframe, not a remix.
- "To be or not to be" with "be" swapped for "bee". Banned, it is on a greetings card.
- Schrodinger's cat, the trolley problem, "God is dead" with a lowercase joke. All banned.

**Step 2: The Connector Search**
- Handles probed: philosophy, think, exist, mind, truth.
- SOUND-ALIKES block returns `exist -> exit (11)`. One phoneme apart, both words extremely
  common, and the meanings sit in different worlds: being, versus leaving the building.
- Provenance: that exact line of probe output. Not memory.

**Step 3: Map the Two Stories**
- 1st Story: Descartes proving his own existence, the most quoted line in Western philosophy.
- 2nd Story: Descartes using the same reasoning to justify leaving.

**Step 4: Drafting**
- The swap does all the work, so the original scaffolding stays and one word moves.
- The pun word lands on the final syllable, where it belongs.

**Step 6: Critique**
- Effortless Activation 5, Surprising 4, Groan 4, Brevity 5, Funny 4, Freshness 4. Total 26/30.
- Compare to the eval's old first draft, "AI think, therefore AI am", which scored 16/30 and was
  correctly rejected: it changed no words, so it was never a remix at all.

### Step 7: CORRECT OUTPUT (what the user actually sees)

```
I think, therefore I exit.

One more that was fighting for the spot:
The unexamined life is not worth living. The over-examined one is not worth attending.

Descartes would have hated this. He'd have left.
```

*The rule this demonstrates: a remix must move at least one word. If the original survives
intact, you wrote a caption, not a joke.*
