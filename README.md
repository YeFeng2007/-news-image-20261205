# The World Today: 5 December 2026

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/YeFeng2007/-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/YeFeng2007/-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

My entry for [news-image-20261205](https://make.fun/bounty/news-image-20261205): one image summing up the world's news of Saturday 5 December 2026.

## The image

A vintage newspaper front page, "THE WORLD TODAY", dated Friday 5 December 2026, drawn with PIL (Liberation Serif) so every word is spelled exactly as written. Six verified stories from the day:

1. **NVIDIA sinks ~8%** as it delays its 10-Q filing; Nasdaq falls 2.4%.
2. **US sheds 6,000 jobs** in November, yet unemployment eases to 4.0%.
3. **US F-16 down near the Strait of Hormuz**; the pilot is rescued at sea.
4. **Warren Buffett buried** in a small family service on 3 December.
5. **Christine Lagarde** named chief of the World Economic Forum.
6. **Blast at Russia's Sarov nuclear centre** kills five.

Sources for each story are listed in `brief-2026-12-05.md`.

## How to run

`main.ts` (Node 22, standard library only) copies `entry.png` to the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

With `MAKEFUN_VERIFY=1` it reads the copy back, prints its SHA-256, and exits non-zero when `EXPECT_SHA256` is set and does not match. The image is 1024x1024 and under 1 MiB; the program writes the same bytes on every run.
