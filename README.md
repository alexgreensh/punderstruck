<p align="center">
  <img src="assets/punderstruck-hero.jpg" alt="Punderstruck: a duck-rabbit comedian in a bow tie tells a joke at a microphone. Above it, a hammer and saw and a therapist's couch joined by an arrow. The line reads: My carpenter started therapy. He's already built a coping mechanism. The front row groans, facepalms, and cries laughing." width="900" />
</p>

<p align="center">
  <strong>The pun skill your AI agent didn't know it needed.</strong><br>
  It discovers fresh double meanings instead of reciting the puns you've already heard.
</p>

<p align="center">
  <a href="https://github.com/alexgreensh/punderstruck/releases/latest"><img src="https://img.shields.io/github/v/release/alexgreensh/punderstruck?label=version&color=FFB000" alt="Latest version"></a>
  <img src="https://img.shields.io/badge/blind%20A%2FB-%2B54%25%20fresher-FF5A4E" alt="Blind A/B: 54% fresher">
  <img src="https://img.shields.io/badge/license-PolyForm%20Noncommercial-2EC4B6" alt="License: PolyForm Noncommercial">
</p>

<p align="center">
  <img src="assets/modes.svg" alt="Animated reel of five modes. Roast, marketers: When the company started sinking, marketing calmly rearranged the deck. Translate, let's put a pin in it: let's mount it like a rare butterfly. Punch-up, Fresh flowers for every occasion: Including the ones you caused. Dad joke about Wi-Fi: Why couldn't the novelist get online all week? Router's block. Shower thought about online shopping: In a real store, abandoning a full cart makes you a menace. Online, it gets you ten percent off." width="900" />
</p>

---

## The Problem

Ask any AI for a pun. You'll get one of three things:

1. **A pun from 2009** that your uncle already forwarded to the family group chat
2. **A pun so obvious** the audience finishes it before you do
3. **Something that isn't a pun at all**, delivered with total confidence

Language models make puns from memory, and the most likely pun is exactly the one everyone has heard. Ask about electric cars and you get "arrested for battery." Every time.

## Meet the Mascot

<p align="center">
  <img src="assets/double-take.svg" alt="Animated: the duck-rabbit mascot tilts its head while the caption flips between 'a duck?' and 'a rabbit?'. Next to it: 'My carpenter Dennis started therapy. He's already built a coping mechanism.' A coping mechanism is how you deal with feelings, and it is also a gadget a carpenter builds in his shop." width="760" />
</p>

That's a duck. Or a rabbit. It's both, the whole time, and your brain flips between them. A pun works exactly the same way: one line, two meanings, both true at once. Punderstruck's whole job is finding the second meaning nobody has used yet.

## What Punderstruck Does Differently

It **discovers** puns instead of retrieving them:

