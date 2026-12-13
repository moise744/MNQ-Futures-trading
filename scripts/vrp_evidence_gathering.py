"""Discovery-phase evidence-gathering: Variance Risk Premium (VRP) --
`reports/MECHANISM_DISCOVERY_2026-08-07.md` Candidate 1, the strongest
survivor of the latest mechanism-discovery pass.

Claim (Bollerslev, Tauchen & Zhou 2009, a foundational, widely-cited
result; refined by a 2025 Journal of Futures Markets paper decomposing VRP
into overnight/intraday components with different predictive horizons):
the gap between IMPLIED variance (the options market's forward-looking
expectation) and REALIZED variance (what actually happened) is a real,
time-varying, priced risk premium whose own fluctuations carry forward-
looking information about subsequent equity index returns -- distinct from
raw implied-volatility LEVEL (VIX, already tested and rejected this
session) or put/call skew (already tested and rejected this session).

Causal construction (no lookahead): VRP_t = implied variance at t (VIX_t/100,
squared -- a forward-looking quantity already known at t) MINUS trailing
21-trading-day realized variance of MNQ's own returns (a backward-looking
quantity also already known at t, used per the literature's own convention
as an estimator of the market's physical-measure variance expectation).
Both terms are knowable at time t; no future information is used to build
the signal itself.

Zero new data-acquisition cost: VIX (already owned, `data/vix/`) and MNQ's
own 1-minute OHLCV (already owned) are sufficient.

Not a pre-registered hypothesis test. Same two-stage precedent as every
other external-signal check this session (evidence-gathering before any
fixed specification / variant-budget trial). Regime-breakdown discipline
built in from the start this time, per the lesson from the VIX/SKEW checks
(both showed pooled-vs-regime instability) -- not added as an afterthought.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

VIX_PATH = "data/vix/vix_daily_2020_2023.csv"
TRADING_DAYS_PER_YEAR = 252
RV_WINDOW = 21  # trading days, matching VIX's own ~30-calendar-day forward horizon convention
HORIZONS = {"5d": 5, "20d": 20, "60d": 60}


def main():
    print("Building MNQ daily closes (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date
    print(f"  {len(daily)} MNQ daily bars")

    print("Merging VIX...")
    vix = pd.read_csv(VIX_PATH)
    vix["date_only"] = pd.to_datetime(vix["date"], utc=True).dt.date
    panel = daily.merge(vix[["date_only", "vix_close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched trading days")

    close_arr = panel["close"].to_numpy()
    log_ret = np.r_[np.nan, np.diff(np.log(close_arr))]
    panel["log_ret"] = log_ret

    print(f"\nComputing trailing {RV_WINDOW}-day realized variance (annualized, causal) and "
          "implied variance (from VIX, causal)...")
    rv_annualized_var = np.full(len(panel), np.nan)
    for i in range(RV_WINDOW, len(panel)):
        window_rets = log_ret[i - RV_WINDOW + 1 : i + 1]
        rv_annualized_var[i] = (TRADING_DAYS_PER_YEAR / RV_WINDOW) * np.nansum(window_rets ** 2)
    panel["rv_var"] = rv_annualized_var
    panel["iv_var"] = (panel["vix_close"] / 100.0) ** 2

    panel["vrp"] = panel["iv_var"] - panel["rv_var"]

    print(f"  VRP: mean={panel['vrp'].mean():+.5f}, median={panel['vrp'].median():+.5f}, "
          f"frac positive={float((panel['vrp'] > 0).mean()):.1%} "
          "(literature expects predominantly positive -- IV normally exceeds RV)")

    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    valid = panel.dropna(subset=["vrp"]).copy()
    print(f"  {len(valid)} days with a valid VRP (post warm-up)")

    print("\n=== Check 1: does VRP predict forward MNQ returns? (full-range correlation) ===")
    print("    NOTE: block-bootstrap significance, block_size = horizon in trading days -- 5d/20d/60d "
          "forward returns are heavily overlapping, day-to-day, and naive pearsonr/ttest p-values "
          "(as an unadjusted first pass would report) badly overstate significance. Caught and fixed "
          "before trusting this result, same discipline as every other block-bootstrap use this project.")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = valid.dropna(subset=[col])
        naive_r, naive_p = stats.pearsonr(sub["vrp"], sub[col])
        res = block_bootstrap_correlation(sub["vrp"].tolist(), sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, "
              f"block-bootstrap p={res.p_value:.4f} (naive p={naive_p:.4f}), "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: extremes -- high VRP (top decile, options 'expensive' relative to recent "
          "realized vol) vs low/negative VRP (bottom decile). Block-bootstrap on each subset's own "
          "time-ordered sequence (block_size=5, a conservative choice given these are non-contiguous "
          "day selections, not a fully time-contiguous series -- disclosed approximation) ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = valid.dropna(subset=[col]).sort_values("date_only")
        hi = sub[sub["vrp"] >= sub["vrp"].quantile(0.90)]
        lo = sub[sub["vrp"] <= sub["vrp"].quantile(0.10)]
        overall_mean = sub[col].mean()
        hi_res = block_bootstrap_mean(hi[col].tolist(), block_size=5, n_bootstrap=5000, seed=0, null_value=overall_mean)
        lo_res = block_bootstrap_mean(lo[col].tolist(), block_size=5, n_bootstrap=5000, seed=0, null_value=overall_mean)
        print(f"  {label}: overall={overall_mean:+.2f} | high-VRP (n={len(hi)}) mean={hi_res.point_estimate:+.2f} "
              f"(p={hi_res.p_value:.4f} vs overall) | low-VRP (n={len(lo)}) mean={lo_res.point_estimate:+.2f} "
              f"(p={lo_res.p_value:.4f} vs overall)")

    print("\n=== Check 3: regime breakdown (by year) -- built in from the start this time, per the "
          "VIX/SKEW checks' own lesson about pooled-vs-regime instability ===")
    valid["year"] = pd.to_datetime(valid["date_only"]).dt.year
    for yr in sorted(valid["year"].unique()):
        sub = valid[valid["year"] == yr].dropna(subset=["fwd_ret_20d"])
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["vrp"], sub["fwd_ret_20d"])
        print(f"  {yr}: n={len(sub)}, 20d corr(VRP, fwd return)=r={r:+.4f} p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
