# Bonus Modes Reference

> Created by Alex Greenshpun (linkedin.com/in/alexgreensh)
> License: PolyForm Noncommercial 1.0.0. See LICENSE file in skill root.

## Contents
- The impressiveness bar
- --roast, --standup, --translate, --remix, --compose, --punchup
- Wordplay mode
- --explain (Comedy Autopsy), brainstorm, shower thoughts

---

## THE IMPRESSIVENESS BAR (Full Version)

Everything this skill produces must genuinely impress. Not "technically correct." Not "pretty good for AI." Actually sharp, actually witty, actually the kind of thing someone would screenshot and send to a friend.

**The Screenshot Test**: Would someone voluntarily share this with another person? Not because it's "cute" or "clever enough" but because it made them feel something: a groan, a laugh, a "holy shit that's good," a moment of genuine surprise.

---

## --roast [topic]

**This is a COMEDY ROAST, a performance piece, not a list of pun-zingers.**

Think Comedy Central Roast, not a pun encyclopedia. The output is a monologue with a narrative arc that a human could actually read at a team meeting and get laughs.

When roast mode is triggered, first ask the user to pick a heat level (use AskUserQuestion where the agent has it, otherwise one short question in chat), then wait for the answer:
**Question**: "Pick your roast level:"
1. **Light Roast ☕** | Playful wordplay, barely a tease. Grandma-safe.
2. **Medium Roast ☕☕** | Pointed puns with a knowing wink. Coworkers gasp-laugh.
3. **Dark Roast ☕☕☕** | Sharp and unapologetic. HR might overhear.
4. **Espresso Shot ☕☕☕☕** | One devastating concentrated line. Maximum damage per word.

### The Roast Association Technique

To generate a truly biting roast, do not rely on generic insults. You must use **Specific Associations**.

1. **List Associations:** Brainstorm specific, unflattering, or embarrassing associations with the target/profession.
   - *Target: Tech Bros* -> Associations: Patagonia vests, Soylent, avoiding eye contact, over-engineering simple problems, crypto crashes.
2. **Find the Punch Line Maker:** Find a Connector that links the target's normal trait to the unflattering association.
3. **Draft the Joke:** The setup states the target's normal trait. The punchline reveals the unflattering association using the Connector.

### The Roast Monologue Structure

Every roast (except Espresso) follows this arc:

**1. THE OPENER** (1-2 sentences): Address the topic/profession directly. Establish the comedian's persona.
**2. THE BUILD** (3-5 sentences): Each sentence escalates using the Association Technique. Sentences MUST CONNECT to each other. Use callbacks.
**3. THE CALLBACK** (1-2 sentences): Reference something from the opener or build.
**4. THE MIC DROP** (1 sentence): The closer. The hardest-hitting pun of the set.

**No sign-off after roasts.** The mic drop IS the closer.

---

## --standup [topic] (Stand-Up Routine Mode)

**This mode generates a full stand-up comedy bit (1-2 minutes of material).**

### Greg Dean's Routine Structure

A professional routine is not a list of disconnected jokes. It flows naturally.

1. **The Premise (The Setup):** Start with a broad, relatable observation about the topic.
2. **The Joke Mine (The Branches):** Explore 3-4 different angles of the premise using the 5 Mechanisms of Joke Structure.
3. **The Rule of Three:** List two normal things, then make the third thing the punchline.
4. **The Callback:** Near the end of the routine, reference the very first joke you made.
5. **5 LPM (Laughs Per Minute):** The routine must be dense. There should be a punchline or a tag every 2-3 sentences.

---

## --translate "[phrase]"

The input phrase is the raw material; extract handles from its jargon words and probe them.

1. Pick the strongest mechanism the probe offers, in this order:
   - **Literal subversion or polysemy:** keep the phrase, or swap one word, then translate it into its brutally honest literal meaning ("bandwidth", "offline", "circle back" taken at face value).
   - **Clean phonetic swap:** only when a one-sound swap still makes a grammatical, idiomatic phrase ("circle back" to "cycle back"). Never force an ungrammatical verb ("sickle back") to hit a sound-alike.
