"""OPT-4 per reports/options/PREREG_OPT4_LOTTERY_TICKETS.md. OPT4_CHECK=1 -> 2020-2026 one-shot for listed cells."""
import os, sys
sys.path.insert(0, 'scripts/options')
import numpy as np, pandas as pd
from statsmodels.stats.multitest import multipletests
from opt_common import chain, bs

CHECK = os.environ.get("OPT4_CHECK") == "1"; WANT = os.environ.get("OPT4_CELLS", "")
KS = [1.0, 1.5, 2.0, 2.5, 3.0]; HS = [1, 5, 21]; FEE = 0.014
UND = {"NDX": ("QQQ", "data/options_snapshots/fred_NASDAQ100.csv", "data/cboe/VXN_History_live.csv"),
       "SPX": ("SPY", "data/options_snapshots/fred_SP500.csv", "data/cboe/VIX_History_live.csv")}


def series(fred, vol):
    p = pd.read_csv(fred, parse_dates=[0], na_values='.').dropna(); p.columns = ['date', 'px']; p = p.set_index('date').px
    v = pd.read_csv(vol); v['date'] = pd.to_datetime(v.DATE, format='%m/%d/%Y'); v = v.set_index('date').CLOSE
    return pd.DataFrame(dict(px=p)).join(v.rename('iv'), how='inner').dropna()


def calib(etf, df):
    c, S, ts = chain(f"data/options_snapshots/2026-11-05/{etf}.json", etf)
    iv = df.iv.loc[:"2026-11-04"].iloc[-1]; day = pd.Timestamp("2026-11-04")
    tdays = {e: len(pd.bdate_range(day + pd.Timedelta(days=1), e)) for e in c.exp.unique() if e > day}
    out = {}
    for h in HS:
        e = min(tdays, key=lambda x: (abs(tdays[x] - h), x)); q = c[(c.exp == e) & (c.ask > 0)].copy(); T = tdays[e] / 252
        q["k"] = np.log(q.K / S) / (iv / 100 * np.sqrt(T))
        q["bsp"] = [bs(S, K, T, iv / 100, cp) for K, cp in zip(q.K, q.cp)]
        q = q[q.bsp > 0.005]; q["ratio"] = q.ask / q.bsp
        for cp, sgn in (("C", 1), ("P", -1)):
            for k in KS:
                w = q[(q.cp == cp) & ((q.k * sgn - k).abs() <= 0.25)]
                out[(cp, h, k)] = (float(w.ratio.median()) if len(w) else np.nan, len(w), str(e.date()))
    return out, iv


def run():
    rows = []; rng = np.random.default_rng(20261211)
    for name, (etf, fred, vol) in UND.items():
        df = series(fred, vol); R, iv0 = calib(etf, df)
        lo, hi = (("2020-01-01", "2026-12-31") if CHECK else (("2009-09-14" if name == "NDX" else "2016-11-07"), "2019-12-31"))
        d = df.loc[lo:hi]; px, iv = d.px.values, d.iv.values / 100
        for h in HS:
            idx = np.arange(0, len(d) - h, h)
            for cp, sgn in (("C", 1), ("P", -1)):
                for k in KS:
                    tag = f"{name}|{cp}|{h}|{k}"
                    if CHECK and tag not in WANT: continue
                    ratio, nq, exp = R[(cp, h, k)]
                    if not np.isfinite(ratio): continue
                    S0 = px[idx]; s = iv[idx]; T = h / 252; K = S0 * np.exp(sgn * k * s * np.sqrt(T)); S1 = px[idx + h]
                    price = np.array([bs(a, b, T, c_, cp) for a, b, c_ in zip(S0, K, s)]) * ratio * (1 + FEE)
                    pay = np.maximum(S1 - K, 0) if cp == "C" else np.maximum(K - S1, 0)
                    m = pay / price; ev = m.mean() - 1
                    boots = np.array([rng.choice(m, len(m)).mean() - 1 for _ in range(2000)])
                    lose = (m < 1).astype(int); run_ = int(pd.Series(lose).groupby((pd.Series(lose) == 0).cumsum()).sum().max())
                    ev_hi = (pay / (price * 1.25)).mean() - 1
                    rows.append(dict(und=name, cp=cp, h=h, k=k, n=len(m), ratio=round(ratio, 2), nq=nq, price_pct=round(float(np.median(price / S0) * 100), 4),
                                     p10x=(m >= 10).mean(), p20x=(m >= 20).mean(), win=(m > 1).mean(), EV=ev, EV_25up=ev_hi,
                                     p=(boots <= 0).mean(), runmax=run_, best=m.max()))
        print(name, "calibration vol index", iv0, {f"{cp}{h}d k{k}": (round(v[0], 2), v[1]) for (cp, h, k), v in R.items()}, flush=True)
    G = pd.DataFrame(rows); pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
    if CHECK:
        G["holm"] = multipletests(G.p.clip(1e-4), method="holm")[1]; G["result"] = np.where((G.EV > 0) & (G.holm < .05), "PASS", "FAIL")
    else:
        G["bh"] = multipletests(G.p.clip(1e-4), method="fdr_bh")[1]
        G["interesting"] = (G.EV > 0) & (G.bh < .10) & (G.EV_25up > 0)
    print(G.round(3).to_string(index=False))
    G.to_csv(f"reports/options/OPT4_{'check' if CHECK else 'disc'}_cells.csv", index=False)
    if not CHECK: print("\ninteresting:", G[G.interesting][["und", "cp", "h", "k"]].values.tolist())


run()
