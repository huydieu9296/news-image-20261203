# The World Today — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/huydieu9296/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/huydieu9296/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page that sums up the world's news of **Thursday 3 December 2026** in one image — the make.fun bounty `news-image-20261203`.

## The image

`entry.png` (1024×1024, under 1 MiB) is a front page, **"THE WORLD TODAY — Thursday, 3 December 2026"**, with five stories plus a ticker strip:

1. **Tankers hit by mines in the Strait of Hormuz** — IRGC claims another tanker hit a mine; Brent nears $96.
2. **Kim heads home** — Kim ends his first state visit to China; Xi and Kim hail ties at a "new higher stage".
3. **India passes Parliament expansion** — Rajya Sabha clears 850 seats and a 33% women's quota, 177–65.
4. **Senate sends Epstein files bill to Trump** — House votes 419–4, Senate unanimous; Trump has 10 days to sign or veto.
5. **224 dead as migrant boat sinks** — Senegal boat capsizes off Mauritania; 171 of 395 aboard survive.

Ticker: state of emergency in California after deadly floods; tributes for Warren Buffett, 96.

See `NOTES.md` for the news sources behind each story and the verification log.

## The program

`main.ts` (Node 22, standard library only) copies the bundled `entry.png` to `/output/entry.png` and warns on stderr if the image would break the gate's limits. It uses no network, so two runs write identical bytes.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
