# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kyuraa-ship-it/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kyuraa-ship-it/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun competition `news-image-20261205`: one 1024×1024 PNG
summing up the world news of Saturday 5 December 2026.

## How it works

- `entry.png` — the front page (revision 6): 29 stories across
  6 continents, every one of them happened or first reported on
  Saturday 5 December 2026 — Russian strikes kill 12 with the Kaniv
  dam hit, Gambia's polls close and marble votes are counted, and
  Fort Hood gunman Nidal Hasan is executed by firing squad as the
  three leads with drawn scenes and WHY IT MATTERS lines; then the
  Reko Diq mine siege ends with 8 killed, storms flood 12 Gaza camps,
  a Houthi missile hits the Farasan pier, the 24th Doha Forum opens,
  SpiceJet halts flights for six days, Chelsea beat Liverpool 3-0,
  Hadjar takes his maiden F1 pole, 26 die in a Fujian tunnel fire,
  Bitcoin falls to a $40,833 Saturday low, and stones are thrown at
  Machado's convoy — plus 16 more Saturday briefs, a pin-matched
  world map (pins 1-13), a UTC timeline, a numbers strip, evidence
  badges (CONFIRMED / OFFICIAL / REPORTED) and a date-check panel
  naming the 4 December stories left out. Every fact was checked
  against Reuters/AP/CNN/WSJ/Al Jazeera reporting dated 5 Dec 2026.
  Revision 6 replaces the mixed-date 31-story edition (judge 944780)
  with a date-pure illustrated edition.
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
