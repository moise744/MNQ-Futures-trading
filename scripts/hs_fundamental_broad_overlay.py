"""H_S -- BROAD point-in-time fundamental risk overlay (owner-directed 2026-09-23).

Extends v22.427 (3 flags) to a pre-registered family of MNQ-relevant fundamentals.
POINT-IN-TIME: every input is a never-revised market-priced series (or an
advance-published calendar), value as of entry date d = last observation strictly
BEFORE d (shift(1)); rolling medians are trailing/causal. Revised series
(NFCI, PAYEMS, INDPRO, CFNAI, M2, JOLTS) and CPI/NFP VALUES are excluded.

Every flag's PRE-REGISTERED prediction: flagged trades do WORSE (stress/event-risk).
Family size is counted; adoption rule (fixed before results):
  dev diff<0 AND val diff<0 (both same sign as prediction), each p<0.10,
  AND Holm-adjusted pooled p<0.10.  Otherwise NOT adopted.
"""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
from scripts.hs_combined_design_audit import build_signals, DEV_END
from scripts.hs_calibrated_extreme_skip_hybrid import build_calibrated_hybrid

M = Path(__file__).resolve().parent.parent / "data" / "external_macro"


def fred(name, col):
    s = pd.read_csv(M / name, parse_dates=["observation_date"]).set_index("observation_date")[col]
    return pd.to_numeric(s, errors="coerce").dropna()


def lag1(s):  # only data published strictly before decision date
    return s.shift(1)


def asof(s, d):
    i = s.index[s.index <= pd.Timestamp(d)]
    return s.loc[i[-1]] if len(i) else np.nan


def build_flags():
    y2, y10, ry = fred("fred_dgs2.csv", "DGS2"), fred("fred_dgs10.csv", "DGS10"), fred("fred_dfii10.csv", "DFII10")
    usd = fred("fred_dtwexbgs.csv", "DTWEXBGS")
    vix, vxv, gvz = fred("fred_vixcls.csv", "VIXCLS"), fred("fred_vxvcls.csv", "VXVCLS"), fred("fred_gvzcls.csv", "GVZCLS")
    vxn = pd.read_csv(M / "vxn_daily_full_history.csv", parse_dates=["date"]).set_index("date")["close"]
    sm = pd.read_csv(M / "squeezemetrics_dix_gex.csv", parse_dates=["date"]).set_index("date")
    oil = fred("fred_dcoilwtico.csv", "DCOILWTICO")
    fomc = pd.to_datetime(pd.read_csv(M / "fomc_meeting_dates.csv")["fomc_statement_date"])
    cpi = pd.to_datetime(pd.read_csv(M / "cpi_release_dates.csv")["release_date"])
    nfp = pd.to_datetime(pd.read_csv(M / "nfp_release_dates.csv")["release_date"])
    nv = pd.to_datetime(pd.read_csv(M / "nvda_earnings_dates.csv")["earnings_release_date"])
    def hi(s, w=252):  # above trailing median (causal)
        return lag1(s) > lag1(s.rolling(w, min_periods=120).median())
    def win(dates, d, days=7):
        return bool(((dates > d) & (dates <= d + pd.Timedelta(days=days))).any())
    vt = (vix / vxv.reindex(vix.index).ffill())
    series = {  # name -> boolean Series indexed by date (already lagged)
        "RY_UP": lag1(ry.diff(20)) > 0,
        "Y2_UP": lag1(y2.diff(20)) > 0,
        "Y10_UP": lag1(y10.diff(20)) > 0,
        "CURVE_INV": lag1((y10 - y2.reindex(y10.index).ffill())) < 0,
        "USD_UP": lag1(usd.pct_change(20)) > 0,
        "VIX_HIGH": hi(vix),
        "VIX_RISING": lag1(vix.diff(5)) > 0,
        "VIX_BACKWARD": lag1(vt) >= 1.0,
        "VXN_HIGH": hi(vxn),
        "GVZ_HIGH": hi(gvz),
        "OIL_UP": lag1(oil.pct_change(20)) > 0,
        "GEX_NEG": lag1(sm["gex"]) < 0,
        "DIX_LOW": lag1(sm["dix"]) < lag1(sm["dix"].rolling(252, min_periods=120).median()),
    }
    dated = {"FOMC_WIN": fomc, "CPI_WIN": cpi, "NFP_WIN": nfp, "NVDA_EARN_WIN": nv}
    return series, dated, win


