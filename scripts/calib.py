"""Are traded prices right? Every pre-start trade row (taker or maker) holds an outcome at a price.
By league, market type and price band: contracts-weighted mean price against how often it won,
the holders' return, with 90% intervals from resampling games. Also split by month and, for
spreads and totals, by distance from the most-traded line.

    python scripts/calib.py NCAAB
"""
import glob, sys, pathlib
import numpy as np, pandas as pd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from screen.history import complete_cutoffs, keep_complete, load

RNG = np.random.default_rng(11)
BANDS = [0, 0.2, 0.35, 0.45, 0.55, 0.65, 0.8, 1.0]
NAMES = ["<20c", "20-35c", "35-45c", "45-55c", "55-65c", "65-80c", ">80c"]


def stat(d, reps=2000):
    g = d.groupby("event_id").agg(p=("profit", "sum"), c=("cost", "sum"), q=("qty", "sum"), w=("won", "sum"))
    k = len(g)
    if k < 30:
        return None
    P, C, Q, W = g.p.values, g.c.values, g.q.values, g.w.values
    w = RNG.multinomial(k, np.full(k, 1 / k), size=reps)
    r = (w @ P) / (w @ C)
    gap = (w @ W) / (w @ Q) - (w @ C) / (w @ Q)
    return dict(games=k, stake=C.sum(), price=C.sum() / Q.sum(), won=W.sum() / Q.sum(), ret=P.sum() / C.sum(),
                lo=np.quantile(r, .05), hi=np.quantile(r, .95), gap_lo=np.quantile(gap, .05), gap_hi=np.quantile(gap, .95))


def show(title, d, by, order=None):
    print(f"\n{title}\n| {by} | games | stake | mean price | won | holders' return (90%) |\n|---|---|---|---|---|---|")
    for k in (order or sorted(d[by].dropna().unique())):
        s = stat(d[d[by] == k])
        if s:
            print(f"| {k} | {s['games']:,} | ${s['stake']/1e6:.2f}M | {100*s['price']:.1f}c | {100*s['won']:.1f}% "
                  f"({100*s['gap_lo']:+.1f} to {100*s['gap_hi']:+.1f}) | {100*s['ret']:+.1f}% ({100*s['lo']:+.1f} to {100*s['hi']:+.1f}) |")


def main():
    lg = sys.argv[1] if len(sys.argv) > 1 else "NCAAB"
    h = load()
    c = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob("data/cells/part-*.parquet"))], ignore_index=True)
    d = c.merge(h[["outcome_id", "market_id", "event_id", "league", "market_type", "strike", "side", "y", "start"]].rename(
        columns={"side": "outcome_side"}), on="outcome_id")
    cut = complete_cutoffs(h)
    d = keep_complete(d[(d.league == lg) & d.y.notna()], cut)
    print(f"cutoff for {lg}: pre-start stake at least ${cut.get(lg, 0):,.0f}")
    d = d[d.lead_b > 0].copy()
    d["profit"] = d.qty * d.y - d.cost
    d["won"] = d.qty * d.y
    d["price"] = d.cost / d.qty
    d["band"] = pd.cut(d.price, BANDS, labels=NAMES).astype(str)
    d["month"] = pd.to_datetime(d.start, unit="s").dt.strftime("%Y-%m")
    tk = d[d.side == "TAKER"]
    ms = tk[tk.strike.notna()].groupby(["event_id", "market_type", "strike"]).cost.sum().reset_index().sort_values("cost").drop_duplicates(
        ["event_id", "market_type"], keep="last").rename(columns={"strike": "main"})[["event_id", "market_type", "main"]]
    d = d.merge(ms, on=["event_id", "market_type"], how="left")
    dist = (d.strike - d.main).abs()
    d["alt"] = np.select([dist == 0, dist <= 2, dist <= 5], ["main", "1-2 pts", "2.5-5 pts"], "over 5 pts")
    print(f"# {lg}: prices held before the start, takers and makers together ({d.event_id.nunique():,} games)")
    for mt in ["SPREAD", "TOTAL", "MONEY"]:
        x = d[d.market_type == mt]
        if x.event_id.nunique() < 30:
            continue
        show(f"## {mt}: by price held", x, "band", NAMES)
        for who in ("TAKER", "MAKER"):
            show(f"{mt}, {who.lower()}s only", x[x.side == who], "band", NAMES)
        for m in sorted(x.month.unique()):
            show(f"{mt}, games in {m}", x[x.month == m], "band", NAMES)
        if mt != "MONEY":
            for a in ("main", "1-2 pts", "2.5-5 pts", "over 5 pts"):
                show(f"{mt}, {a} from the most-traded line", x[x.alt == a], "band", NAMES)
            show(f"{mt}: by outcome side, price 55c and over", x[x.price >= 0.55], "outcome_side")


if __name__ == "__main__":
    main()
