# novigSportsScreen

Before building a model for a sport, check whether anyone is losing money in its markets.

For each league and market type on Novig: what did takers make before the game started, and
what did makers make? A market where one side loses steadily is worth a model. A market where
both sides break even (tennis set and game markets, tested in manulbets-web/tennisModel in
December 2026) is not.

First targets: men's and women's college basketball (`NCAAB`, `NCAAWB`).

## How

1. **Index** (`scrapers/index.py`, no key): stream Novig's public daily trade files and record
   what trades, by league and market type. Keeps every market of the target leagues and a fixed
   1-in-20 sample of every other league as the list to look up.
2. **Names and results** (signed history API, read-only key): for each listed market, its
   description, line, match and start time, and each outcome's result.
3. **Screen**: stream the trade files again, split each market's trades into before the start
   and after it, and report takers' and makers' returns with intervals that resample games.

Everything runs on GitHub Actions, started by hand (`collect` workflow). Nothing is scheduled.

## Status

18 Dec 2026

- **Index: done.** 136 daily files (3 Aug to 16 Dec 2026), 93 million trade rows. Summary in
  `data/summary/`, the lookup list in `data/index/`.
- **Names and results: running.** The lookups run from a temporary branch of
  manulbets-web/goalie_saves, which holds the read-only Novig key, at about 4.6 a second (Novig
  allows the key about 5). About 82,000 college basketball markets come first, men's and women's
  largest markets in turn, then 26,500 sampled markets from other leagues: roughly 6.5 hours.
- **Screen: built.** Tested on tennis, whose lookups were already made in
  manulbets-web/tennisModel and are copied in as `data/history/seed_tennis/`.
  `reports/screen.md` is **partial** until the lookups finish: so far it holds only the 1,600
  largest men's college basketball markets (moneylines and main lines).

## What the index shows for college basketball

Takers' stake on straight bets, 28 Oct to 16 Dec 2026:

| | men (NCAAB) | women (NCAAWB) |
|---|---|---|
| all markets | $235.0M on 74,685 markets | $4.2M on 7,033 markets |
| moneyline | $95.1M | $3.1M |
| spread (all lines) | $72.1M | $0.55M |
| total (all lines) | $63.9M | $0.56M |
| first-half total, spread, moneyline | $2.1M, $1.0M, $0.4M | almost none |
| team totals | $0.35M | almost none |

Men's spreads and totals are spread over many alternate lines: half the spread stake sits on
1,332 of 29,029 markets, and the median market has about $350 staked in 8 trades. Women's
volume is small but growing, from about $0.1M a week in early November to $1.3M a week in December.

## Run

Actions, `collect` workflow, by hand: `index` (new days), `history` (lookups; set `chain` to
`true` to let it continue until done), `cells`, then `python scripts/report.py`.
