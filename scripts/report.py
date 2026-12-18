"""The screen: what takers and makers made on Novig, by league, market type and time to start.

Reads data/cells/ (scrapers/cells.py) and data/history/ (scrapers/history.py).
A row's profit is contracts x result - cost; a return is profit / cost summed over rows.
Intervals resample events (games), 90%, since trades in one game share one result.
Novig is an exchange: before fees takers' profit is makers' loss, so each maker figure is
the taker figure turned over and rescaled by stake.
-> reports/screen.md, reports/screen.json

    python scripts/report.py [--leagues NCAAB NCAAWB]
"""
from __future__ import annotations

import argparse
import glob
import json
import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from screen.history import complete_cutoffs, keep_complete, load  # noqa: E402

LEAD = {0: "in play", 1: "last 15 min", 2: "15-60 min", 3: "1-6 h", 4: "6-24 h", 5: "over a day"}
STAKE = {0: "under $25", 1: "$25-250", 2: "$250 and over"}
SAMPLE_1_IN = 20
REPS = 2000
RNG = np.random.default_rng(7)


def ret(d: pd.DataFrame, reps: int = REPS) -> dict:
    """Return on stake with an interval from resampling events."""
    if not len(d):
        return {"n": 0, "stake": 0.0, "events": 0, "ret": None, "lo": None, "hi": None}
    g = d.groupby("event_id").agg(p=("profit", "sum"), c=("cost", "sum"))
    p, c = g.p.values, g.c.values
    k = len(p)
    out = {"n": int(d.n.sum()), "stake": float(c.sum()), "events": k, "ret": float(p.sum() / c.sum())}
    if k >= 20:
        w = RNG.multinomial(k, np.full(k, 1 / k), size=reps)
        r = (w @ p) / (w @ c)
        out["lo"], out["hi"] = float(np.quantile(r, 0.05)), float(np.quantile(r, 0.95))
    else:
        out["lo"] = out["hi"] = None
    return out


def fmt(r: dict, scale: float = 1.0) -> str:
    if not r["n"]:
        return "| 0 | | | |"
    ci = f"{100 * r['lo']:+.1f} to {100 * r['hi']:+.1f}" if r["lo"] is not None else "too few games"
    return f"| {r['events']:,} | {r['n']:,} | ${r['stake'] * scale / 1e6:,.2f}M | **{100 * r['ret']:+.1f}%** ({ci}) |"


def table(d: pd.DataFrame, by: str, labels: dict | None = None, order=None, head: str = "") -> tuple[list[str], dict]:
    lines = [f"| {head or by} | games | trades | stake | return (90% interval) |", "|---|---|---|---|---|"]
    js = {}
    keys = order if order is not None else sorted(d[by].dropna().unique())
    for k in keys:
        r = ret(d[d[by] == k])
        if not r["n"]:
            continue
        name = labels.get(k, k) if labels else k
        lines.append(f"| {name} " + fmt(r))
        js[str(name)] = r
    return lines, js


def close_table(d: pd.DataFrame) -> pd.DataFrame:
    """Closing mid per outcome from takers' trades in the last 15 minutes on both outcomes of a two-way market."""
    c = d[(d.side == "TAKER") & (d.lead_b == 1)].groupby(["market_id", "outcome_id"]).agg(cost=("cost", "sum"), qty=("qty", "sum")).reset_index()
    c["ask"] = c.cost / c.qty
    k = c.groupby("market_id").outcome_id.transform("size")
    c = c[k == 2].sort_values(["market_id", "outcome_id"])
    other = c.groupby("market_id").ask.transform("sum") - c.ask
    c["close"] = (c.ask + 1 - other) / 2
    c["close_spread"] = c.ask + other - 1
    return c[["outcome_id", "close", "close_spread"]]


