# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b199-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b199-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One front-page image summing up the world's news of **Thursday 26 November 2026**:
36 stories across 7 regions, led by three heroes — the Macy's 100th Thanksgiving
Parade postponed by storm, the IRGC claim of two tankers hit by sea mines in the
Strait of Hormuz, and the global market rebound after the Trump tariff salvo.

## The page

- Giant serif date title, six-number strip ($93.8 Brent, +0.9% Brent Thu,
  $83.32 WTI, 103.71 dollar, 7 Kyiv wounded, 2M barrels), region bar with counts,
  and a "THE DAY IN UTC" strip with five verified timestamps.
- Three equal hero columns with art on top, each with a deck, WHY IT MATTERS,
  a C/R/CL tag and a source.
- Ten illustrated cards (art is ~40% of each card), a dotted tan world map
  (240 px tall) with numbered pins matching story numbers — pin 7 is drawn
  nearby with a leader line to its true spot, since it coincides with pin 4
  at this scale — 23 more stories in ALSO, a red-border
  DATE CHECK box listing seven stories deliberately left out because they
  happened on other days, and a HOW SURE legend.
- Every story is from 26 November 2026. The Hormuz hero deck quotes the IRGC
  claim verbatim and marks it [CL] — claim, unverified.

## Files

- `gen.py` — renders `entry.png` (1024x1024) with PIL at build time.
- `main.py` — standard library only; copies `entry.png` to `MAKEFUN_OUTPUT_DIR`.
- `entry.png` — the submitted image.

## Verification

- `python3 gen.py` renders the image and runs built-in asserts: 36 unique
  stories, region counts sum to 36, hero-2 deck verbatim, banned stale-story
  phrases absent, no fake sources (10things.news / WORLD NOW) in any card or
  the footer, map fill tan (not green schematic), map panel 240 px tall,
  no two pins closer than 20 px on the drawn map, Cologne pin at
  (6.96, 50.94), card art >= 40% of card height, every UTC item carries HH:MM,
  every ALSO item fits its column in one line.
- `main.py` was checked in a stdlib-only venv (no Pillow): exit 0, output
  byte-identical, mode 0644.

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT
