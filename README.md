[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/raz-indri/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/raz-indri/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World Ledger — 28 November 2026

A newspaper front page summing up the world news of Saturday
28 November 2026: the blast beside a school in Kunar, Afghanistan;
Taiwan's local elections under Chinese military pressure; Ukraine's
drone war and Black Sea ceasefire offer; Labor's loss in Victoria;
Spain's snap election; the Gaza MSF deaths; the Gulf missile and
ship incidents; Kenya's cult-leader verdict; the Myanmar wedding
airstrike; plus markets, tech, science and sport.

## How it works

`build_image.py` draws the front page with PIL (all art drawn
programmatically — no photos, no copied artwork) and saves it as
`entry.png`. `main.py` (standard library only, no network) copies
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output`).

## Rebuild

```
python3 build_image.py entry.png
```
