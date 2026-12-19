"""Crowd rank of the price (CRV) and closing line value (CLV) for every pre-start Novig position.

Every trade on a two-outcome market makes two positions: the taker bought one outcome at price p,
and the maker on the other side bought the other outcome at 1 - p, for the same number of
contracts.  Each outcome therefore has a tape of prints: every price at which anyone acquired it
before the start, by taking or by making.

  CRV  the share of the OTHER contracts on the same outcome's pre-start tape that were acquired at
       a worse (higher) price, counting ties as half.  0.5 is the typical price; 1.0 is the best
       price anyone got; 0 the worst.  It needs no closing price and is bounded.
  CLV  closing mid minus the price paid, in probability points (cents per $1 contract).  The
       closing mid comes from the last takers' prices on both outcomes before the start:
       mid = (ask_A + 1 - ask_B) / 2, where ask_X is the contract-weighted price of the last 5
       taker trades on X; width = ask_A + ask_B - 1.  A close is "valid" when both sides traded in
       the last 3 hours before the start; otherwise CLV is missing.

Inputs: data/extract/all/pre-*.parquet (scrapers/extract_all.py) and data/history/ (results).
"""
from __future__ import annotations

import glob

import numpy as np
import pandas as pd

from .history import load

LAST_K = 5                 # taker trades per side that make the closing (and opening) ask
CLOSE_MAX_AGE = 3 * 3600   # a close older than this is not used for CLV
MIN_PRINTS = 10            # outcomes with fewer prints on their tape get no CRV
TENNIS = {"ATP", "WTA"}
TEAM = {"NCAAB", "NBA", "NFL", "NCAAF", "NHL", "MLB", "WNBA", "NCAAWB", "KBO"}
HALF = ("_1H", "TEAM_TOTAL", "FIRST_INNING", "FIRST_SET", "FIRST_PERIOD", "FIRST_QUARTER", "_1Q", "_1P", "_F5")
CLASSES = ["Main lines", "Alternate lines", "Halves and team totals", "Player props", "Tennis", "Soccer, UFC, golf, esports"]


def market_class(league: str, mtype: str, is_main: bool) -> str:
    if league in TENNIS:
        return "Tennis"
    if league not in TEAM:
        return "Soccer, UFC, golf, esports"
    if mtype in ("MONEY", "SPREAD", "TOTAL"):
        return "Main lines" if (mtype == "MONEY" or is_main) else "Alternate lines"
    if any(k in mtype for k in HALF):
        return "Halves and team totals"
    return "Player props"


def _ask_by_outcome(oc, ts, cost, qty, n_out, last: bool):
    """Contract-weighted price of the last (or first) LAST_K taker trades on each outcome, and the
    time of the oldest (newest) of them."""
    order = np.lexsort(((-ts if last else ts), oc))
    o_s = oc[order]
    first = np.r_[True, o_s[1:] != o_s[:-1]]
    grp_start = np.maximum.accumulate(np.where(first, np.arange(len(o_s)), 0))
    rank = np.arange(len(o_s)) - grp_start
    keep = order[rank < LAST_K]
    c = np.bincount(oc[keep], weights=cost[keep], minlength=n_out)
    q = np.bincount(oc[keep], weights=qty[keep], minlength=n_out)
    t = pd.Series(ts[keep]).groupby(oc[keep]).agg("min" if last else "max")
    tt = np.full(n_out, np.nan)
    tt[t.index.values] = t.values
    with np.errstate(invalid="ignore", divide="ignore"):
        return c / q, tt


