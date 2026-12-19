"""Every straight taker trade made before the start on every looked-up Novig market, all leagues.

For price-quality measures (closing line value, crowd rank of the price) that need each trade's
price and time.  Streams the public daily trade files and keeps, for outcomes with a start time
in data/history/, taker rows before that start:
  data/extract/all/pre-<shard>.parquet   ts (unix seconds), outcome_id, cost, qty
The maker's side of a trade is the other outcome at qty - cost.

    python scrapers/extract_all.py --shard 0 --shards 6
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
FIRST_DAY = "2026-08-03"
DT = {"outcomeId": str, "marketId": str, "league": str, "marketType": str, "tradeType": str, "side": str, "contractSeries": str}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--shards", type=int, default=1)
    a = ap.parse_args()
    h = load()
    h = h[h.start > 0]
    start_of = pd.Series(h.start.values, index=h.outcome_id.values)
    start_of = start_of[~start_of.index.duplicated()]
    today = dt.datetime.now(dt.timezone.utc).date()
    days = [str(d.date()) for d in pd.date_range(FIRST_DAY, today - dt.timedelta(days=1))]
    block = -(-len(days) // a.shards)
    mine = [d for i, d in enumerate(days) if i // block == a.shard]
    print(f"{len(start_of):,} outcomes; {len(mine)} days", flush=True)
    out = []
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
            for ch in pd.read_csv(resp, chunksize=400_000, dtype=DT, usecols=["timestamp", "outcomeId", "tradeType", "cost", "qty", "side"]):
                s = ch[ch.tradeType.eq("STRAIGHT") & ch.side.eq("TAKER") & (ch.qty > 0) & ch.outcomeId.isin(start_of.index)]
                if not len(s):
                    continue
                ts = pd.to_datetime(s.timestamp, utc=True, errors="coerce")
                s = s.assign(ts=ts.dt.tz_localize(None).astype("datetime64[s]").astype("int64"))[ts.notna().values]
                s = s[s.ts.values < s.outcomeId.map(start_of).values]
                out.append(s[["ts", "outcomeId", "cost", "qty"]])
                k += len(s)
        print(day, f"{k:,} rows, {time.time() - t1:.0f}s", flush=True)
    d = pathlib.Path("data/extract/all")
    d.mkdir(parents=True, exist_ok=True)
    if out:
        o = pd.concat(out).rename(columns={"outcomeId": "outcome_id"})
        o["outcome_id"] = o.outcome_id.astype("category")
        o = o.astype({"cost": "float32", "qty": "float32"})
        o.to_parquet(d / f"pre-{a.shard}.parquet", index=False, compression="zstd")
        print(f"{len(o):,} rows written", flush=True)


if __name__ == "__main__":
    main()
