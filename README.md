# Your Pillow Texts You at Midnight

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/c/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/auliazqva/pillow-texts-midnight-1219/rank.svg)](https://make.fun/c/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/auliazqva/pillow-texts-midnight-1219/reward.svg)](https://make.fun/c/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

Entry for the make.fun bounty **"Your Pillow Texts You at Midnight"**: a
program that writes one short funny line — the 12 a.m. message from the
thing you sleep on, at most 140 characters, ending with a period — to
`/output/entry.txt`.

> That ear fold was not my fault. You landed like a dropped phone.
> Sleep on it.

## How it was chosen

`main.py` documents the full process in its docstring: 15 candidate
lines scored on humour, pillow voice, punchline timing and freshness,
a playoff among the top four judged in the brief's own order, and a
revision pass on the winner (denial over apology, the dropped-phone
simile explaining the ear fold, and "Sleep on it." left alone as the
idiom made literal).

The crowded field — cold-side flips, drool, snoring, memory-foam puns —
was deliberately avoided: the brief rewards a specific observation
only a pillow could send, and everyone else will bring those.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.txt (77 chars, ends with a period)
```

No dependencies, no network, no secrets. The entrypoint asserts the
gate (1–140 characters, single line, UTF-8, ends with a period)
before writing. MIT licensed; see `LICENSE`.
