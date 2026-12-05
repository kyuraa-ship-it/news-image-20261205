# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kyuraa-ship-it/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kyuraa-ship-it/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun competition `news-image-20261205`: one 1024×1024 PNG
summing up the world news of Saturday 5 December 2026.

## How it works

- `entry.png` — the front page (revision 4): 24 dated stories across
  6 continents — F-16 down in Hormuz with the pilot rescued as the
  dominant lead, Gambia voting today and a Riyadh missile downed as
  co-leads, Fort Hood firing squad set for 1 PM CT today, Reko Diq
  hostages, Bitcoin $44,738, unrest toll 64, US jobs -6,000, Kyiv, Sarov,
  Italy strike, RBI 6.00%, KOSPI -5.01%, Gaza floods, Sydney 41.1C,
  Woolworths hack, chess 5.5-3.5 and more — with a world map, UTC
  timeline, day-in-numbers strip and a date-check panel.
- `make_image.py` — build-time renderer (Pillow) that draws `entry.png`
  deterministically from fixed text and vector shapes.
- `main.py` — grading entrypoint (Python standard library only). It copies
  the bundled `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
  `/output/entry.png`), so both runs write identical bytes.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# rebuild the image (optional, needs Pillow):
python3 make_image.py
```

## License

MIT — see `LICENSE`.
