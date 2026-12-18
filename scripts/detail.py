"""Closer look at chosen market types in one league: takers' and makers' returns before the start by
month, trade size and time; and whether traded prices are right by price band.

    python scripts/detail.py NCAAB SPREAD_1H MONEY_1H TOTAL_1H TEAM_TOTAL
"""
import glob, sys, pathlib
import numpy as np, pandas as pd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from screen.history import complete_cutoffs, keep_complete, load

RNG = np.random.default_rng(5)
LEAD = {1: "last 15 min", 2: "15-60 min", 3: "1-6 h", 4: "6-24 h", 5: "over a day"}
STAKE = {0: "under $25", 1: "$25-250", 2: "$250 and over"}


def ret(d, reps=2000):
    g = d.groupby("event_id").agg(p=("profit", "sum"), c=("cost", "sum"), q=("qty", "sum"), w=("won", "sum"))
    k = len(g)
    if k < 30:
        return None
    w = RNG.multinomial(k, np.full(k, 1 / k), size=reps)
    r = (w @ g.p.values) / (w @ g.c.values)
    return k, int(d.n.sum()), g.c.sum(), g.p.sum() / g.c.sum(), np.quantile(r, .05), np.quantile(r, .95), g.c.sum() / g.q.sum(), g.w.sum() / g.q.sum()


def show(title, d, by, labels=None):
    print(f"\n{title}\n| {by} | games | trades | stake | mean price | won | return (90%) |\n|---|---|---|---|---|---|---|")
    for k in sorted(d[by].dropna().unique()):
        s = ret(d[d[by] == k])
        if s:
            print(f"| {labels.get(k, k) if labels else k} | {s[0]:,} | {s[1]:,} | ${s[2]/1e6:.2f}M | {100*s[6]:.1f}c | {100*s[7]:.1f}% | {100*s[3]:+.1f}% ({100*s[4]:+.1f} to {100*s[5]:+.1f}) |")


def main():
    lg, types = sys.argv[1], sys.argv[2:]
    h = load()
    c = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob("data/cells/part-*.parquet"))], ignore_index=True)
    d = c.merge(h[["outcome_id", "market_id", "event_id", "league", "market_type", "strike", "side", "y", "start"]].rename(
        columns={"side": "outcome_side"}), on="outcome_id")
    d = keep_complete(d[(d.league == lg) & d.y.notna()], complete_cutoffs(h))
    d = d[d.lead_b > 0].copy()
    d["profit"] = d.qty * d.y - d.cost
    d["won"] = d.qty * d.y
    d["price"] = d.cost / d.qty
    d["band"] = pd.cut(d.price, [0, 0.35, 0.45, 0.55, 0.65, 1.0], labels=["a <35c", "b 35-45c", "c 45-55c", "d 55-65c", "e >65c"]).astype(str)
    d["month"] = pd.to_datetime(d.start, unit="s").dt.strftime("%Y-%m")
    d["week"] = pd.to_datetime(d.start, unit="s").dt.to_period("W").astype(str)
    for mt in types:
        x = d[d.market_type == mt]
        t, m = x[x.side == "TAKER"], x[x.side == "MAKER"]
        if t.event_id.nunique() < 30:
            continue
        print(f"\n# {lg} {mt}: {t.event_id.nunique():,} games, takers' stake ${t.cost.sum()/1e6:.2f}M, "
              f"${t.cost.sum()/t.event_id.nunique():,.0f} a game, median trade ${t.cost.sum()/t.n.sum():,.0f} (mean)")
        show("takers by month", t, "month"); show("makers by month", m, "month")
        show("takers by week", t, "week")
        show("takers by trade size", t, "stake_b", STAKE); show("takers by time", t, "lead_b", LEAD)
        show("takers by price paid", t, "band"); show("makers by price held", m, "band")
        show("takers by outcome", t, "outcome_side")


if __name__ == "__main__":
    main()
