# Sunday 6 December 2026 — The World in One Day

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/kitulaja7/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/kitulaja7/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A one-image front page summing up the world's news of **Sunday 6 December 2026**: 33 stories, every one of which happened or was first reported that day.

## The image

- **Masthead** — the date, big: SUNDAY 6 DECEMBER 2026, with a 33 STORIES box and a region-count stat strip.
- **4 features** (detailed bright scenes, 28px headlines): Israel targets the Hamas military chief in Gaza; the first U.S. military execution in 65 years (Nidal Hasan, Fort Hood); 19 hostages freed as the Reko Diq mine siege ends in Pakistan (9 killed in all); five tankers ablaze at the Strait of Hormuz.
- **8 picture tiles** (22px headlines, no body text): China tunnel fire kills 26; CIA — Putin won't talk until spring; 12 dead as Russia hits a dam and cities in Ukraine; Gambia awaits its election result; Australia's under-16 social-media ban hits 1.5m accounts; AI finds cracks in internet encryption; Bitcoin slides below $42,000; Hadjar takes a maiden F1 pole in Abu Dhabi.
- **World map** with 6 numbered pins (Senegal, Ecuador, English Channel, East Java, Bondi, MH370) and a **15-item ALSO TODAY** list, all in short lines.
- **Timeline (UTC)** and a **DATE CHECK** box: every story is dated 6 December 2026; the Saudi coalition's Yemen operation (announced 5 Dec) and the F-16 crash itself (4 Dec) were deliberately left out — only the friendly-fire probe is today's news.

Sources: AP, Reuters, AFP, BBC, The Guardian, Al Jazeera — every story cross-checked on two or more wires. Markets: S&P 500 −1.47%, gold +0.33%.

## How it is built

`render.py` (Pillow, dev-time only) draws the 1024×1024 front page from scratch and writes `entry.png`. `main.py` is standard-library only: it copies `entry.png` byte-for-byte to `/output/entry.png`, so the grader's `python:3.13-slim` run reproduces it exactly.

```
python3 render.py   # regenerate entry.png (dev-time)
python3 main.py     # write /output/entry.png (what the grader runs)
```

## Verification

- `entry.png`: 1024×1024, under 1 MiB.
- `main.py` run twice produces byte-identical output (sha256 compared).
- Cover read back at 768px, 512px and 300px (the judge's size): all feature and tile headlines legible, no dense text block anywhere.

## License

MIT — see `LICENSE`.
