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

## How It Works

1. **It bans the obvious first.** Every topic has five puns everyone makes. Those are off the table before it starts.
2. **It hunts for real double meanings,** in a dictionary, not in its memory, because memory is where the tired puns live.
3. **It builds backwards from the punchline,** so the funny word lands last and nothing gives it away.
4. **A stranger judges every joke.** Whoever writes a joke always gets it, so it never grades its own. A fresh reader has to explain each joke and pick the one they'd text a friend. If they don't get it, you never see it.

You just see the joke.

## Does It Work?

We tested it blind: three judges scored a shuffled mix of old and new jokes without knowing which was which. The new version was rated **25% funnier and 54% fresher**. The lowest-rated jokes in the whole test were all famous puns from the old version.

| Topic | The pun everyone makes | What Punderstruck found |
|---|---|---|
| Therapy | "It was a Freudian slip." | "My carpenter Dennis just started therapy, and he's already built a fantastic coping mechanism." |
| Vinyl records | "He gave me a lot of spin." | "Trevor the audiophile got kicked out of the anarchist group. He kept calling for thirty-three revolutions per minute." |

## Get It

**Claude Code:**
```sh
git clone https://github.com/alexgreensh/punderstruck.git ~/.claude/skills/punderstruck
```

**Claude Desktop or Cowork:** download `punderstruck.zip`, then go to **Settings > Capabilities > Add Skill** and upload it.

Works in Codex, Windsurf and other agents that support skills too. Then type `/punderstruck`, or just ask for a pun.

## What You Can Ask For

| Ask | You get |
|---|---|
| `/punderstruck coffee` | One winner and up to two runners-up |
| `/punderstruck --roast marketers` | A roast at the heat level you pick |
| `/punderstruck --standup dating apps` | A one to two minute stand-up bit |
| `/punderstruck --translate "let's circle back"` | Corporate jargon, rebuilt as a joke |
| `/punderstruck --punchup "your line"` | Your flat headline, toast or sign, three ways sharper |
| `/punderstruck --remix "a famous quote"` | Famous quotes and lyrics, rebuilt as puns |
| `write me a limerick about sales` | Limericks, haiku, poems and stories with a real punchline |
| `dad joke about Wi-Fi` | Maximum eye-roll |
| `shower thought about online shopping` | That 2am "wait, actually..." feeling |
| `brainstorm puns for my bakery` | Names, taglines and angles for your project |
| add `--explain` | The joke, then why it works |

## Roast Mode

Pick your heat before it starts cooking:

| Level | What you get |
|---|---|
| **Light Roast** | Playful, barely a tease. Grandma-safe. |
| **Medium Roast** | Pointed, with a wink. Coworkers gasp-laugh. |
| **Dark Roast** | Sharp and unapologetic. HR might overhear. |
| **Espresso Shot** | One devastating line. |

It roasts the type, never a real person. The target should laugh hardest.

> Marketers, I'd roast you properly, but you'd just crop out the insults and post the rest as a testimonial.
>
> Dan swears the new tagline is completely original, and in fairness, it's great copy. Your CMO hasn't seen a gym since 2019, yet somehow she still teaches spin.
>
> But you'll be fine. When this company finally starts sinking, marketing won't panic. You'll calmly rearrange the deck.

## Built By

[**Alex Greenshpun**](https://linkedin.com/in/alexgreensh) is an AI strategist, educator, and a person whose love of puns has been described by colleagues as "a condition." She believes AI should amplify human creativity rather than replace it, and that every product name is a pun waiting to happen.

## License

[PolyForm Noncommercial 1.0.0](LICENSE). In plain English: **free for personal use, hobby projects, education, and nonprofits.** Commercial licensing inquiries: [linkedin.com/in/alexgreensh](https://linkedin.com/in/alexgreensh).

---

<p align="center">
  <img src="assets/punderstruck-logo.svg" alt="" width="56" /><br>
  <em>Made with equal parts comedy theory and questionable life choices.</em>
</p>
