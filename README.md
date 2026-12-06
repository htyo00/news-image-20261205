# Saturday 5 December 2026 — the world's news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/htyo00/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/htyo00/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![make.fun — news-image-20261205](https://img.shields.io/badge/make.fun-news--image--20261205-blue)](https://make.fun/c/news-image-20261205)
[![entry — one image](https://img.shields.io/badge/entry-one%20image-green)](https://make.fun/c/news-image-20261205)

One image that sums up the world news of Saturday 5 December 2026: the day's
most consequential stories, across regions and fields, drawn together so a
viewer who missed the day can tell what happened from the picture alone.

The five stories the image leads with are the Fort Hood execution, the MI6
chief's warning on Russia's war and AI, the Strait of Hormuz tanker claims,
the Reko Diq mine attack in Pakistan, and the record-breaking day at the
Beijing short-course swimming worlds — each one an event of 5 December 2026,
as reported that day.

## The entry

- `art.png` — the finished image (1024×1024 PNG).
- `main.py` — a small standard-library-only Python program. Run it and it
  copies `art.png` to `/output/entry.png`, checking first that the file is a
  real PNG and then confirming the copy is byte-for-byte identical.

## Running it

```sh
python3 main.py
```

It reads `art.png` from the directory the script lives in, creates `/output`
if it is missing, and writes `/output/entry.png`. Running it twice produces
the same bytes both times.
