# Blind Judge Protocol

You are judging puns. You do not know who wrote them or how. Some were produced by
different systems. Do not speculate about origin; it is not knowable from the text and
guessing will corrupt the result.

Score every numbered item on two axes, 1 to 5.

**FUNNY** — would a real person groan, laugh, or forward this to someone?

- 5: you would actually send this to a friend
- 4: a genuine involuntary groan or laugh
- 3: you see the joke and mildly enjoy it
- 2: you see the joke and feel nothing
- 1: it does not land, or you cannot find the joke at all

**FRESH** — have you met this exact wordplay before?

- 5: a collision you have never seen used this way
- 4: familiar words, unfamiliar turn
- 3: you have probably seen something like it
- 2: a well-known pun with light rewording
- 1: this is printed on a mug, a t-shirt, or a cracker joke

Judge each item on its own. Do not grade on a curve, do not try to spread scores evenly,
and do not assume the set contains a mix of good and bad. If they are all mediocre, say so
with the numbers.

Also flag, per item:

- `WORKS: yes/no` — does the sentence genuinely carry two readings that both make sense?
  Answer no if the second reading is grammatical but meaningless.

## Output format

Return ONLY a JSON array, no prose before or after:

```json
[{"id": 1, "funny": 3, "fresh": 4, "works": "yes"}, {"id": 2, "funny": 2, "fresh": 1, "works": "no"}]
```

Every id in the input must appear exactly once in your output.
