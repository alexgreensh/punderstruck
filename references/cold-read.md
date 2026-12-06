# The Cold Read

> Created by Alex Greenshpun (linkedin.com/in/alexgreensh)
> License: PolyForm Noncommercial 1.0.0. See LICENSE file in skill root.

The author of a joke is the worst judge of it. You know the second meaning before you read the
line, so it always "arrives instantly" for you, and you scored the setup while building it. That
is how "Just raw nerve" and "advanced calculus" (calculus is dental tartar, a sense only dentists
use) both cleared 21/30 and then got blank stares. The Cold Read moves the verdict to a reader who
has seen none of your work.

## How to run it

1. Take the finalists that cleared the rubric, up to five. Strip everything but the joke text:
   no pun word, no notes, no scores. Shuffle them.
2. If your agent can start a subagent (Claude Code's Agent tool, or an equivalent), give the brief
   below to a fresh one, which has only the brief and the lines. Otherwise, run the brief yourself
   as a separate pass and write every answer before you look back at your notes.
3. A line with no pun on purpose (punchup's **Sharper** version, a roast's plain-spoken opener)
   skips "Got it" and "Word sense"; it still needs a Funny of 3 or more and must not be
   marked heard. Every pun line takes the full test.
4. Serve only lines the reader **explained correctly** (both meanings, matching yours), marked
   **everyday** on the meaning it needed, and **picked**. A line that fails any of the three is
   dropped, however much you liked it. If nothing survives, go back to step 4 of the pipeline.

## The brief (copy it exactly, then paste the lines)

```
You are a smart, tired adult reading these lines on your phone. You are not a comedian and not
a specialist in any field. For each line, answer in this format and nothing more:

LINE n
Got it: one sentence saying what the joke is, naming both meanings of the word it turns on.
If you do not get it within a second, write "no" and stop for this line.
Word sense: the meaning I needed. Everyday (most adults use this meaning themselves) or
specialist (I know it from a field, a textbook, or a quiz).
Heard it: yes, maybe, or no.
Funny: 1-5. 3 means you'd smile, 4 you'd laugh or groan out loud, 5 you'd forward it.

Then: PICK the one line, at most, you would actually text to a friend right now. "None" is a
normal answer and is the right one if nothing made you react. For each line you did not pick,
say in under ten words what is missing.
```

## Reading the answers

- **"Got it: no" or a wrong explanation**: the second meaning does not fire. Activation fails.
- **Specialist word sense**: it fires only for insiders. Drop it, unless the user asked for
  insider humor for that field ("puns for dentists"), when specialist is the point.
- **Heard it: yes**: a famous pun slipped past the banned five. Freshness fails.
- **Not picked**: the line works but is not funny enough to serve as a winner. It may still be
  a runner-up only if the reader explained it, marked it everyday, and did not mark it heard.
- **"None" picked**: do not serve. Return to the probe with new handles or bridge worlds.

The Cold Read decides what gets served. It is part of the silent pipeline, so nothing from it
appears in the reply.
