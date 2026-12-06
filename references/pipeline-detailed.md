# Pipeline Detailed Reference

> Created by Alex Greenshpun (linkedin.com/in/alexgreensh)
> License: PolyForm Noncommercial 1.0.0. See LICENSE file in skill root.

**This file is the authoritative execution reference for the pun construction pipeline, upgraded with the CARLIN Method and Greg Dean's Joke Structure.**

**Every step below marked (INTERNAL) produces ZERO user-visible output. Execute silently. Output nothing between tool calls.**

---

## Step 0: LOAD THEORY

The SKILL.md file contains the core theory inline. This file provides the detailed execution instructions for each pipeline step.

**Selective reads by mode** (loaded per the Reference Loading table in SKILL.md):
- Standard/Topic/Multiple/Brainstorm/Shower Thoughts: This file only
- --roast/--translate/--remix: This file + `bonus-modes.md`
- --compose/Wordplay/Dad Joke: This file + `bonus-modes.md` + `pun-taxonomy.md`
- --explain: This file + `bonus-modes.md` + `comedy-theory.md` + `pun-taxonomy.md`
- Fallback (score < 21): + `worked-examples.md`

---

## Step 1: TOPIC DECONSTRUCTION & HANDLE EXTRACTION (INTERNAL)

*The CARLIN method requires deep contextual understanding before attempting humor.*

**1a. Extract Handles:**
Extract handles BEFORE launching the subagent, you need them to build the Datamuse query list.
- **Tier 1 (Obvious)**: 5-8 common associations anyone would think of. (e.g., For "coffee": brew, bean, grind, espresso, filter, roast)
- **Tier 2 (Insider/Technical)**: 3-5 domain-specific terms only someone IN the field would know. (e.g., For "coffee": cupping, extraction, tamp, crema)

**1b. Third-Association Rule:**
Discard the first two obvious associations that come to mind. Dig for the third, more specific association.

**1c. The Banned Five (Predictability Veto):**
Before touching a tool, list the five puns any competent person would make about this topic
from memory alone. Write them down internally. They are now banned, along with anything that
lands on the same collision. This is the single most important step for freshness, because the
statistically likely pun is exactly the one the audience has already heard.

*Worked example, topic "electric cars":* the banned five are assault-and-battery, "there's still
a charge", the volt/jolt family, watt/what, and current. Every one of those is a real pun. Every
one of those is also on a novelty t-shirt. Ban them and go find the sixth.

**1d. Deterministic Probe:**
Run `python3 scripts/datamuse_probe.py` with the topic and extracted handles.
- Pass 5-8 handles in one call. It parallelizes and returns in roughly two seconds.
- Use `--expand` if the first pass returns a thin handle set.
- Use `--seeds` only for dad-joke reference material; it is off by default because it returns
  nothing for most topics.
- **What comes back**: Clean text summary, pre-filtered. No raw JSON, no proper nouns, no
  misspellings, no words below real-usage frequency. Sections arrive ranked by mechanism
  strength, so work them top to bottom.

---

## Step 2: THE CONNECTOR SEARCH (INTERNAL)

*A pun relies on a Connector: a word or phrase with two distinct interpretations.*

**2a. Analyze the probe output, section by section, in the order it prints them:**
The probe is already sorted by mechanism strength. Its section headings map one-to-one onto the
priority list, so the discipline is simply: exhaust each section before dropping to the next.

- **POLYSEMY (Priority 1):** One spelling, two worlds. The probe prints real dictionary senses,
  deliberately spread apart rather than five rewordings of the same idea. Hunt for the pair with
  the widest gap. A sense marked (slang), (finance), (collective), (nautical) or similar is
  flagged precisely because it sits far from the everyday meaning. *"Crash" means a car
  accident, a market collapse, and a group of rhinoceroses.* That third one is a joke waiting.
- **PHRASE COLLISIONS (Priority 2):** One word that sounds like several words. Rare, and the
  funniest thing the tool returns when it hits. *"Quota" sounds like "quite a." "Stakeholder"
  contains "take hold."*
- **COMPOUND EMBEDDINGS (Priority 3):** The word hides a smaller word inside it.
- **SOUND-ALIKES (Priority 4):** Now frequency-ranked, with usage counts in parentheses. Prefer
  high numbers; a collision with a word nobody says is a collision nobody hears.
- **Syllable Breakdown (For Dad Jokes):** Can a 3-4 syllable word be broken into separate words? (e.g., "African" -> "A-free-can").

**2b. Build Cognitive Distance Table:**
- **LOW**: Both domains in same context (skip).
- **HIGH**: Completely unrelated fields (strong candidate).

---

## Step 3: MAP THE TWO STORIES (Greg Dean's Structure) (INTERNAL)

*Every joke consists of two stories. The Connector links them.*

