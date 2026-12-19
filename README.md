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
- **Names and results: done.** 108,265 markets and 7,509 events: college basketball in full
  (74,685 men's and 7,033 women's markets) and a 1-in-20 sample of every other league. The
  lookups ran from a temporary branch of manulbets-web/goalie_saves, which holds the read-only
  Novig key (Novig allows it about 5 lookups a second); that branch is empty again.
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

## Other leagues (1-in-20 sample of markets, before the start)

No league's takers lose or win clearly overall. Of 52 league-and-market cells with enough games,
7 have a 90% interval that excludes zero, where about 5 would by chance, so each needs a full
lookup before it is believed:

| league and market | games | takers' return (90% interval) | stake, scaled to the full league |
|---|---|---|---|
| NFL first touchdown scorer | 125 | -18.8% (-23.7 to -14.4) | $9.2M |
| NFL receptions | 174 | -14.7% (-22.1 to -6.8) | $21.6M |
| MLB spread | 197 | -19.3% (-28.3 to -6.8) | $21.4M |
| MLB total bases | 272 | -11.9% (-21.3 to -2.2) | $1.3M |
| MLB first-half total | 67 | -35.1% (-57.1 to -8.8) | $2.3M |
| NBA rebounds | 343 | +8.8% (+1.7 to +15.4) | $15.4M |
| NFL rushing and receiving yards | 68 | +28.9% (+0.3 to +50.1) | $0.5M |

The Answer Key follow-up (first-half and team-total trades priced one by one) is in
manulbets-web/cbb-line-movement, `data/analysis/NOVIG_TRADES.md`; its trade extract comes from
`scrapers/extract.py` here.

## Crowd rank of the price (CRV) against closing line value (CLV)

`scrapers/extract_all.py` pulls every pre-start taker trade on every looked-up market (5.8 million,
all leagues); `screen/crv.py` scores every position (each trade's taker and maker) by CRV, the share
of other contracts on the same outcome bought at a worse price, and by CLV against a two-sided
closing mid; `scripts/crv_report.py` writes `reports/crv.md` and `reports/crv/*.json`.

Findings (18 Dec 2026, before fees):

- Out of sample, a bettor type's average CRV on half the games predicted its ROI on the other half
  about as well as its CLV (rank correlation 0.09 each for takers); past ROI predicted nothing (0.01).
- CRV is much steadier across halves (0.65 against 0.47), so it settles with fewer bets, and it can
  score 97% of positions against 63% for CLV, which needs a recent close.
- Where closes were wide (over 3c) or in halves and team totals, the close forecast results no better
  than the crowd's average price, and CRV did at least as well as CLV. Where the line moved more than
  5c, the close was clearly the better forecast and CLV predicted better.
- CRV cannot see the side picked: every outcome's CRV averages 0.5. Most of takers' losses in
  alternate lines, halves and team totals, and props come from the side, not the price.
- "ROI by CRV decile" is not evidence: on one outcome CRV is price reversed, so better-ranked
  positions always earned more. Every test here scores on different games from the results.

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
