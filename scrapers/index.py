"""Pass A: what trades on Novig, by league and market type, from the public daily trade files.

data.novig.com/reporting/trade-data/<YYYY-MM-DD>/trades.csv holds every Novig trade of the day,
all sports, with IDs only (no names, no start times, no results). This pass streams each day and
keeps two small things:

  data/summary/by_day.csv     per day, league, market type and trade type: rows, markets,
                              takers' stake
  data/index/part-*.parquet   one row per market and day for the markets kept as the lookup
                              frame: every market of the TARGET leagues, and a fixed 1-in-N
                              sample (by an MD5 hash of the market ID) of every other league.
                              Straight trades only: taker trades, stake, contracts, first and
                              last trade time, and the last traded outcome and price.

Resumable (data/index/days_done.csv); days are split across runners with --shard.

    python scrapers/index.py --shard 0 --shards 6
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import pathlib
import time
import urllib.error
import urllib.request

import numpy as np
import pandas as pd

URL = "https://data.novig.com/reporting/trade-data/{day}/trades.csv"
UA = "novigSportsScreen-research/0.1"
FIRST_DAY = "2026-08-03"
TARGET = {"NCAAB", "NCAAWB"}
SAMPLE_1_IN = 20
OUT = pathlib.Path("data")


def keep_market(market_id: str, league: str) -> bool:
    return league in TARGET or int(hashlib.md5(market_id.encode()).hexdigest()[:8], 16) % SAMPLE_1_IN == 0


def scan_day(day: str):
    req = urllib.request.Request(URL.format(day=day), headers={"User-Agent": UA})
    try:
        resp = urllib.request.urlopen(req, timeout=600)
    except urllib.error.HTTPError as e:
        if e.code in (403, 404):
            return None
        raise
    summ, parts, cols, n = [], [], None, 0
    with resp:
        for ch in pd.read_csv(resp, chunksize=400_000, dtype={"outcomeId": str, "marketId": str, "league": str, "marketType": str,
                                                              "tradeType": str, "side": str, "contractSeries": str}):
            if cols is None:
                cols = list(ch.columns)
            n += len(ch)
            ch["league"] = ch.league.fillna("")
            ch["marketType"] = ch.marketType.fillna("")
            tk = ch.side.eq("TAKER")
            g = ch.assign(taker_cost=np.where(tk, ch.cost, 0.0)).groupby(["league", "marketType", "tradeType"], dropna=False)
            summ.append(pd.DataFrame({"rows": g.size(), "taker_stake": g.taker_cost.sum(),
                                      "markets": g.marketId.nunique()}).reset_index())
            s = ch[ch.tradeType.eq("STRAIGHT") & tk & ch.marketId.notna() & (ch.qty > 0)]
            if not len(s):
                continue
            um = s[["marketId", "league"]].drop_duplicates("marketId")
            kept = {m for m, lg in zip(um.marketId.values, um.league.values) if keep_market(m, lg)}
            s = s[s.marketId.isin(kept)].copy()
            if not len(s):
                continue
            s["ts"] = pd.to_datetime(s.timestamp, utc=True, errors="coerce").dt.tz_localize(None).astype("datetime64[s]").astype("int64")
            s = s.sort_values("ts")
            gm = s.groupby("marketId")
            a = pd.DataFrame({"league": gm.league.first(), "market_type": gm.marketType.first(), "n": gm.size(),
                              "stake": gm.cost.sum(), "qty": gm.qty.sum(), "first_ts": gm.ts.min(), "last_ts": gm.ts.max(),
                              "last_outcome": gm.outcomeId.last(), "last_cost": gm.cost.last(), "last_qty": gm.qty.last()}).reset_index()
            parts.append(a)
    summ = pd.concat(summ).groupby(["league", "marketType", "tradeType"], dropna=False).agg(
        rows=("rows", "sum"), taker_stake=("taker_stake", "sum"), markets=("markets", "max")).reset_index() if summ else pd.DataFrame()
    if parts:
        p = pd.concat(parts).sort_values("last_ts")
        gm = p.groupby("marketId")
        idx = pd.DataFrame({"league": gm.league.first(), "market_type": gm.market_type.first(), "n": gm.n.sum(), "stake": gm.stake.sum(),
                            "qty": gm.qty.sum(), "first_ts": gm.first_ts.min(), "last_ts": gm.last_ts.max(),
                            "last_outcome": gm.last_outcome.last(), "last_cost": gm.last_cost.last(), "last_qty": gm.last_qty.last()}).reset_index()
    else:
        idx = pd.DataFrame()
    return n, cols, summ, idx


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--shards", type=int, default=1)
    ap.add_argument("--start", default=FIRST_DAY)
    ap.add_argument("--max-minutes", type=float, default=300)
    ap.add_argument("--max-days", type=int, default=0)
    a = ap.parse_args()
    t0 = time.time()
    (OUT / "index").mkdir(parents=True, exist_ok=True)
    (OUT / "summary").mkdir(parents=True, exist_ok=True)
    done_path = OUT / "index" / f"days_done_{a.shard}.csv"
    done = set()
    for f in (OUT / "index").glob("days_done_*.csv"):
        done |= set(pd.read_csv(f, dtype=str).day)
    today = dt.datetime.now(dt.timezone.utc).date()
    days = [str(d.date()) for d in pd.date_range(a.start, today - dt.timedelta(days=1))]
    # contiguous blocks per shard, so a market's days mostly land in one part
    block = -(-len(days) // a.shards)
    mine = [d for i, d in enumerate(days) if i // block == a.shard and d not in done]
    if a.max_days:
        mine = mine[-a.max_days:]
    print(f"{len(days)} days in all; {len(mine)} to scan in shard {a.shard} of {a.shards}", flush=True)
    run = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S")
    idxs, summs, rows_done = [], [], []
    for day in mine:
        if (time.time() - t0) / 60 > a.max_minutes:
            print("time budget reached", flush=True)
            break
        t1 = time.time()
        r = scan_day(day)
        if r is None:
            print(day, "no file", flush=True)
            if (today - dt.date.fromisoformat(day)).days > 3:   # a recent day may only be late
                rows_done.append({"day": day, "rows": 0, "kept_markets": 0})
            continue
        n, cols, summ, idx = r
        if len(summ):
            summs.append(summ.assign(day=day))
        if len(idx):
            idxs.append(idx.assign(day=day))
        rows_done.append({"day": day, "rows": n, "kept_markets": len(idx)})
        print(day, f"{n:,} rows, {len(idx):,} markets kept, {time.time() - t1:.0f}s", flush=True)
        if not (OUT / "trade_columns.txt").exists() and cols:
            (OUT / "trade_columns.txt").write_text("\n".join(cols) + "\n")
    if idxs:
        pd.concat(idxs, ignore_index=True).to_parquet(OUT / "index" / f"part-{a.shard}-{run}.parquet", index=False, compression="zstd")
    if summs:
        pd.concat(summs, ignore_index=True).to_csv(OUT / "summary" / f"by_day-{a.shard}-{run}.csv", index=False)
    if rows_done:
        old = pd.read_csv(done_path, dtype=str) if done_path.exists() else pd.DataFrame()
        pd.concat([old, pd.DataFrame(rows_done).astype(str)], ignore_index=True).to_csv(done_path, index=False)
    print(f"done: {len(rows_done)} days, {(time.time() - t0) / 60:.0f} min", flush=True)


if __name__ == "__main__":
    main()
