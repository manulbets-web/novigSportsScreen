"""Trade-level detail for one league, for pricing tests: every pre-start taker trade on the small
markets, and the price path of the main markets.

Streams the public daily trade files once more and keeps, for the league's looked-up markets,
takers' rows before the event's start time:
  data/extract/<league>/trades-<shard>.parquet   one row per trade on the DETAIL market types
                                                 (first-half markets and team totals):
                                                 ts, outcome_id, cost, qty
  data/extract/<league>/paths-<shard>.parquet    the FULL market types (spread, total, moneyline)
                                                 added up by outcome and 10-minute bucket:
                                                 bucket (unix seconds), outcome_id, n, cost, qty
The maker's side of a trade is the other outcome at qty - cost.

    python scrapers/extract.py --league NCAAB --shard 0 --shards 6
"""
from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import sys
import time
import urllib.error
import urllib.request

import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from screen.history import load  # noqa: E402

URL = "https://data.novig.com/reporting/trade-data/{day}/trades.csv"
UA = "novigSportsScreen-research/0.1"
DETAIL = {"SPREAD_1H", "MONEY_1H", "TOTAL_1H", "TEAM_TOTAL", "TEAM_TOTAL_1H"}
FULL = {"SPREAD", "TOTAL", "MONEY"}
BUCKET = 600
DT = {"outcomeId": str, "marketId": str, "league": str, "marketType": str, "tradeType": str, "side": str, "contractSeries": str}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--league", default="NCAAB")
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--shards", type=int, default=1)
    a = ap.parse_args()
    h = load()
    h = h[(h.league == a.league) & (h.start > 0) & h.market_type.isin(DETAIL | FULL)]
    start_of = pd.Series(h.start.values, index=h.outcome_id.values)
    detail = set(h.outcome_id[h.market_type.isin(DETAIL)])
    first = pd.to_datetime(h.start.min(), unit="s").date() - dt.timedelta(days=10)
    today = dt.datetime.now(dt.timezone.utc).date()
    days = [str(d.date()) for d in pd.date_range(first, today - dt.timedelta(days=1))]
    block = -(-len(days) // a.shards)
    mine = [d for i, d in enumerate(days) if i // block == a.shard]
    print(f"{len(start_of):,} outcomes, {len(detail):,} of them detail; {len(mine)} days from {mine[0] if mine else ''}", flush=True)
    tr, pa = [], []
    for day in mine:
        t1 = time.time()
        req = urllib.request.Request(URL.format(day=day), headers={"User-Agent": UA})
        try:
            resp = urllib.request.urlopen(req, timeout=600)
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):
                continue
            raise
        k = 0
        with resp:
            for ch in pd.read_csv(resp, chunksize=400_000, dtype=DT):
                s = ch[ch.tradeType.eq("STRAIGHT") & ch.side.eq("TAKER") & (ch.qty > 0) & ch.outcomeId.isin(start_of.index)]
                if not len(s):
                    continue
                ts = pd.to_datetime(s.timestamp, utc=True, errors="coerce")
                s = s.assign(ts=ts.dt.tz_localize(None).astype("datetime64[s]").astype("int64"))[ts.notna().values]
                s = s[s.ts.values < s.outcomeId.map(start_of).values]
                d = s[s.outcomeId.isin(detail)]
                tr.append(d[["ts", "outcomeId", "cost", "qty"]])
                f = s[~s.outcomeId.isin(detail)]
                g = f.assign(bucket=f.ts // BUCKET * BUCKET).groupby(["bucket", "outcomeId"])
                pa.append(pd.DataFrame({"n": g.size(), "cost": g.cost.sum(), "qty": g.qty.sum()}).reset_index())
                k += len(s)
        print(day, f"{k:,} rows, {time.time() - t1:.0f}s", flush=True)
    out = pathlib.Path("data/extract") / a.league
    out.mkdir(parents=True, exist_ok=True)
    if tr:
        pd.concat(tr).rename(columns={"outcomeId": "outcome_id"}).to_parquet(out / f"trades-{a.shard}.parquet", index=False, compression="zstd")
    if pa:
        p = pd.concat(pa).groupby(["bucket", "outcomeId"], as_index=False).agg(n=("n", "sum"), cost=("cost", "sum"), qty=("qty", "sum"))
        p.rename(columns={"outcomeId": "outcome_id"}).to_parquet(out / f"paths-{a.shard}.parquet", index=False, compression="zstd")


if __name__ == "__main__":
    main()