def build() -> pd.DataFrame:
    h = load().drop_duplicates("outcome_id").reset_index(drop=True)
    n_out = len(h)
    oidx = pd.Index(h.outcome_id)
    # the other outcome of each outcome's market
    mk = h.market_id.values
    order = np.argsort(mk, kind="stable")
    other = np.full(n_out, -1)
    ms, idx = mk[order], order
    same_next = ms[1:] == ms[:-1]
    pair = np.where(same_next)[0]
    other[idx[pair]] = idx[pair + 1]
    other[idx[pair + 1]] = idx[pair]

    parts = []
    for f in sorted(glob.glob("data/extract/all/pre-*.parquet")):
        d = pd.read_parquet(f)
        codes = oidx.get_indexer(d.outcome_id.cat.categories)[d.outcome_id.cat.codes.values]
        parts.append(pd.DataFrame({"oc": codes.astype("int32"), "ts": d.ts.values.astype("int64"),
                                   "cost": d.cost.values.astype("float64"), "qty": d.qty.values.astype("float64")}))
    t = pd.concat(parts, ignore_index=True)
    t = t[(t.oc >= 0) & (t.qty > 0) & (t.cost > 0) & (t.cost < t.qty)]
    t = t[other[t.oc.values] >= 0].reset_index(drop=True)
    oc, ts, cost, qty = t.oc.values, t.ts.values, t.cost.values, t.qty.values

    # closing and opening asks, then mid and width per outcome
    c_ask, c_t = _ask_by_outcome(oc, ts, cost, qty, n_out, True)
    o_ask, _ = _ask_by_outcome(oc, ts, cost, qty, n_out, False)
    oth = np.where(other >= 0, other, 0)
    close_mid = (c_ask + 1 - c_ask[oth]) / 2
    close_width = c_ask + c_ask[oth] - 1
    start = h.start.values.astype("float64")
    close_age = start - np.fmin(c_t, c_t[oth])
    open_mid = (o_ask + 1 - o_ask[oth]) / 2
    close_ok = close_mid.copy()
    close_ok[~(close_age <= CLOSE_MAX_AGE)] = np.nan

    # main strike per event and market type: the strike with the most pre-start stake
    stake_o = np.bincount(oc, weights=cost, minlength=n_out)
    hh = h[["event_id", "market_type", "strike"]].assign(stake=stake_o)
    ms_ = hh.groupby(["event_id", "market_type", "strike"]).stake.sum().reset_index().sort_values("stake").drop_duplicates(
        ["event_id", "market_type"], keep="last").rename(columns={"strike": "main_strike"}).drop(columns="stake")
    hh = hh.merge(ms_, on=["event_id", "market_type"], how="left")
    is_main = ((hh.strike == hh.main_strike) | (h.market_type == "MONEY")).values
    cls = np.array([market_class(lg, mt, im) for lg, mt, im in zip(h.league.values, h.market_type.values, is_main)])

    # positions: taker on oc at p, maker on the other outcome at 1 - p
    n = len(t)
    p = cost / qty
    P = pd.DataFrame({
        "trade": np.concatenate([np.arange(n), np.arange(n)]).astype("int32"),
        "oc": np.concatenate([oc, other[oc]]).astype("int32"),
        "maker": np.repeat(np.array([0, 1], dtype="int8"), n),
        "price": np.concatenate([p, 1 - p]),
        "qty": np.concatenate([qty, qty]),
        "ts": np.concatenate([ts, ts]),
    })

    # CRV on each outcome's tape, excluding the position itself
    o2, px, q2 = P.oc.values.astype("int64"), np.round(P.price.values * 10000).astype("int64"), P.qty.values
    key = o2 * 20001 + px
    srt = np.argsort(key, kind="stable")
    ks = key[srt]
    uniq, inv = np.unique(ks, return_inverse=True)
    q_lvl = np.bincount(inv, weights=q2[srt])
    lvl_out = uniq // 20001
    cs = np.cumsum(q_lvl)
    first = np.r_[True, lvl_out[1:] != lvl_out[:-1]]
    before = np.where(first, cs - q_lvl, 0)
    before = np.maximum.accumulate(np.where(first, np.arange(len(uniq)), 0))   # index of the outcome's first level
    cum = cs - (cs[before] - q_lvl[before])
    Q = np.bincount(o2, weights=q2, minlength=n_out)
    nprint = np.bincount(o2, minlength=n_out)
    lv = np.empty(len(P), dtype=np.int64)
    lv[srt] = inv
    worse = Q[o2] - cum[lv]
    ties = q_lvl[lv] - q2
    with np.errstate(invalid="ignore", divide="ignore"):
        crv = (worse + 0.5 * ties) / (Q[o2] - q2)
    crv[(nprint[o2] < MIN_PRINTS) | ((Q[o2] - q2) <= 0)] = np.nan
    P["crv"] = crv

    ev_codes, ev_uniq = pd.factorize(h.event_id)
    P["event"] = ev_codes[o2].astype("int32")
    P["league"] = pd.Categorical(h.league.values[o2])
    P["market_type"] = pd.Categorical(h.market_type.values[o2])
    P["cls"] = pd.Categorical(cls[o2], categories=CLASSES)
    P["y"] = h.y.values[o2]
    P["start"] = start[o2]
    P["close_mid"] = close_ok[o2]
    P["close_width"] = close_width[o2]
    P["close_age"] = close_age[o2]
    P["clv"] = P.close_mid - P.price
    P["move"] = np.abs(close_mid[o2] - open_mid[o2])
    P["lead_min"] = (P.start - P.ts) / 60
    P = P[P.y.isin([0.0, 1.0])].reset_index(drop=True)
    P["cost"] = P.qty * P.price
    P["profit"] = P.qty * (P.y - P.price)
    return P
