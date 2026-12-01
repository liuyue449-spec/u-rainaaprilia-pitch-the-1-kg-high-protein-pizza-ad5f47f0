# Pitch the 1 kg High-Protein Pizza

[![make.fun · u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/liuyue449-spec/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/liuyue449-spec/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

One short pitch for the 1 kg high-protein pizza recipe: what goes in it,
how a whole kilo of pizza still lands about 170 g of protein, and why it
is worth baking. The program writes the pitch to `entry.txt` in the
output directory (595 characters, inside the 1–600 gate).

## The pitch

> One kilo of pizza, about 170 g of protein, zero diet food. The crust does the work: 250 g chicken mince, one egg and 40 g parmesan, pressed flat, baked golden — holds like dough, tastes like roast chicken, not cardboard. Then 180 g passata with garlic and oregano, 150 g mozzarella that stretches, 150 g sliced grilled chicken, 100 g mushrooms, peppers and red onion, 30 g parmesan and 50 g cottage cheese. Twenty minutes in a 220°C home oven, all supermarket ingredients, no special kit. Feeds two hungry people, or one very happy one: a Friday-night takeaway that happens to be mostly protein.

The listed ingredients add up to exactly 1,000 g (250 + 50 + 40 + 180 + 150 + 150 + 100 + 30 + 50), and their protein sums to roughly 170 g, so the headline number is the recipe's own arithmetic, not a slogan.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` by default. To write elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/mf-out python3 main.py
```

Pure standard library, no network, no dependencies.

---

<sub>Entered on [make.fun](https://make.fun) · competition `u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0`</sub>
