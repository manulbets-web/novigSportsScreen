"""Crowd rank of the price (CRV) against closing line value (CLV) on Novig, every league.

Definitions are in screen/crv.py.  Four questions, each written to reports/crv/<name>.json as
{rows, meta} (meta carries this script's own text) and summarised in reports/crv.md:

  coverage   how much of each kind of market each metric can score at all
  yardstick  which benchmark forecasts results better: the close (CLV's) or the crowd's average
             price on the outcome (CRV's), by log loss, one outcome per market
  validity   out of sample: "bettor types" (takers grouped by market kind, league, market type,
             time to start, trade size, and close width or line movement) scored on a random half
             of the games; does their CRV, CLV or ROI on that half predict their ROI on the other
             half?  Rank correlation across types, averaged over 50 random splits; also how well
             each metric agrees with itself across the halves (stability)
  decomp     each position's profit split into the side it picked, y - crowd average price, and
             its price against the crowd, crowd average price - price paid.  CRV sees only the
             second part, since every outcome's contract-weighted CRV averages exactly 0.5

Why not simply "ROI by CRV decile": within one outcome, CRV is a reordering of price and profit
falls one for one with price, so better-ranked positions on the same outcome always earned more.
That chart is arithmetic, not evidence.  The tests above score metrics on different games from
the results they are judged against.

    python scripts/crv_report.py
"""
from __future__ import annotations

import datetime as dt
import json
import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from screen.crv import CLASSES, build  # noqa: E402
from screen.history import load  # noqa: E402

OUT = pathlib.Path("reports/crv")
N_SPLIT, MIN_EV, MIN_STAKE = 50, 30, 5000
WB = ["Close width up to 1c", "Close width 1-3c", "Close width over 3c"]
MB = ["Line moved under 2c", "Line moved 2-5c", "Line moved over 5c"]
SRC = pathlib.Path(__file__).read_text()