def slope(p: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """Logistic regression of the result on the logit of the price, through the origin: 1 = prices are right."""
    x = np.log(p / (1 - p))
    b = 1.0
    for _ in range(50):
        q = 1 / (1 + np.exp(-b * x))
        g, h = np.sum(x * (y - q)), np.sum(x * x * q * (1 - q))
        if h <= 0:
            break
        b += g / h
    q = 1 / (1 + np.exp(-b * x))
    return float(b), float(1 / np.sqrt(np.sum(x * x * q * (1 - q))))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--leagues", nargs="*", default=["NCAAB", "NCAAWB"])
    a = ap.parse_args()
    h = load()
    c = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob("data/cells/part-*.parquet"))], ignore_index=True)
    d = c.merge(h[["outcome_id", "market_id", "event_id", "league", "market_type", "strike", "side", "y", "void", "market_status",
                   "fee_charged", "fee_pregame", "fee_live"]].rename(columns={"side": "outcome_side"}), on="outcome_id", how="inner")
    cover = d.groupby("league").agg(stake=("cost", "sum"), settled=("cost", lambda s: s[d.loc[s.index, "y"].notna()].sum()),
                                    void=("cost", lambda s: s[d.loc[s.index, "void"]].sum()))
    cut = complete_cutoffs(h)
    d = keep_complete(d[d.y.notna()], cut).copy()
    d["profit"] = d.qty * d.y - d.cost
    d["price"] = d.cost / d.qty
    d["pre"] = d.lead_b > 0
    tk, mk = d[d.side == "TAKER"], d[d.side == "MAKER"]
    js: dict = {"leagues": {}, "targets": {}}
    L = ["# Novig screen: who makes money, by league and market", "",
         "A trade has a taker (who took a posted price) and a maker (who posted it). A contract pays $1 if its outcome wins, so a "
         "side's profit is contracts x result - cost. Returns are profit / stake, before fees. Intervals are 90% and resample games.",
         "Voided markets (paid at a fair value) and unsettled ones are left out.", ""]

    part = {lg: v for lg, v in cut.items() if v > 0 and lg in set(d.league)}
    if part:
        L += ["**Lookups are unfinished.** Markets are looked up largest total stake first, and that total includes in-play "
              "trading, so a small market already looked up is one whose game finished near its line. To avoid that bias, each "
              "unfinished league is limited here to markets whose pre-start stake alone guaranteed a lookup: "
              + ", ".join(f"{lg} at least ${v:,.0f}" for lg, v in sorted(part.items(), key=lambda kv: -kv[1])) + ". "
              "Smaller markets, which is most alternate lines, are not in yet.", ""]
    js["cutoffs"] = part
    L += ["## 1. Every league, before the start", "",
          "Takers' return on trades made before the event's start time. Leagues other than the targets are a fixed 1-in-20 sample of "
          "markets; their stake is scaled up by 20 here.", "",
          "| league | games | trades | stake | takers' return (90% interval) | fee before start |", "|---|---|---|---|---|---|"]
    order = tk[tk.pre].groupby("league").cost.sum().sort_values(ascending=False).index
    for lg in order:
        x = tk[(tk.league == lg) & tk.pre]
        r = ret(x)
        fee = x.groupby(["fee_charged", "fee_pregame"], dropna=False).cost.sum().idxmax()
        sc = 1 if lg in a.leagues or lg in ("ATP", "WTA") else SAMPLE_1_IN
        L.append(f"| {lg} " + fmt(r, sc) + f" {fee[0]}, {fee[1]} |")
        js["leagues"][lg] = {**r, "scale": sc, "in_play": ret(tk[(tk.league == lg) & ~tk.pre])}
    L += ["", "In play (at or after the start time), takers:", "", "| league | games | trades | stake | takers' return (90% interval) |",
          "|---|---|---|---|---|"]
    for lg in order:
        r = js["leagues"][lg]["in_play"]
        if r["n"]:
            L.append(f"| {lg} " + fmt(r, js["leagues"][lg]["scale"]))

    for lg in a.leagues:
        t = tk[(tk.league == lg) & tk.pre]
        if not len(t):
            continue
        J = js["targets"][lg] = {}
        L += ["", f"## {lg}: takers before the start", ""]
        types = t.groupby("market_type").cost.sum().sort_values(ascending=False).index.tolist()
        tb, J["by_type"] = table(t, "market_type", order=types, head="market")
        L += tb + [""]
        tb, J["by_lead"] = table(t, "lead_b", LEAD, order=[5, 4, 3, 2, 1], head="time before start")
        L += tb + [""]
        tb, J["by_stake"] = table(t, "stake_b", STAKE, head="trade size")
        L += tb + [""]
        t = t.assign(price_b=pd.cut(t.price, [0, 0.2, 0.4, 0.6, 0.8, 1.0], labels=["under 20c", "20-40c", "40-60c", "60-80c", "over 80c"]).astype(str))
        tb, J["by_price"] = table(t, "price_b", order=["under 20c", "20-40c", "40-60c", "60-80c", "over 80c"], head="price paid")
        L += tb + [""]
        tb, J["by_outcome_side"] = table(t, "outcome_side", head="outcome bought")
        L += tb + [""]
        # main line and alternates
        sl = t[t.market_type.isin(["SPREAD", "TOTAL", "SPREAD_1H", "TOTAL_1H"]) & t.strike.notna()].copy()
        if len(sl):
            ms = sl.groupby(["event_id", "market_type", "strike"]).cost.sum().reset_index().sort_values("cost").drop_duplicates(
                ["event_id", "market_type"], keep="last").rename(columns={"strike": "main"})[["event_id", "market_type", "main"]]
            sl = sl.merge(ms, on=["event_id", "market_type"])
            dist = (sl.strike - sl.main).abs()
            sl["alt"] = np.select([dist == 0, dist <= 2, dist <= 5], ["main line", "within 2 points", "2.5 to 5 points"], "over 5 points")
            J["by_alt"] = {}
            for mt in [m for m in types if m in ("SPREAD", "TOTAL", "SPREAD_1H", "TOTAL_1H")]:
                tb, J["by_alt"][mt] = table(sl[sl.market_type == mt], "alt", order=["main line", "within 2 points", "2.5 to 5 points", "over 5 points"],
                                            head=f"{mt}: distance from the most-traded line")
                L += tb + [""]
        # type by lead
        L += ["Return by market and time before start (stake in brackets):", "", "| market | " + " | ".join(LEAD[k] for k in (5, 4, 3, 2, 1)) + " |",
              "|---|" + "---|" * 5]
        J["type_by_lead"] = {}
        for mt in types[:8]:
            row = []
            for k in (5, 4, 3, 2, 1):
                r = ret(t[(t.market_type == mt) & (t.lead_b == k)], 400)
                J["type_by_lead"][f"{mt}|{LEAD[k]}"] = r
                row.append(f"{100 * r['ret']:+.1f}% (${r['stake'] / 1e6:.2f}M)" if r["n"] else "")
            L.append(f"| {mt} | " + " | ".join(row) + " |")
        # closing prices
        cl = close_table(d[d.league == lg])
        x = d[(d.league == lg)].drop_duplicates("outcome_id")[["outcome_id", "market_id", "market_type", "y"]].merge(cl, on="outcome_id")
        x = x[(x.close > 0.02) & (x.close < 0.98)]
        if len(x) > 200:
            L += ["", "Closing prices (the mid between takers' prices on the two outcomes in the last 15 minutes). A slope of 1 means "
                  "closing prices are right on average; above 1, favourites win more often than priced.", "",
                  "| market | markets | mean spread | slope (se) |", "|---|---|---|---|"]
            J["close"] = {}
            for mt in types:
                z = x[x.market_type == mt].sort_values("outcome_id").drop_duplicates("market_id")
                if len(z) < 200:
                    continue
                b, se = slope(z.close.values, z.y.values)
                J["close"][mt] = {"markets": len(z), "spread": float(z.close_spread.mean()), "slope": b, "se": se}
                L.append(f"| {mt} | {len(z):,} | {100 * z.close_spread.mean():.1f}c | {b:.2f} ({se:.2f}) |")
            e = t[t.lead_b >= 2].merge(cl, on="outcome_id")
            if len(e):
                clv = float(((e.close - e.price) * e.qty).sum() / e.cost.sum())
                J["clv_early_takers"] = clv
                L += ["", f"Takers who traded more than 15 minutes before the start paid, on average, {100 * abs(clv):.1f}% "
                      f"{'less' if clv > 0 else 'more'} than the closing mid (stake-weighted, markets with a close)."]
        m = mk[(mk.league == lg) & mk.pre]
        tb, J["makers_by_type"] = table(m, "market_type", order=types, head="makers, by market")
        L += ["", f"### {lg}: makers before the start", ""] + tb

    L += ["", "## Coverage", "", "| league | stake on looked-up markets | settled win/loss | voided |", "|---|---|---|---|"]
    for lg, r in cover.sort_values("stake", ascending=False).iterrows():
        L.append(f"| {lg} | ${r.stake / 1e6:,.2f}M | {100 * r.settled / r.stake:.1f}% | {100 * r['void'] / r.stake:.1f}% |")
    js["coverage"] = cover.reset_index().to_dict("records")
    pathlib.Path("reports").mkdir(exist_ok=True)
    pathlib.Path("reports/screen.md").write_text("\n".join(L) + "\n")
    pathlib.Path("reports/screen.json").write_text(json.dumps(js, indent=1, default=float))
    print("\n".join(L))


if __name__ == "__main__":
    main()
