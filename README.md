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

18 Dec 2026: step 1 running.
