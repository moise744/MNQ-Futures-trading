"""H_S -- CONTINUOUS point-in-time fundamentals, partialled on the existing vol regime
(owner-directed 2026-09-23, "continue and think deeper in all angles").

Why: v22.427/428 tested BINARY flags on ~190 trades (low power, threshold-dependent) and the
closest leads (VIX/VXN level) were ~0.38 correlated with the adopted realized-vol flag. Two
sharper questions:
  A) Continuous (rank) association of each fundamental with per-contract trade P&L -- more
     power than a median split, no threshold choice.
  B) PARTIAL association after removing the adopted design's own causal_vol (rank-residualized):
     does the fundamental carry information the existing filter does not?
  C) Tail-risk: are the worst-decile trades concentrated at high fundamental levels?

Pre-registered (before results): 16 predictors, all lagged one observation. Adoption rule for
a predictor: same-sign PARTIAL rho in dev and val, each block-bootstrap p<0.10, AND Holm-adjusted
pooled partial p<0.10.  Target = unsized per-contract gross P&L of the trailing-stop trade.
"""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd
from scipy.stats import rankdata
from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
from scripts.hs_combined_design_audit import build_signals, DEV_END
from scripts.hs_trailing_plus_continuous_sizing import build_trades_trail_plus_sizing
from scripts.hs_fundamental_broad_overlay import fred, M

RNG = np.random.default_rng(7)


def levels():
    y2, y10, ry = fred("fred_dgs2.csv", "DGS2"), fred("fred_dgs10.csv", "DGS10"), fred("fred_dfii10.csv", "DFII10")
    usd, oil = fred("fred_dtwexbgs.csv", "DTWEXBGS"), fred("fred_dcoilwtico.csv", "DCOILWTICO")
    vix, vxv, gvz = fred("fred_vixcls.csv", "VIXCLS"), fred("fred_vxvcls.csv", "VXVCLS"), fred("fred_gvzcls.csv", "GVZCLS")
    vxn = pd.read_csv(M / "vxn_daily_full_history.csv", parse_dates=["date"]).set_index("date")["close"]
    sm = pd.read_csv(M / "squeezemetrics_dix_gex.csv", parse_dates=["date"]).set_index("date")
    cur = y10 - y2.reindex(y10.index).ffill()
    raw = {
        "VIX": vix, "VXN": vxn, "GVZ": gvz,
        "VIX_TERM": vix / vxv.reindex(vix.index).ffill(),
        "VIX_5D_CHG": vix.diff(5),
        "Y2_LVL": y2, "Y10_LVL": y10, "REALY_LVL": ry, "CURVE": cur,
        "Y2_20D": y2.diff(20), "Y10_20D": y10.diff(20), "REALY_20D": ry.diff(20),
        "USD_20D": usd.pct_change(20), "OIL_20D": oil.pct_change(20),
        "DIX": sm["dix"], "GEX": sm["gex"],
    }
    return {k: v.shift(1) for k, v in raw.items()}  # published strictly before decision date


def asof(s, d):
    i = s.index[s.index <= pd.Timestamp(d)]
    return s.loc[i[-1]] if len(i) else np.nan


def partial_rho(x, y, z):
    rx, ry_, rz = rankdata(x), rankdata(y), rankdata(z)
    def res(a, b):
        A = np.c_[np.ones(len(b)), b]; return a - A @ np.linalg.lstsq(A, a, rcond=None)[0]
    ex, ey = res(rx, rz), res(ry_, rz)
    return float(np.corrcoef(ex, ey)[0, 1])


def rho(x, y):
    return float(np.corrcoef(rankdata(x), rankdata(y))[0, 1])


