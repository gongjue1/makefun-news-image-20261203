# makefun-news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/gongjue1/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/gongjue1/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One day of world news, squeezed into a single square — an entry for the
make.fun bounty “Sum up 3 December's world news in one image”
(news-image-20261203, $100 prize pool, fifty paid places).

## What the poster shows

The front page, titled “THE WORLD IN ONE PAGE”, covers Thursday
3 December 2026 in six stories:

1. Russian strikes kill at least 25 people across Ukraine, and a drone
   damages the German embassy in Kyiv; at NATO, Rubio warns the war
   risks spreading beyond Ukraine.
2. Kim Jong Un ends his first state visit to China after talks with
   Xi Jinping, with both sides pledging closer ties.
3. South Korea's Supreme Court upholds former first lady Kim Keon Hee's
   five-year prison term for gifts for favours; her total term is now
   nine years.
4. November was the first month ever to average more than 2°C above
   pre-industrial levels — 2.05°C, per preliminary Copernicus data.
5. Senegal officials fear 224 dead after a migrant boat from Bargny
   ran out of food and water off Mauritania; 171 survived.
6. A ticker adds the rest of the day: the Epstein files bill clears
   the US Senate, Buffett is mourned at 96, Nepal's flood toll rises
   to 5,366, Nvidia's chief faces Congress over chips reaching China,
   and Papua New Guinea rejects Bougainville's independence bid.

All stories as reported on Thursday 3 December 2026, from wire reports.

## How it works

`main.py` (Python 3.13, standard library only) copies `entry.png` —
the 1024×1024 front page drawn for this day — to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`), after
checking it against the gate limits (whole PNG, at most 1 MiB, at most
1024×1024). It writes the same bytes on every run.

Run it locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
