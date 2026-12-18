"""Load the looked-up markets, outcomes and events (data/history/*/), one row per outcome."""
from __future__ import annotations

import glob

import numpy as np
import pandas as pd


def _read(name: str) -> pd.DataFrame:
    fs = sorted(glob.glob(f"data/history/*/{name}.csv.gz"))
    if not fs:
        return pd.DataFrame()
    return pd.concat([pd.read_csv(f, dtype=str) for f in fs], ignore_index=True)


def load() -> pd.DataFrame:
    """One row per outcome: outcome_id, market_id, event_id, league, market_type, strike, side, name,
    y (1 won, 0 lost, NaN otherwise), void (paid at a fair value), start (unix seconds), description."""
    m, o, e = _read("markets"), _read("outcomes"), _read("events")
    if not len(m):
        return pd.DataFrame()
    m = m.drop_duplicates("market_id", keep="last")
    o = o.drop_duplicates("outcome_id", keep="last")
    e = e.drop_duplicates("event_id", keep="last")
    d = o.merge(m[["market_id", "event_id", "market_type", "strike", "status", "description", "fee_charged", "fee_pregame",
                   "fee_live"]].rename(columns={"status": "market_status", "description": "market_desc"}), on="market_id", how="left")
    d = d.merge(e[["event_id", "league", "sport", "starts_utc", "description", "status"]].rename(
        columns={"description": "event_desc", "status": "event_status"}), on="event_id", how="left")
    num = pd.to_numeric(d.status, errors="coerce")
    d["y"] = np.where(d.status.eq("WIN"), 1.0, np.where(d.status.eq("LOSS"), 0.0, np.nan))
    d["void"] = num.notna()
    d["void_value"] = num
    st = pd.to_datetime(d.starts_utc, utc=True, errors="coerce")
    d["start"] = (st.dt.tz_localize(None).astype("datetime64[s]").astype("int64")).where(st.notna(), -1)
    d["strike"] = pd.to_numeric(d.strike, errors="coerce")
    return d


def complete_cutoffs(h: pd.DataFrame) -> dict:
    """While lookups are unfinished, which markets can be analysed without bias.

    Markets are looked up largest total stake first, and total stake includes in-play trading.
    A small market that has been looked up is therefore one that traded heavily in play, which
    means the game finished near its line: its pre-start prices then look badly wrong when they
    were not. For each league this gives the largest total stake among markets not yet looked
    up; any market whose PRE-START stake is at least that was certain to be looked up whatever
    happened in play. 0 once a league is complete."""
    i = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob("data/index/part-*.parquet"))], ignore_index=True)
    m = i.groupby("marketId").agg(league=("league", "first"), stake=("stake", "sum"))
    left = m[~m.index.isin(set(h.market_id))]
    cut = left.groupby("league").stake.max()
    return cut[cut >= 50].to_dict()          # a few dollars on markets Novig no longer answers for is not "unfinished"


def keep_complete(d: pd.DataFrame, cut: dict) -> pd.DataFrame:
    """Rows of d (cells joined to outcomes) on markets whose pre-start takers' stake reaches the league's cutoff."""
    pre = d[(d.lead_b > 0) & (d.side == "TAKER")].groupby("market_id").cost.sum()
    need = d.league.map(cut).fillna(0.0)
    return d[d.market_id.map(pre).fillna(0.0).values >= need.values]