def holm(ps):
    order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * ps[i]); adj[i] = min(1.0, run)
    return adj


def main():
    print(f"Loading MNQ {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    eff = eff.reset_index(drop=True)
    tr = pd.read_csv(M.parent.parent / "reports" / "hs_fundamental_flags_trade_log.csv", parse_dates=["entry_date", "exit_date"])
    series, dated, win = build_flags()
    for k, s in series.items():
        tr[k] = [bool(asof(s, d)) if not pd.isna(asof(s, d)) else False for d in tr["entry_date"]]
        tr[k + "_ok"] = [not pd.isna(asof(s, d)) for d in tr["entry_date"]]
    for k, dts in dated.items():
        tr[k] = [win(dts, d) for d in tr["entry_date"]]
        tr[k + "_ok"] = True if k in ("FOMC_WIN",) else tr["entry_date"] <= dts.max()
        if k == "NVDA_EARN_WIN":
            tr[k + "_ok"] = tr["entry_date"] <= dts.max()
    flags = list(series) + list(dated)
    dev_end = pd.Timestamp(DEV_END)
    print(f"Family size = {len(flags)} flags. All-signal trades n={len(tr)}.\n")
    rows = []
    for f in flags:
        ok = tr[tr[f + "_ok"]]
        out = {"flag": f}
        for nm, sub in [("dev", ok[ok.exit_date <= dev_end]), ("val", ok[ok.exit_date > dev_end]), ("pool", ok)]:
            a, b = sub[sub[f]], sub[~sub[f]]
            if len(a) < 5 or len(b) < 5:
                out[nm] = (len(a), np.nan, np.nan); continue
            r = block_bootstrap_difference(a["gross_usd"].tolist(), b["gross_usd"].tolist(), 3, 3)
            out[nm] = (len(a), r.point_estimate, r.p_value)
        rows.append(out)
    pp = np.array([r["pool"][2] if not np.isnan(r["pool"][2]) else 1.0 for r in rows])
    ad = holm(pp)
    print(f"{'flag':14s} {'dev n/diff/p':>26s} {'val n/diff/p':>26s} {'pool diff/p':>18s} holm")
    keep = []
    for r, a in zip(rows, ad):
        d, v, p = r["dev"], r["val"], r["pool"]
        line = f"{r['flag']:14s} {d[0]:3d} {d[1]:+9.0f} {d[2]:6.3f}   {v[0]:3d} {v[1]:+9.0f} {v[2]:6.3f}   {p[1]:+9.0f} {p[2]:6.3f}  {a:5.3f}"
        ok = (d[1] < 0 and v[1] < 0 and d[2] < .10 and v[2] < .10 and a < .10)
        if ok: keep.append(r["flag"])
        print(line + ("  <-- PASSES" if ok else ""))
    print(f"\nPassing flags: {keep or 'NONE'}")
    # overlay on adopted hybrid: report every flag
    hyb, thr, _ = build_calibrated_hybrid(eff, profile)
    hyb["entry_date"] = pd.to_datetime(hyb["entry_date"]); hyb["exit_date"] = pd.to_datetime(hyb["exit_date"])
    def dd(t):
        t = t.sort_values("exit_date"); e = t["gross_usd"].cumsum()
        m = t.groupby(t.exit_date.dt.to_period("M"))["gross_usd"].sum()
        return float((e - e.cummax()).min()), int((m < 0).sum()), len(m)
    d0, l0, n0 = dd(hyb)
    print(f"\nOVERLAY on adopted hybrid (n={len(hyb)}): BASE total ${hyb.gross_usd.sum():+,.0f} maxDD ${d0:+,.0f} losing months {l0}/{n0}")
    for f in flags:
        if f in series: fl = [bool(asof(series[f], d)) if not pd.isna(asof(series[f], d)) else False for d in hyb["entry_date"]]
        else: fl = [win(dated[f], d) for d in hyb["entry_date"]]
        kept = hyb[[not x for x in fl]]
        dk, lk, nk = dd(kept)
        print(f"  skip {f:14s} n={len(kept):3d} total ${kept.gross_usd.sum():+9,.0f} maxDD ${dk:+8,.0f} losing {lk}/{nk}")


if __name__ == "__main__":
    main()