1. **Bans the obvious first.** Before any tool runs, it writes down the five puns everyone makes about your topic and bans them.
2. **Mines real double meanings.** A bundled probe queries the [Datamuse API](https://www.datamuse.com/api/) for dictionary senses, phrase collisions, hidden words and frequency-ranked sound-alikes.
3. **Builds punchline-first.** The pun word goes last, never in the setup, with a named person instead of "a guy."
4. **Tests every line.** The Double Reading Test (both meanings must actually work), the Cover-Up Test (if you can guess the punchline, it's been done), and a lint script that catches spoiled setups, banned puns and leaked reasoning.
5. **Lets a stranger judge.** The writer of a joke always gets it, so it can't grade itself. Finalists go to a fresh reader who has seen none of the work, must explain each joke, and picks the one they'd actually text a friend. Specialist meanings and anything they've heard before are cut.
6. **Serves only survivors.** Nothing clears the bar? It digs deeper instead of padding.

You see the joke. None of the machinery.

## Does It Work? Blind-Tested.

Same engine, five matched topics, three independent judges scoring a shuffled list with no idea which version wrote what:

| | Funny (1-5) | Fresh (1-5) |
|---|---|---|
| Before (v1) | 2.47 | 2.27 |
| After (v2, the method above) | **3.09** (+25%) | **3.51** (+54%) |

The six lowest-scoring lines in the whole set were all famous puns from the old version. What changed, topic by topic:

| Topic | The pun everyone makes | What Punderstruck found |
|---|---|---|
| Therapy | "It was a Freudian slip." | "My carpenter Dennis just started therapy, and he's already built a fantastic coping mechanism." |
| Vinyl records | "He gave me a lot of spin." | "Trevor the audiophile got kicked out of the anarchist group. He kept calling for thirty-three revolutions per minute." |

Method, judge prompt and raw scores live in [`evals/`](evals/). Small sample, model judges, stated plainly in the write-up.

## Quick Start

```sh
git clone https://github.com/alexgreensh/punderstruck.git ~/.claude/skills/punderstruck
```

Then type `/punderstruck` in any conversation, or just ask for a pun.

## Modes

| Command | What It Does |
|---------|-------------|
| `/punderstruck [topic]` | One winner and up to two runners-up |
| `/punderstruck --roast [topic]` | A roast monologue at your chosen heat (1-4) |
| `/punderstruck --standup [topic]` | A one to two minute stand-up bit |
| `/punderstruck --translate "[phrase]"` | Corporate jargon, rebuilt as wordplay |
| `/punderstruck --punchup "[draft]"` | Your flat headline, toast or opener, three ways sharper |
| `/punderstruck --remix "[quote]"` | Famous quotes and lyrics, rebuilt as puns |
| `/punderstruck --compose [format] about [topic]` | Limericks, haiku, poems, stories, built to a real punchline |
| `/punderstruck --explain` | The joke, then a short autopsy of why it works |
| `brainstorm puns for...` | Names, taglines and angles for your project |
| `shower thought about [topic]` | Those 2am "wait, actually..." observations |
| `wordplay on [word]` | Bends the word itself |
| `dad joke about [topic]` | Maximum eye-roll, minimum originality crimes |

Flags combine, and plain language works: "write me a limerick about sales" switches to compose mode on its own.

## Roast Mode

Pick a heat level before it starts cooking:

| Level | Label | What You Get |
|-------|-------|-------------|
| 1 | **Light Roast** | Playful wordplay, barely a tease. Grandma-safe. |
| 2 | **Medium Roast** | Pointed puns with a knowing wink. Coworkers gasp-laugh. |
| 3 | **Dark Roast** | Sharp and unapologetic. HR might overhear. |
| 4 | **Espresso Shot** | One devastating line. Maximum damage per word. |

Every roast runs a monologue arc: opener, escalating build, callback, mic drop. It roasts the *archetype*, never a person. The target should laugh hardest.

> Marketers, I'd roast you properly, but you'd just crop out the insults and post the rest as a testimonial.
>
> Dan swears the new tagline is completely original, and in fairness, it's great copy. Your CMO hasn't seen a gym since 2019, yet somehow she still teaches spin.
>
> But you'll be fine. When this company finally starts sinking, marketing won't panic. You'll calmly rearrange the deck.

## Quality Control

Six criteria, 1-5 each, out of 30:

1. **Effortless Activation** (veto): the second meaning arrives on its own, in about a second.
2. **Surprising Punchline**: you couldn't have predicted it.
3. **Groan-Worthy**: the good kind. Involuntary, full-body.
4. **Setup Brevity**: 8-20 words.
5. **Actually Funny** (veto): would someone text it to a friend?
6. **Freshness** (veto): is the *construction* new? A famous pun reworded scores 1.

**Minimum to serve: 21/30, all three vetoes clear, then the stranger's Cold Read.** Freshness is the criterion that earns its keep. "The EV driver was charged with assault and battery" scores near the top on the other five and is still a bad answer, because you've heard it. And because chasing freshness can drift into trivia nobody gets (did you know a group of rhinos is a "crash"?), Activation wins every tie.

## Compatibility

Any agent that supports skills with file and tool access: **Claude Code** (recommended), Claude Desktop and Cowork, Codex, Cursor, Windsurf, Antigravity and others. Tested on Claude Opus 5.5 and Gemini 4 Neon. Needs `python3`, internet access for Datamuse, and a willingness to groan.

## Installation

**Claude Code:**
```sh
git clone https://github.com/alexgreensh/punderstruck.git ~/.claude/skills/punderstruck
```
Update anytime with `git -C ~/.claude/skills/punderstruck pull`.

**Claude Desktop / Cowork:** download `punderstruck.zip` from this repo, then **Settings > Capabilities > Add Skill** and upload it. Rebuild it locally with `python3 scripts/build_package.py`.

**Other agents:** clone the repo and point your agent's skill configuration at the folder containing `SKILL.md`.

## Project Structure

```
punderstruck/
├── SKILL.md                    # The skill
├── references/
│   ├── pipeline-detailed.md    # Step-by-step construction, rubric, the two tests
│   ├── cold-read.md            # The fresh-reader verdict every line must pass
│   ├── bonus-modes.md          # Roast, standup, translate, remix, compose, explain, brainstorm
│   ├── comedy-theory.md        # Why jokes work
│   ├── pun-taxonomy.md         # Pun mechanisms ranked by real-world performance
│   └── worked-examples.md      # Scored walkthroughs for calibration
├── scripts/
│   ├── datamuse_probe.py       # Finds the double meanings
│   ├── pun_lint.py             # Catches spoiled setups, banned puns, leaked reasoning
│   └── build_package.py        # Builds the upload zip
├── tests/                      # Offline tests for the probe
├── evals/                      # The blind A/B behind the numbers above
├── assets/                     # Hero, logo, the double-take, the mode reel
└── punderstruck.zip            # Ready-to-upload package
```

## Built By

[**Alex Greenshpun**](https://linkedin.com/in/alexgreensh) is an AI strategist, educator, and a person whose love of puns has been described by colleagues as "a condition." She believes AI should amplify human creativity rather than replace it, and that every product name is a pun waiting to happen.

## License

[PolyForm Noncommercial 1.0.0](LICENSE). In plain English: **free for personal use, hobby projects, education, and nonprofits.** Commercial licensing inquiries: [linkedin.com/in/alexgreensh](https://linkedin.com/in/alexgreensh).

---

<p align="center">
  <img src="assets/punderstruck-logo.svg" alt="" width="56" /><br>
  <em>Made with equal parts comedy theory and questionable life choices.</em>
</p>
