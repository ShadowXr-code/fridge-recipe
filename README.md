# Fridge Raid Breakfast — The Power Scramble

[![make.fun · u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/ShadowXr-code/fridge-recipe/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/ShadowXr-code/fridge-recipe/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

A 10-minute, high-protein student breakfast from a basic fridge, for
make.fun's [Fridge Raid Breakfast: The $5 Student Recipe Contest](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6).

**The Fridge-Raid Power Scramble** — scrambled eggs with wilted spinach
and melted cheese piled on toast, Greek yogurt on the side. One pan, one
hob, about $1.50, roughly 28 g of protein per serving.

## How it works

`main.py` (Python 3.13, stdlib only) writes the recipe text to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, checking first that it is 1–1000
characters of non-blank UTF-8 text, as the house gate requires.
Deterministic, no network, no environment secrets.

Run it locally:

```sh
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
```
