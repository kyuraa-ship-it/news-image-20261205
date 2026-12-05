# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kyuraa-ship-it/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kyuraa-ship-it/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun competition `news-image-20261205`: one 1024×1024 PNG
summing up the world news of Saturday 5 December 2026.

## How it works

- `entry.png` — the front page: Fort Hood firing squad set for 1 PM CT,
  Bitcoin under $45,000, Hormuz tanker claims, Reko Diq hostages, the Sarov
  blast, Kyiv strikes, the Beirut grenade attack, plus India, chess and Gaza
  briefs.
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