def save(name, rows, note):
    OUT.mkdir(parents=True, exist_ok=True)
    rows = json.loads(pd.DataFrame(rows).to_json(orient="records", double_precision=6))
    meta = [{"label": "crv_report.py", "value": SRC, "type": "code", "lang": "python"},
            {"label": "Definitions", "value": pathlib.Path("screen/crv.py").read_text(), "type": "code", "lang": "python"},
            {"label": "Input", "value": "Novig public trade files 3 Aug to 16 Dec 2026 (pre-start straight trades); results from Novig's history API"},
            {"label": "What this table is", "value": note},
            {"label": "Made", "value": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")}]
    (OUT / f"{name}.json").write_text(json.dumps({"rows": rows, "meta": meta}))


def coverage(p):
    g = p.groupby("cls", observed=True)
    c = pd.DataFrame({"positions": g.size(), "stake": g.cost.sum(), "games": g.event.nunique(),
                      "crv_share": g.crv.apply(lambda s: s.notna().mean()), "clv_share": g.clv.apply(lambda s: s.notna().mean()),
                      "close_width_median_c": 100 * g.close_width.median(), "move_median_c": 100 * g.move.median()}).reindex(CLASSES).reset_index()
    tot = {"cls": "All", "positions": len(p), "stake": p.cost.sum(), "games": p.event.nunique(), "crv_share": p.crv.notna().mean(),
           "clv_share": p.clv.notna().mean(), "close_width_median_c": 100 * p.close_width.median(), "move_median_c": 100 * p.move.median()}
    c = pd.concat([c, pd.DataFrame([tot])], ignore_index=True).rename(columns={"cls": "market"})
    return pd.DataFrame({"market": c.market, "positions": c.positions.astype(int), "stake_m": (c.stake / 1e6).round(1), "games": c.games.astype(int),
                         "crv_pct": (100 * c.crv_share).round(0), "clv_pct": (100 * c.clv_share).round(0),
                         "width_c": c.close_width_median_c.round(1), "move_c": c.move_median_c.round(1)})


def yardstick(p):
    h = load().drop_duplicates("outcome_id").reset_index(drop=True)
    o = p.groupby("oc").agg(q=("qty", "sum"), c=("cost", "sum"), y=("y", "first"), cls=("cls", "first"), close=("close_mid", "first"),
                            width=("close_width", "first"), move=("move", "first"), event=("event", "first"), n=("qty", "size"))
    o["crowd"] = o.c / o.q
    o["market"] = h.market_id.values[o.index.values]
    o = o[o.close.notna() & (o.n >= 10)].sort_index().groupby("market").head(1)
    cl = lambda v: np.clip(v, 0.01, 0.99)  # noqa: E731
    ll = lambda pr, y: -(y * np.log(cl(pr)) + (1 - y) * np.log(1 - cl(pr)))  # noqa: E731
    o["gain"] = ll(o.crowd, o.y) - ll(o.close, o.y)
    o["ll_close"], o["ll_crowd"] = ll(o.close, o.y), ll(o.crowd, o.y)
    o["wb"] = pd.cut(o.width.clip(lower=0), [-1, 0.01, 0.03, 9], labels=WB)
    o["mb"] = pd.cut(o.move, [-1, 0.02, 0.05, 9], labels=MB)
    rng = np.random.default_rng(1)
    rows = []
    groups = [("All markets", o)] + [(k, d) for k, d in o.groupby("cls", observed=True)] + \
             [(k, d) for k, d in o.groupby("wb", observed=True)] + [(k, d) for k, d in o.groupby("mb", observed=True)]
    for name, d in groups:
        if len(d) < 200:
            continue
        g = d.groupby("event").agg(a=("gain", "sum"), b=("gain", "size"))
        w = rng.multinomial(len(g), np.full(len(g), 1 / len(g)), size=2000)
        r = (w @ g.a.values) / (w @ g.b.values)
        rows.append({"group": name, "dimension": "all" if name == "All markets" else ("width" if name in WB else "move" if name in MB else "market"),
                     "markets": len(d), "games": d.event.nunique(), "logloss_crowd": round(d.ll_crowd.mean(), 4), "logloss_close": round(d.ll_close.mean(), 4),
                     "close_better": round(1000 * d.gain.mean(), 1), "lo": round(1000 * np.quantile(r, 0.05), 1), "hi": round(1000 * np.quantile(r, 0.95), 1)})
    return pd.DataFrame(rows)


def _cells(p, key):
    q = p[key + ["event", "qty", "crv", "clv", "cost", "profit"]].copy()
    cv, lv = q.crv.notna().values, q.clv.notna().values
    q["wcrv"] = np.where(cv, q.qty * q.crv, 0.0)
    q["qcrv"] = np.where(cv, q.qty, 0.0)
    q["wclv"] = np.where(lv, q.qty * q.clv, 0.0)
    q["qclv"] = np.where(lv, q.qty, 0.0)
    q["cell"] = pd.factorize(pd.MultiIndex.from_frame(q[key].astype(str)))[0]
    agg = q.groupby(["cell", "event"])[["wcrv", "qcrv", "wclv", "qclv", "cost", "profit"]].sum().reset_index()
    agg["n"] = 1
    return agg, q.drop_duplicates("cell").set_index("cell")[key]


def _oos(agg, sub, n_events):
    a = agg[agg.cell.isin(sub)]
    out = []
    rk = lambda x, y: np.corrcoef(x.rank(), y.rank())[0, 1]  # noqa: E731
    for s in range(N_SPLIT):
        half = np.random.default_rng(s).integers(0, 2, n_events)
        g = a.assign(h=half[a.event.values]).groupby(["cell", "h"])[["wcrv", "qcrv", "wclv", "qclv", "cost", "profit", "n"]].sum().unstack("h")
        ok = ((g[("n", 0)] >= MIN_EV) & (g[("n", 1)] >= MIN_EV) & (g[("cost", 0)] >= MIN_STAKE) & (g[("cost", 1)] >= MIN_STAKE)
              & (g[("qclv", 0)] > 0) & (g[("qclv", 1)] > 0) & (g[("qcrv", 0)] > 0) & (g[("qcrv", 1)] > 0))
        g = g[ok]
        if len(g) < 20:
            continue
        for A, B in ((0, 1), (1, 0)):
            crv, clv = g[("wcrv", A)] / g[("qcrv", A)], g[("wclv", A)] / g[("qclv", A)]
            roiA, roiB = g[("profit", A)] / g[("cost", A)], g[("profit", B)] / g[("cost", B)]
            both = (crv.rank() + clv.rank()) / 2
            out.append({"types": len(g), "CRV": rk(crv, roiB), "CLV": rk(clv, roiB), "CRV and CLV together": rk(both, roiB), "Past ROI": rk(roiA, roiB),
                        "stab_CRV": rk(crv, g[("wcrv", B)] / g[("qcrv", B)]), "stab_CLV": rk(clv, g[("wclv", B)] / g[("qclv", B)]), "stab_Past ROI": rk(roiA, roiB)})
    return pd.DataFrame(out)


def validity(p):
    n_events = int(p.event.max()) + 1
    p = p.assign(lead_b=np.searchsorted([15, 60, 360, 1440], p.lead_min.values),
                 size_b=np.searchsorted([25, 250], p.cost.values),
                 wb=np.searchsorted([0.01, 0.03], np.nan_to_num(p.close_width.values, nan=0).clip(0)),
                 mb=np.searchsorted([0.02, 0.05], np.nan_to_num(p.move.values, nan=0)))
    top_lg = p.groupby("league", observed=True).cost.sum().nlargest(10).index
    top_mt = p.groupby("market_type", observed=True).cost.sum().nlargest(25).index
    p["lg"] = np.where(p.league.isin(top_lg), p.league.astype(str), "other")
    p["mt"] = np.where(p.market_type.isin(top_mt), p.market_type.astype(str), "other")
    base = ["cls", "lg", "mt", "lead_b", "size_b", "maker"]
    rows = []

    def add(name, dim, res):
        if not len(res):
            return
        for m in ["CRV", "CLV", "CRV and CLV together", "Past ROI"]:
            r = {"group": name, "dimension": dim, "metric": m, "bettor_types": int(res.types.mean()),
                 "r": round(res[m].mean(), 2), "lo": round(res[m].quantile(0.05), 2), "hi": round(res[m].quantile(0.95), 2)}
            r["stability"] = round(res[f"stab_{m}"].mean(), 2) if f"stab_{m}" in res else None
            rows.append(r)

    agg, cells = _cells(p, base)
    tk = cells.index[cells.maker == 0]
    add("All takers", "all", _oos(agg, tk, n_events))
    for c in CLASSES:
        sub = tk[cells.loc[tk, "cls"].astype(str) == c]
        add(c, "market", _oos(agg, sub, n_events))
    for col, labels, dim in (("wb", WB, "width"), ("mb", MB, "move")):
        agg2, cells2 = _cells(p, base + [col])
        tk2 = cells2.index[cells2.maker == 0]
        for i, lab in enumerate(labels):
            add(lab, dim, _oos(agg2, tk2[cells2.loc[tk2, col].astype(int) == i], n_events))
    add("All makers", "role", _oos(agg, cells.index[cells.maker == 1], n_events))
    return pd.DataFrame(rows)


def decomp(p):
    tm = p.groupby("oc").agg(q=("qty", "sum"), c=("cost", "sum"))
    crowd = (tm.c / tm.q).reindex(p.oc.values).values
    p = p.assign(side=p.qty * (p.y - crowd), price_part=p.qty * (crowd - p.price), role=np.where(p.maker == 1, "Makers", "Takers"))
    g = p.groupby(["cls", "role"], observed=True).agg(stake=("cost", "sum"), side=("side", "sum"), price_part=("price_part", "sum")).reset_index()
    a = p.groupby("role").agg(stake=("cost", "sum"), side=("side", "sum"), price_part=("price_part", "sum")).reset_index().assign(cls="All")
    g = pd.concat([g, a], ignore_index=True)
    g["roi_pct"] = (100 * (g.side + g.price_part) / g.stake).round(1)
    g["side_pct"] = (100 * g.side / g.stake).round(1)
    g["price_pct"] = (100 * g.price_part / g.stake).round(1)
    g["stake_m"] = (g.stake / 1e6).round(1)
    g["key"] = g.cls.astype(str) + " / " + g.role
    return g.rename(columns={"cls": "market"})[["key", "market", "role", "stake_m", "roi_pct", "side_pct", "price_pct"]]


def main():
    p = build()
    cov = coverage(p)
    save("coverage", cov, "Positions (each trade counted once for its taker and once for its maker), stake, games, and the share of positions each metric can score, by kind of market.")
    yd = yardstick(p)
    save("yardstick", yd, "Log loss of the closing mid and of the crowd's contract-weighted average price on the same outcome, one outcome per market with a valid close. close_better is the crowd's log loss minus the close's, in thousandths: above 0 the close forecast results better. lo and hi: 90% interval, resampling games.")
    dc = decomp(p)
    save("decomp", dc, "Return on stake before fees, split into the side picked (result minus the crowd's average price on that outcome) and the price against the crowd (crowd average minus price paid).")
    va = validity(p)
    va["key"] = va.group + " / " + va.metric
    save("validity", va, f"Rank correlation, across bettor types, between a metric on a random half of the games and ROI on the other half; mean and 5th to 95th percentile over {N_SPLIT} random splits. Stability: the metric's correlation with itself across the halves. Bettor types need {MIN_EV} games and ${MIN_STAKE:,} in each half.")
    md = ["# Crowd rank of the price (CRV) against closing line value (CLV)", "",
          "Novig, every league, pre-start trades 3 Aug to 16 Dec 2026. Method: `scripts/crv_report.py`, `screen/crv.py`.", "",
          "## Coverage", "", cov.round(3).to_markdown(index=False), "", "## Which benchmark forecasts results better", "",
          yd.round(3).to_markdown(index=False), "", "## Out of sample: does a metric on half the games predict ROI on the other half", "",
          va.round(3).to_markdown(index=False), "", "## Where the money comes from", "", dc.round(3).to_markdown(index=False), ""]
    pathlib.Path("reports/crv.md").write_text("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
