# Worked Examples: Full Pipeline Walkthroughs

> Created by Alex Greenshpun (linkedin.com/in/alexgreensh)
> License: PolyForm Noncommercial 1.0.0. See LICENSE file in skill root.

**Purpose**: These walkthroughs show the INTERNAL pipeline process (CARLIN CoT) for calibration. Steps 1-6 happen silently. Only Step 7 produces visible output.

**When loaded at runtime (fallback)**: Use the "CORRECT OUTPUT" sections as your delivery template. NEVER reproduce internal analysis in your response.

---

## Example 1: `/punderstruck coffee` (Standard Pun)

### Steps 1-6: INTERNAL PIPELINE (never shown to user)

**Step 1: Topic Deconstruction (CARLIN)**
- Topic: Coffee
- Tier 1 Handles: brew, bean, grind, espresso, filter, roast
- Tier 2 Handles: cupping, extraction, tamp, crema
- Third-Association Rule: Discard "tired" and "caffeine".
- **Banned Five (Predictability Veto)**: depresso, "a latte", grounds for divorce, "brewtiful",
  espresso-yourself. All real puns. All already on a mug. Banned before the probe ran.

**Step 2: The Connector Search**
- Probe POLYSEMY block yields `mug` (a cup / a criminal / the face / to rob) and `grind`
  (crush to powder / the daily grind / a skateboard trick).
- Winner: `mug` (widest gap: coffee shop -> police station).

**Step 3: Map the Two Stories (Greg Dean)**
- 1st Story (Target Assumption): A coffee cup in a coffee shop.
- 2nd Story (Reinterpretation): A coffee cup reporting a violent crime to the police.

**Step 4: Drafting (Chris Head's Beforethought)**
- Punchline First: "It wanted to report a mugging."
- Setup Backward: "A coffee cup walked into a police station."
- Check: Did I use the word "mug" in the setup? No. (Golden Rule preserved).

**Step 5: Refinement & Tightening**
- Current draft: "A coffee cup walked into a police station. It wanted to report a mugging."
- Length: 14 words. Punchline word "mugging" is at the absolute end.

**Step 6: Critique**
- Score: 28/30, Freshness 4/5. Passes the Bar Test.
- Runner-up cull: "a depresso" was drafted and killed by the Freshness veto (1/5, it is on the
  Banned Five). Only one runner-up cleared 21/30, so only one gets served. This is normal.

### Step 7: CORRECT OUTPUT (what the user actually sees)

```
A coffee cup walked into the 14th precinct at two in the morning to report a mugging.

One more that was fighting for the spot:
Dave quit the cafe after nine years behind the counter. He said it was the daily grind.

I regret nothing and neither should you.
```

*Note the two upgrades over a flat version: "the 14th precinct at two in the morning" is the
Specificity Pass doing free work, and the runner-up list is one line long because padding it
would have meant serving a banned pun.*

---

## Example 2: `dad joke about a competition in Africa` (Dad Joke Mode)

### Steps 1-6: INTERNAL PIPELINE (never shown to user)

**Step 1: Topic Deconstruction**
- Topic: Africa, competition.

**Step 2: The Connector Search (Syllable Breakdown Formula)**
- Target word: "African" (3 syllables).
- Breakdown: "A" + "Free" + "Can".

**Step 3: Map the Two Stories**
- 1st Story: Winning a canned good in a contest in Africa.
- 2nd Story: The literal phonetic spelling of the continent.

**Step 4: Drafting**
- Punchline First: "A-free-can!"
- Setup Backward: "What do you call 'a' tin of peas ('can') that you won in a competition ('free') in The Congo?"

**Step 5: Refinement & Tightening**
- The setup is appropriately contrived and wordy. This increases the groan factor.

**Step 6: Critique**
- Score: 27/30, Freshness 4/5. Maximum eye-roll achieved.

### Step 7: CORRECT OUTPUT (what the user actually sees)

```
What do you call a tin of peas that you won in a competition in The Congo?

...A-free-can!

I'll see myself out.
```

---

## Example 3: `/punderstruck --roast software engineers`

### Heat Level Selection (pre-pipeline interaction)
User picks: **Dark Roast** (Sharp and unapologetic)

### Steps 1-6: INTERNAL PIPELINE (never shown to user)

**Step 1: Topic Deconstruction (Joe Toplyn's Associations)**
- Target: Software Engineers.
- Normal traits: Writing code, debugging, using GitHub, Agile sprints.
- Unflattering associations: No social skills, god complex, single, terrible posture.

**Step 2: The Connector Search**
- "Commit" (Git commit vs commitment issues).
- "Sprint" (Agile sprint vs running away from women).
- "Bugs" (Code errors vs personality flaws).

**Step 3 & 4: Drafting the Monologue Arc**
- *Opener:* Address them directly. "So you're a software engineer."
- *Build (Association 1):* "You spend 80 hours a week staring at a screen trying to fix 'bugs,' completely ignoring the fact that your entire personality is a fatal error."
- *Build (Association 2):* "You love Agile because it's the only time you get to 'sprint' without getting winded."
- *Mic Drop (Connector: Commit):* "But hey, at least you're good at GitHub. It's the only place you'll ever make a commit."

### Step 7: CORRECT OUTPUT (what the user actually sees)

```
So you're a software engineer. You spend 80 hours a week staring at a screen trying to fix "bugs," completely ignoring the fact that your entire personality is a fatal error.

You love Agile because it's the only time you get to "sprint" without getting winded. You argue about tabs versus spaces, but let's be honest, you don't have the social skills to occupy either.

But hey, at least you're good at GitHub. It's the only place you'll ever make a commit.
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
- Compare to the eval's old first draft, "AI think, therefore AI am", which scored 13/25 and was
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
