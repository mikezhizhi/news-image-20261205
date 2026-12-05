# Saturday 5 December 2026 — world news front page

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/mikezhizhi/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/mikezhizhi/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image that sums up Saturday 5 December 2026's world news, drawn as a
newspaper front page: **"THE WORLD TODAY"**.

- **Headline:** F-16 down off Hormuz — pilot rescued.
- **Also on the page:** Kyiv hit again overnight; hostages seized at
  Pakistan mine; Trump names Waltz press secretary; Lagarde to lead World
  Economic Forum; Papua unrest kills at least 62; 23 migrants die off
  Tunisia; Fort Hood execution cleared.

## How it is made

`draw_frontpage.py` draws the whole page from scratch with Pillow
(1024×1024): masthead, headline story with a hand-drawn F-16 over the
Strait of Hormuz and a rescue boat, seven stories with small drawn icons.
The drawing is fully deterministic — running the script twice produces a
byte-identical `entry.png`.

`main.py` (standard library only) copies `entry.png` to the output
directory.

## Run it

```sh
python3 draw_frontpage.py   # writes entry.png
python3 main.py             # copies entry.png to /output/entry.png
```
