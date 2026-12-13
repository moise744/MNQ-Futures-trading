"""OPT-4 Amendment 1: break-even implied vol for far-OTM tickets vs the real chain's ask-implied vol (2026-11-04)."""
import sys
sys.path.insert(0, 'scripts/options')
import numpy as np, pandas as pd
from scipy.optimize import brentq
from opt_common import chain, bs
sys.argv = ['x']; exec(open('scripts/options/opt4_lottery_tickets.py').read().split('\ndef calib')[0])


def ask_iv(S, K, T, price, cp):
    f = lambda s: bs(S, K, T, s, cp) - price
    try: return brentq(f, 1e-3, 5.0)
    except ValueError: return np.nan


rows = []
for name, (etf, fred, vol) in UND.items():
    df = series(fred, vol); c, S, ts = chain(f"data/options_snapshots/2026-11-05/{etf}.json", etf)
    iv0 = df.iv.loc[:"2026-11-04"].iloc[-1] / 100; day = pd.Timestamp("2026-11-04")
    tdays = {e: len(pd.bdate_range(day + pd.Timedelta(days=1), e)) for e in c.exp.unique() if e > day}
    d = df.loc[("2009-09-14" if name == "NDX" else "2016-11-07"):"2019-12-31"]; px, iv = d.px.values, d.iv.values / 100
    for h in HS:
        e = min(tdays, key=lambda x: (abs(tdays[x] - h), x)); Tq = tdays[e] / 252; q = c[(c.exp == e) & (c.ask > 0)].copy()
        q["k"] = np.log(q.K / S) / (iv0 * np.sqrt(Tq))
        idx = np.arange(0, len(d) - h, h); S0 = px[idx]; s = iv[idx]; T = h / 252; S1 = px[idx + h]
        for cp, sgn in (("C", 1), ("P", -1)):
            for k in KS:
                K = S0 * np.exp(sgn * k * s * np.sqrt(T)); pay = np.maximum(S1 - K, 0) if cp == "C" else np.maximum(K - S1, 0)
                def ev(m):
                    pr = np.array([bs(a, b, T, c_ * m, cp) for a, b, c_ in zip(S0, K, s)]) * (1 + FEE)
                    ok = pr > 1e-9
                    return float((pay[ok] / pr[ok]).mean() - 1) if ok.any() else np.inf
                if (pay > 0).sum() == 0: mstar = 0.0           # never paid: no price is low enough
                else:
                    lo_, hi_ = 0.3, 5.0
                    if ev(hi_) > 0: mstar = hi_
                    elif ev(lo_) < 0: mstar = lo_
                    else: mstar = brentq(ev, lo_, hi_)
                w = q[(q.cp == cp) & ((q.k * sgn - k).abs() <= 0.25)]
                mm = np.nanmedian([ask_iv(S, K_, Tq, a, cp) for K_, a in zip(w.K, w.ask)]) / iv0 if len(w) else np.nan
                rows.append(dict(und=name, cp=cp, h=h, k=k, n=len(idx), hits=int((pay > 0).sum()), m_breakeven=mstar, m_market=mm,
                                 cheap=(mm < 0.75 * mstar) if np.isfinite(mm) and np.isfinite(mstar) else False))
G = pd.DataFrame(rows); pd.set_option("display.width", 220); pd.set_option("display.max_rows", 100)
print(G.round(3).to_string(index=False))
both = G.pivot_table(index=["cp", "h", "k"], columns="und", values="cheap", aggfunc="first")
print("\ncheap in BOTH NDX and SPX:", both[both.all(axis=1)].index.tolist())
G.to_csv("reports/options/OPT4b_breakeven.csv", index=False)