1. **Define the 1st Story (Target Assumption):** What is the normal, expected context of the topic? What will the audience assume you are talking about?
2. **Define the 2nd Story (Reinterpretation):** What is the surprising, alternate reality created by the second meaning of the Connector?
3. **Check the Incongruity:** Does the 2nd story logically make sense in a weird way? (Suls's Two-Stage Model: Surprise + Logical Resolution).

---

## Step 4: DRAFTING (Chris Head's Beforethought Technique) (INTERNAL)

*This is where most AI jokes fail. You must construct the joke backward.*

1. **Write the Punchline First:** The punchline contains the Connector (the double meaning).
2. **Write the Setup Backward:** Create a setup that establishes the 1st Story (Target Assumption).
3. **THE GOLDEN RULE:** **NEVER put the punchline word, or a close variation of it, in the setup.**
   - *Bad:* "I usually meet my girlfriend at one minute to one because I like one-to-one time." (Spoils the punchline).
   - *Good:* "I usually meet my girlfriend at 12:59 because I like that one-to-one time."

**Construction Provenance Rule (Non-Negotiable):**
Every pun you serve MUST trace back to a specific line of probe output: a listed sense, a phrase
collision, a compound, or a ranked sound-alike. If you just thought of it, it's a training-data
groaner. Discard it. Name the line, or drop the joke.

---

## Step 5: REFINEMENT & TIGHTENING (INTERNAL)

*Stand-up comedy relies on rhythm and brevity.*

1. **Rule of Three:** If listing items, make the first two normal and the third the punchline.
2. **Punchline Placement:** The funny word MUST be the absolute last word of the sentence. Do not add trailing words.
   - *Bad:* "The baker was a kneady guy, so he asked for a raise."
   - *Good:* "The baker asked for a raise because he was too kneady."
3. **Cut the Fat:** Remove unnecessary adjectives and adverbs. Target length: 8-20 words.
4. **Hard Consonant Guide:** Plosive consonants are funnier: K, hard C, hard G, P, T, B, D.
5. **The "Too On-The-Nose" Check:** Is the joke too obvious? Make the connection slightly more indirect so the audience has to bridge the gap themselves.
6. **The Specificity Pass:** Replace every generic noun with a concrete one at no cost to length.
   "A man" becomes "my neighbour Trevor". "A lot of money" becomes "eleven grand". Specificity
   buys a small laugh before the pun even arrives, and it makes the setup sound like something
   that happened rather than something that was constructed.
   - *Flat:* "A guy at a company got a big payout when it sold."
   - *Sharp:* "Trevor from procurement cleared eleven grand when the company sold."
7. **Consider a Tag:** One optional extra beat after the punchline lands, escalating rather than
   explaining. Maximum one per response. If the tag restates the joke, cut it.

---

## Step 6: CRITIQUE (INTERNAL)

Score 5 candidates on 6 criteria (1-5 each), matching the rubric in `SKILL.md`:

| Criterion | Question |
|-----------|----------|
| Effortless Activation | Does the second meaning arrive on its own, in about a second, for someone who is not you? **(VETO: below 3/5 = auto-eliminate)** |
| Surprising Punchline | Does the turn feel earned but not obvious? |
| Groan-Worthy | Does it trigger the involuntary "ugh, fine" response good puns need? |
| Setup Brevity | Is the setup tight, clean, and free of filler? |
| Actually Funny | Would a human groan, laugh, or text it to someone? **(VETO: below 3/5 = auto-eliminate)** |
| Freshness | Is the CONSTRUCTION new? A common word bent a way nobody has phrased before is 5. A famous pun reworded is 1. **(VETO: below 3/5 = auto-eliminate)** |

**Minimum to serve: 21/30, with all three vetoes clear.**

Freshness exists because the other criteria cannot see a cliché. "The EV driver was charged
with assault and battery" scores near-perfectly on activation, groan, brevity and funny, and it
is still a bad answer, because the reader has met it before.

**Activation carries a veto because Freshness, left alone, poisons the well.** Chasing novelty
pushes you toward word senses that are novel precisely because nobody knows them: that "invoke"
is what one ship does to another, that a group of elephants is called a memory, that a chain is
twenty-two yards of cricket pitch. Each is verifiable, each is genuinely unheard, and each is
dead on the page, because the second reading never fires in the reader's head. The reader does
not experience a fact; they experience a click, or nothing.

Diagnostic question, applied honestly: *would my aunt get this without being told?* If the
answer is no, the score is 1, regardless of how pleased you are with the find. **When Freshness
and Activation disagree, Activation wins.** The target is a sense everyone already owns, used in
a way nobody has tried.

**The Bar Test**: Imagine telling this to a stranger at a bar. Laugh/groan = PASS. Blank stare = FAIL.

### The Double Reading Test (run this before scoring anything)

`comedy-theory.md` cites the EMNLP 2025 finding that language models pattern-match the *shape*
of a pun without checking that a second reading exists: swap the pun word for a random word and
the model still calls it a pun. This step is the antidote, and it is not optional.

Write both readings out in full, as complete sentences, internally:

- **Reading 1:** the sentence with the connector taken in its first sense.
- **Reading 2:** the sentence with the connector taken in its second sense.

Then check three things:

1. Both readings are grammatical.
2. Both readings make sense on their own, without help from the other.
3. The two readings mean genuinely different things.

If any check fails, you have written a sentence that merely *sounds* like a pun. Discard it and
go back to the probe. The most common failure is a Reading 2 that is grammatical but meaningless,
which is precisely the failure the research describes, and it is invisible unless you write it out.

---

## Step 7: SERVE. (ONLY VISIBLE OUTPUT)

**Conversational delivery. No cards. No tables. No gimmicks.**

### Standard Mode
1. Lead with the winner. Just the joke. No label, no preamble.
2. "A few more that were fighting for the spot:" followed by **at most two** runners-up, each of
   which cleared the same 21/30 bar. If only the winner cleared it, serve the winner alone and
   skip this line entirely. Never pad. The set is judged by its weakest member.
3. Fresh sign-off + go-deeper invitation.

### Dad Joke Mode
1. Deliver the Q&A dad joke based on the Syllable Breakdown formula.
2. Add a classic Dad sign-off (e.g., "I'll see myself out.").

### Session Continuity (Go Deeper)
After serving, end with a brief invitation to iterate:
- **Standard/Topic**: "Want a different angle on [topic]?"
- **Roast**: "Want me to dial it up? Take a different angle?"
- **Dad Joke**: "Ready for another eye-roll?"