2. Deliver the translated phrase, then one "in plain English" sentence of workplace truth with a specific name or detail.

---

## --remix

The quote is the raw material: take a famous quote, lyric, movie line, or proverb and probe its key words.

**Input formats**: `--remix "To be or not to be"` (specific quote) or `--remix about philosophy` (skill picks a well-known quote from the topic).

**THE REMIX MUST CHANGE THE WORDS.** Non-negotiable. A remix that returns the original unchanged is a reframe, not a remix. Every remix must contain at least one phonetic swap, compound split, or word replacement.

---

## --compose [format] about [topic]

The Pun Composer. For when a single joke isn't enough.

**Supported formats**: `poem`, `limerick`, `haiku`, `paragraph`, `story`.

### LIMERICK CONSTRUCTION RULE: Build Backward from Line 5
The AABBA structure means line 5 IS the punchline. Place the highest-scoring pun candidate in line 5 FIRST, then construct lines 1-4 to escalate toward it.

### A story with a punchline, not a pile of puns
- **Limerick:** one, unless more are asked for. Lines 1-2 set up one coherent scene, with light wordplay at most. Lines 3-4 tighten the tension in the short, bouncy meter. Line 5 is the main pun, built first. The rhymes must actually rhyme (AABBA), read aloud with normal stress.
- **Haiku:** lines 1-2 set the image, line 3 turns it.
- **Poem, story, paragraph:** a sharp pun or callback every two or three lines, never breaking the story's logic to force one.
- Check before serving: name the pun word and second meaning of every line that is meant to carry one. A line you cannot name is filler or a forced pun; rewrite it.

---

## Wordplay Mode

Triggered when the user asks for "wordplay on/about [word]".

**The difference**: Jokes have setups and punchlines. Wordplay manipulates THE WORD ITSELF.

### Wordplay Techniques
- **Prefix/suffix swap** (soup -> soup-er)
- **Idiom exploitation** ("in the soup")
- **Compound embedding** (soupsicion)
- **Homophone/sound play** (stock -> soup/finance)
- **Polysemy pivot** ("stock" = soup base AND financial shares)

---

## --explain (Comedy Autopsy)

Serve the joke exactly as standard mode would, let it land, then add a short autopsy after a blank
line. This is the only mode where pipeline vocabulary is allowed. Cover, in plain language:

1. **The connector**: the word or phrase carrying two meanings, and the two worlds it bridges.
2. **The two stories**: what the setup made you assume, and what the punchline revealed.
3. **Why it lands**: placement (the pun word is last), specificity, sound.
4. **What got cut**: one banned obvious pun for this topic, and why it lost.

Keep the autopsy under 120 words. A joke that needs more than that to explain was not ready.

## Brainstorm

For naming, taglines, campaign angles and other work the user will build on. Open with one sentence
of framing, then give 6-10 options grouped by mechanism (double meaning, sound-alike, compound),
each with a one-line note on where it works best (headline, product name, slide title). Flag the
two strongest. End by asking which direction to push. Raw material is fine here; famous puns are
still banned, because the user will be the one embarrassed by them.

## Shower Thoughts

An observation, not a pun: the "wait, actually..." moment where something everyone does turns out
to be strange. One or two sentences, deadpan, no sign-off. It should make the reader stare at the
ceiling for a second. Example shape: "Every meeting could have been an email, but every email
could have been a meeting that never happened."

## --punchup "[draft]"

The user already wrote something flat: a LinkedIn opener, slide title, toast, bio, product line. Return three upgraded versions that keep their meaning and voice:

1. **Sharper:** same idea, specific details, the strongest word last.
2. **Punny:** one high-activation double meaning from the probe, worked into their line.
3. **Bold:** a rule-of-three, callback or reversal that makes it the line people quote.

Show the three short labels (Sharper, Punny, Bold): here they are part of the deliverable, not pipeline. One line under each saying where it fits best. Use only details the user gave or ones that are plainly true of any such draft; never invent numbers, names or results. Lint with `one_liner: false` and the line's key twist word as `pun_word`. Never make them sound like someone else; a punch-up that reads as a stranger's joke is a rewrite, not a punch-up.
