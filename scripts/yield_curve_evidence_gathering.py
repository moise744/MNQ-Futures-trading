"""Discovery-phase evidence-gathering: Treasury yield curve slope (10yr
minus 3mo, ^TNX - ^IRX) as a macro risk-regime signal predicting MNQ
forward returns. Genuinely new to this project (confirmed via grep --
only ever mentioned in book-reading notes, never tested).

Mechanism (0.6): the classic, extremely well-documented yield-curve-
inversion literature (Estrella & Mishkin 1998 and descendants; the NY
Fed's own preferred recession-probability input uses exactly this 10yr-3mo
spread). An inverted curve (spread negative -- short rates above long
rates) signals tightening financial conditions and elevated recession
risk, historically preceding equity weakness with a lag measured in
months, not days. Named loser: equity participants not monitoring the
curve, caught by the macro deterioration it has already priced.

Tested BOTH the level (is the curve currently inverted) and recent change
(is it inverting/steepening), against forward MNQ returns at several
horizons -- including longer, multi-month horizons matching the
literature's own typical lag (this is explicitly NOT expected to be a
short-horizon signal; testing it at 1-5 day horizons would be testing a
strawman version of the claim).

Data: ^TNX and ^IRX (Yahoo Finance, this session, `build_yield_curve_
dataset.py`) + MNQ's own already-owned OHLCV. Not a pre-registered
hypothesis test. Block-bootstrap significance throughout. No decision
rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

TNX_PATH = "data/yield_curve/tnx_daily_2020_2023.csv"
IRX_PATH = "data/yield_curve/irx_daily_2020_2023.csv"
# Horizons matched to the literature's own typical lag (months, not days) -- 1d/5d included only as a
# "this should NOT show anything" sanity check, not the actual claim being tested.
HORIZONS = {"1d": 1, "5d": 5, "20d": 20, "60d": 60, "120d": 120}


def main():
    print("Loading yield curve data and MNQ daily closes...")
    tnx = pd.read_csv(TNX_PATH)
    tnx["date_only"] = pd.to_datetime(tnx["date"], utc=True).dt.date
    irx = pd.read_csv(IRX_PATH)
    irx["date_only"] = pd.to_datetime(irx["date"], utc=True).dt.date

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = daily[["date_only", "close"]].merge(tnx[["date_only", "tnx_close"]], on="date_only", how="inner")
    panel = panel.merge(irx[["date_only", "irx_close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel["spread"] = panel["tnx_close"] - panel["irx_close"]
    print(f"  {len(panel)} matched days. Spread range: {panel['spread'].min():.2f} to "
          f"{panel['spread'].max():.2f}pp. Inverted (spread<0) on {(panel['spread']<0).sum()} days "
          f"({100*(panel['spread']<0).mean():.1f}%)")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print("\n=== Check 1: curve LEVEL (spread) vs. forward MNQ return -- the core inversion-predicts-"
          "weakness claim ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "spread"])
        res = block_bootstrap_correlation(sub["spread"].tolist(), sub[col].tolist(), block_size=max(h, 1),
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: inverted-curve REGIME (spread<0) vs. normal-curve regime, 60d forward "
          "(the literature's own typical lag) ===")
    inverted = panel[panel["spread"] < 0].dropna(subset=["fwd_ret_60d"])
    normal = panel[panel["spread"] >= 0].dropna(subset=["fwd_ret_60d"])
    res_inv = block_bootstrap_mean(inverted["fwd_ret_60d"].tolist(), block_size=60, n_bootstrap=5000, seed=0)
    res_norm = block_bootstrap_mean(normal["fwd_ret_60d"].tolist(), block_size=60, n_bootstrap=5000, seed=0)
    print(f"  Inverted (n={len(inverted)}): mean={res_inv.point_estimate:+.2f}pt, p={res_inv.p_value:.4f}")
    print(f"  Normal   (n={len(normal)}): mean={res_norm.point_estimate:+.2f}pt, p={res_norm.p_value:.4f}")

    print("\n=== Check 3: recent 20d CHANGE in spread (steepening/flattening momentum) vs. forward return ===")
    panel["spread_chg_20d"] = panel["spread"].diff(20)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "spread_chg_20d"])
        res = block_bootstrap_correlation(sub["spread_chg_20d"].tolist(), sub[col].tolist(), block_size=max(h, 1),
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, 60d horizon, curve level ===")
    panel2 = panel.dropna(subset=["fwd_ret_60d", "spread"]).copy()
    panel2["year"] = pd.to_datetime(panel2["date_only"]).dt.year
    for yr in sorted(panel2["year"].unique()):
        sub = panel2[panel2["year"] == yr]
        if len(sub) < 30:
            continue
        r, p = stats.pearsonr(sub["spread"], sub["fwd_ret_60d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f}")

    print("\n=== Check 5: Check 1's 120d result (r=-0.483, p=0.006) is WRONG-SIGNED vs. the classic theory "
          "(inversion should predict WEAKNESS, i.e. positive spread-return correlation, not negative) -- "
          "and Check 4 shows 2020/2022 directly CONTRADICT each other (r=+0.48 vs r=-0.38). Does the pooled "
          "result survive excluding 2022 (the rate-hiking-cycle bottom, immediately followed by the 2023 "
          "rally -- the likely driver, analogous to this session's repeated 2020-COVID-artifact pattern)? ===")
    panel3 = panel.dropna(subset=["fwd_ret_120d", "spread"]).copy()
    panel3["year"] = pd.to_datetime(panel3["date_only"]).dt.year
    ex2022 = panel3[panel3["year"] != 2022]
    r_ex, p_ex = stats.pearsonr(ex2022["spread"], ex2022["fwd_ret_120d"])
    print(f"  120d correlation EXCLUDING 2022: n={len(ex2022)}, naive r={r_ex:+.4f}, p={p_ex:.4f} "
          f"(full-sample was r=-0.4832, p=0.0060)")

    inverted_ex = panel[(panel["spread"] < 0) & (pd.to_datetime(panel["date_only"]).dt.year != 2022)]
    inverted_ex = inverted_ex.dropna(subset=["fwd_ret_60d"])
    if len(inverted_ex) >= 20:
        res_inv_ex = block_bootstrap_mean(inverted_ex["fwd_ret_60d"].tolist(), block_size=60,
                                           n_bootstrap=5000, seed=0)
        print(f"  Check 2's inverted-regime 60d result EXCLUDING 2022: n={len(inverted_ex)}, "
              f"mean={res_inv_ex.point_estimate:+.2f}pt, p={res_inv_ex.p_value:.4f} "
              f"(full-sample was +909.64pt, p=0.0092)")
    else:
        print(f"  Too few inverted-regime days outside 2022 (n={len(inverted_ex)}) for a meaningful check "
              f"-- itself telling: most of the sample's curve inversion IS 2022.")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
