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

- **Index: done.** 136 daily files (3 Aug to 16 Dec 2026), 93 million trade rows.
- **Names and results:** college basketball complete (74,682 men's and 7,033 women's markets).
  The 1-in-20 sample of other leagues is still being looked up, from a temporary branch of
  manulbets-web/goalie_saves, which holds the read-only Novig key (Novig allows it about 5
  lookups a second).
- **Screen:** `reports/screen.md` (all leagues; unfinished ones limited to the unbiased set, see
  `complete_cutoffs` in `screen/history.py`), `reports/calib_*.md` (are traded prices right, by
  price band), `reports/detail_NCAAB_first_half.md`.

## Findings for college basketball (28 Oct to 16 Dec 2026, before the start, before fees)

Rule set beforehand: a market is worth modelling if one side loses 3% or more with a 90% interval
that excludes zero, in both months, with enough stake to get filled.

| men's market | takers' stake | takers' return (90% interval) | verdict |
|---|---|---|---|
| spread | $56.3M | -1.2% (-3.1 to +0.6) | no |
| total | $47.7M | -1.3% (-3.2 to +0.7) | no |
| moneyline | $33.9M | -0.9% (-3.0 to +1.0) | no |
| first-half total | $1.98M | -1.7% (-5.2 to +1.6) | no |
| **first-half spread** | $0.91M | **-9.6% (-13.9 to -5.0)** | passes; edge is the makers' |
| **first-half moneyline** | $0.39M | **-11.7% (-18.5 to -4.2)** | passes; edge is the makers' |
| team total | $0.33M | -5.7% (-12.3 to +1.2) | no (interval, size) |

- First-half spread takers lost in each of the seven weeks; they pay 52c on average and win 47%.
  Makers on first-half spreads and moneylines made $133,000 between them on $1.21M.
- Alternate full-game lines: spread within 2 points of the main line -2.6% (-5.0 to -0.4),
  2.5 to 5 points -3.5% (-7.6 to +0.4); totals within noise. Below the bar.
- Takers more than a day before the start made +5.9% (+0.3 to +11.1) on $0.88M, +5.8% and +5.9%
  in the two months. Weak, and it needs a better number than Novig's early price.
- Small moneyline favourites lost more than priced this season; five earlier seasons of
  sportsbook closing lines (10,756 games) show no such bias, so it is not counted.
- Women's: only $0.50M staked before the start in seven weeks (about $530 a game); nine tenths
  of women's volume is in play. Longshot buyers lose heavily, but there is no room to bet.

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
