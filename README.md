# The World Today — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/huydieu9296/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/huydieu9296/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page that sums up the world's news of **Thursday 3 December 2026** in one image — the make.fun bounty `news-image-20261203`. This is the revised (v2) entry: the same five front-page stories as the 96.5% v1 entry, with the lead headline fixed (no doubled "IN") and the ticker widened to four briefs, adding Europe and the markets.

## The image

`entry.png` (1024×1024, 365,968 bytes) is a front page, **"THE WORLD TODAY — Thursday, 3 December 2026"**, with five stories plus a two-line ticker strip:

1. **Tankers hit by mines in Strait of Hormuz** — IRGC claims another tanker hit a mine; Brent nears $96.
2. **Kim heads home** — Kim ends his first state visit to China; Xi and Kim hail ties at a "new higher stage".
3. **India passes Parliament expansion** — Rajya Sabha clears 850 seats and a 33% women's quota, 177–65.
4. **Senate sends Epstein files bill to Trump** — House votes 419–4, Senate unanimous; Trump has 10 days to sign or veto.
5. **224 dead as migrant boat sinks** — Senegal boat capsizes off Mauritania; 171 of 395 aboard survive.

Ticker: Russian strike on a Kyiv mall kills 4 • Bitcoin sinks to two-year low • California floods: state of emergency • Tributes pour in for Warren Buffett, 96.

See `NOTES.md` for the news sources behind each story and the verification log.

## The program

`main.ts` (Node 22, standard library only) writes the bundled `entry.png` to `/output/entry.png` and warns on stderr if the image would break the gate's limits. It uses no network, so two runs write identical bytes.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## How the image was made

`build/build_image.py` (Python 3, Pillow) composes the page deterministically: the four illustration panels in `build/panels/` were generated as flat editorial art with no text in them, the migrant-boat panel is drawn by the script as a flat pictogram, and every headline, caption and ticker line is drawn by the script in crisp type — so no text on the page can come out garbled.

## License

MIT — see `LICENSE`.
