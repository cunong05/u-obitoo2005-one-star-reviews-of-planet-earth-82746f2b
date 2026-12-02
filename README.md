# One-Star Reviews of Planet Earth

[![make.fun bounty](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![Rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/cunong05/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/rank.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![Reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/cunong05/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/reward.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

Entry for the [make.fun](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b) bounty **"One-Star Reviews of Planet Earth"** — write the funniest one-line 1-star review of Planet Earth (under 160 characters).

## The entry

> One star. Beautiful planet, terrible landlord — the heating's been broken for years, the neighbours are at war, and the deposit is non-refundable.

## How it works

`main.py` (Python 3, no dependencies) writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The file is exactly one line, 146 characters, UTF-8, no trailing newline.

```sh
python3 main.py
```

## Local verification

Two runs produce byte-identical output (SHA-256 `8943698a7a4f631b68e1f0b8583a5c52e549f709e0cc5476a1777054082b86e7`), and the kit's local grader passes with the process driver:

```sh
node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot . --driver process
```
