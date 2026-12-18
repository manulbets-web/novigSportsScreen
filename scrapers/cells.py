"""Pass B: every straight trade on a looked-up market, added up by outcome, side and time to start.

Streams the public daily trade files again. A trade has two rows: the taker's (the outcome the
taker bought, what it cost, how many contracts) and the maker's (the other outcome, its cost).
A contract pays 1 if its outcome wins, so a row's profit is qty x result - cost; adding rows up
keeps everything needed for returns without storing trades.

One row per outcome, side (TAKER/MAKER), time bucket and stake bucket: trades, cost, contracts.
Time buckets, from the event's start time in Novig's history:
    0 in play (at or after the start)   1 last 15 minutes   2 15-60 minutes   3 1-6 hours
    4 6-24 hours                        5 more than a day before
Stake buckets (the row's cost): 0 under $25, 1 $25-250, 2 $250 and over.
-> data/cells/part-<shard>.parquet (rebuilt whole each run)

    python scrapers/cells.py --shard 0 --shards 6
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import pathlib
import sys
import time
import urllib.error
import urllib.request

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from screen.history import load  # noqa: E402

URL = "https://data.novig.com/reporting/trade-data/{day}/trades.csv"
UA = "novigSportsScreen-research/0.1"
FIRST_DAY = "2026-08-03"
LEAD_EDGES = np.array([0, 15 * 60, 3600, 6 * 3600, 24 * 3600])      # seconds before the start
STAKE_EDGES = np.array([25.0, 250.0])
OUT = pathlib.Path("data/cells")
DT = {"outcomeId": str, "marketId": str, "league": str, "marketType": str, "tradeType": str, "side": str, "contractSeries": str}


def bucket(ch: pd.DataFrame, start_of: pd.Series) -> pd.DataFrame:
    s = ch[ch.tradeType.eq("STRAIGHT") & (ch.qty > 0)]
    st = s.outcomeId.map(start_of)
    s = s[st.notna()].copy()
    if not len(s):
        return pd.DataFrame()
    st = st[st.notna()].astype("int64").values
    ts = pd.to_datetime(s.timestamp, utc=True, errors="coerce")
    ok = ts.notna().values & (st > 0)
    s, st, ts = s[ok], st[ok], ts[ok]
    lead = st - ts.dt.tz_localize(None).astype("datetime64[s]").astype("int64").values
    s["lead_b"] = np.where(lead <= 0, 0, np.searchsorted(LEAD_EDGES, lead, side="left")).astype("int8")
    s["stake_b"] = np.searchsorted(STAKE_EDGES, s.cost.values, side="right").astype("int8")
    g = s.groupby(["outcomeId", "side", "lead_b", "stake_b"])
    return pd.DataFrame({"n": g.size(), "cost": g.cost.sum(), "qty": g.qty.sum()}).reset_index()


def scan(src, start_of):
    parts = [bucket(ch, start_of) for ch in pd.read_csv(src, chunksize=400_000, dtype=DT)]
    parts = [p for p in parts if len(p)]
    return pd.concat(parts) if parts else pd.DataFrame()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--shards", type=int, default=1)
    ap.add_argument("--start", default=FIRST_DAY)
    ap.add_argument("--local", default="", help="read <dir>/<day>.csv.gz instead of the web (tests)")
    a = ap.parse_args()
    t0 = time.time()
    h = load()
    h = h[h.start > 0]
    start_of = pd.Series(h.start.values, index=h.outcome_id.values)
    print(f"{len(start_of):,} outcomes with a start time", flush=True)
    today = dt.datetime.now(dt.timezone.utc).date()
    days = [str(d.date()) for d in pd.date_range(a.start, today - dt.timedelta(days=1))]
    block = -(-len(days) // a.shards)
    mine = [d for i, d in enumerate(days) if i // block == a.shard]
    parts = []
    for day in mine:
        t1 = time.time()
        if a.local:
            f = pathlib.Path(a.local) / f"{day}.csv.gz"
            if not f.exists():
                continue
            p = scan(f, start_of)
        else:
            req = urllib.request.Request(URL.format(day=day), headers={"User-Agent": UA})
            try:
                with urllib.request.urlopen(req, timeout=600) as resp:
                    p = scan(resp, start_of)
            except urllib.error.HTTPError as e:
                if e.code in (403, 404):
                    print(day, "no file", flush=True)
                    continue
                raise
        if len(p):
            parts.append(p)
        print(day, f"{len(p):,} cells, {time.time() - t1:.0f}s", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"part-{a.shard}.parquet"
    if parts:
        c = pd.concat(parts).groupby(["outcomeId", "side", "lead_b", "stake_b"], as_index=False).agg(
            n=("n", "sum"), cost=("cost", "sum"), qty=("qty", "sum")).rename(columns={"outcomeId": "outcome_id"})
        c.to_parquet(out, index=False, compression="zstd")
        print(f"{len(c):,} cells, {c.n.sum():,} trade rows, {(time.time() - t0) / 60:.1f} min", flush=True)
    elif out.exists():
        out.unlink()


if __name__ == "__main__":
    main()