def boot_p(x, y, z=None, B=2000, blk=3):
    n = len(x)
    stat = (lambda a, b, c: partial_rho(a, b, c)) if z is not None else (lambda a, b, c: rho(a, b))
    obs = stat(x, y, z)
    starts = np.arange(0, n - blk + 1)
    nb = int(np.ceil(n / blk)); draws = []
    for _ in range(B):
        idx = np.concatenate([np.arange(s, s + blk) for s in RNG.choice(starts, nb)])[:n]
        draws.append(stat(x[idx], y[idx], None if z is None else z[idx]))
    d = np.array(draws)
    return obs, min(1.0, 2 * min((d <= 0).mean(), (d >= 0).mean()))


def holm(ps):
    ps = np.asarray(ps); order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0.0
    for r, i in enumerate(order):
        run = max(run, (m - r) * ps[i]); adj[i] = min(1.0, run)
    return adj


def main():
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    eff = eff.reset_index(drop=True)
    tr = build_trades_trail_plus_sizing(eff, profile, size_fn=None)
    tr["entry_date"] = pd.to_datetime(tr["entry_date"]); tr["exit_date"] = pd.to_datetime(tr["exit_date"])
    cv = eff.assign(entry_date=pd.to_datetime(eff["date_only"]))[["entry_date", "causal_vol"]]
    tr = tr.merge(cv, on="entry_date", how="left")
    L = levels()
    for k, s in L.items():
        tr[k] = [asof(s, d) for d in tr["entry_date"]]
    tr = tr.dropna(subset=["causal_vol"]).reset_index(drop=True)
    print(f"n trades={len(tr)}; per-contract mean ${tr.gross_usd.mean():+.1f}; predictors={len(L)}\n")
    dev_end = pd.Timestamp(DEV_END)
    blocks = {"dev": tr[tr.exit_date <= dev_end], "val": tr[tr.exit_date > dev_end], "pool": tr}
    res = {}
    for k in L:
        row = {}
        for b, sub in blocks.items():
            s = sub.dropna(subset=[k])
            if len(s) < 25: row[b] = (len(s), np.nan, np.nan, np.nan, np.nan); continue
            x, y, z = s[k].to_numpy(float), s["gross_usd"].to_numpy(float), s["causal_vol"].to_numpy(float)
            r0, p0 = boot_p(x, y); r1, p1 = boot_p(x, y, z)
            row[b] = (len(s), r0, p0, r1, p1)
        res[k] = row
    pp = [res[k]["pool"][4] if not np.isnan(res[k]["pool"][4]) else 1.0 for k in L]
    adj = holm(pp)
    print(f"{'predictor':11s} | raw rho dev/val/pool (p pool) | PARTIAL(on causal_vol) rho dev/val/pool | p dev/val/pool | holm")
    keep = []
    for (k, row), a in zip(res.items(), adj):
        d, v, p = row["dev"], row["val"], row["pool"]
        ok = (d[3] * v[3] > 0 and d[4] < .10 and v[4] < .10 and a < .10)
        if ok: keep.append(k)
        print(f"{k:11s} | {d[1]:+.2f}/{v[1]:+.2f}/{p[1]:+.2f} ({p[2]:.3f}) | {d[3]:+.2f}/{v[3]:+.2f}/{p[3]:+.2f} | {d[4]:.3f}/{v[4]:.3f}/{p[4]:.3f} | {a:.3f}" + ("  <-- PASSES" if ok else ""))
    print(f"\nPassing predictors (partial, both blocks, Holm): {keep or 'NONE'}")
    # tail-risk concentration
    cut = tr.gross_usd.quantile(0.10); worst = tr.gross_usd <= cut
    print(f"\nTAIL: worst-decile trades n={int(worst.sum())} (<= ${cut:,.0f}); mean pct-rank of predictor among worst vs rest")
    for k in L:
        s = tr.dropna(subset=[k]); r = s[k].rank(pct=True)
        w = worst.loc[s.index]
        print(f"  {k:11s} worst {r[w].mean():.2f} vs rest {r[~w].mean():.2f}")


if __name__ == "__main__":
    main()
