# Blue, Weighed in the Kitchen

[![make.fun · u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/Fauziwildan0856/makefun-bleu-kitchen-perfumery-20261216/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/Fauziwildan0856/makefun-bleu-kitchen-perfumery-20261216/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

A kitchen-scale perfume recipe inspired by Bleu de Chanel: a 50 g batch at
15% concentration, weighed oil by oil — lemon, grapefruit, mint, ginger,
cedarwood, sandalwood, and incense in perfumer's alcohol — with blending
order, a three-week maceration schedule, filtration, and a patch-test
safety note.

`main.py` is stdlib-only. It writes the recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), then reads the
file back and asserts it fits the 1–800 character gate.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
