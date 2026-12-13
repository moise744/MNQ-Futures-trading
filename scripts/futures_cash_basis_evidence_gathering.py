"""Discovery-phase evidence-gathering: futures-cash basis mean reversion --
a real, documented academic finding (the futures-cash basis negatively
predicts subsequent futures returns, per the stock-index-futures mean-
reversion literature) genuinely distinct from the already-tested calendar
spread (a spread BETWEEN two futures contract months, not a basis between
the futures price and the underlying CASH index).

Mechanism: the basis (MNQ futures price minus NDX spot index level)
reflects financing-cost-driven cost-of-carry under normal conditions, but
can be temporarily pushed away from its typical level by order-flow
imbalances specific to futures (vs. spot) markets -- index arbitrageurs
correct large deviations, pulling the basis (and therefore the futures
price specifically) back toward its typical relationship with spot.
Named loser: participants trading the futures leg without reference to
its cash-index anchor, when the two have temporarily diverged from their
normal relationship for reasons unrelated to genuine information.

Data: NDX spot (Yahoo Finance, this session, boundary-verified) + MNQ's
own already-owned OHLCV. Not a pre-registered hypothesis test. Basis
tested as a DEVIATION from its own trailing average (causal), not the
raw level, since the raw level has a structural, slowly-varying
financing-cost component unrelated to any temporary mispricing. Block-
bootstrap significance throughout. No decision rule. Not logged against
the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, block_bootstrap_correlation

NDX_PATH = "data/ndx_spot/ndx_daily_2020_2023.csv"
TRAILING_WINDOW = 20  # trading days, causal
HORIZONS = {"1d": 1, "5d": 5, "20d": 20}


def main():
    print("Loading NDX spot and MNQ daily closes...")
    ndx = pd.read_csv(NDX_PATH)
    ndx["date_only"] = pd.to_datetime(ndx["date"], utc=True).dt.date

    # roll_adjust=False (NOT the default): computing a basis against an independently-sourced spot series
    # (NDX) needs the TRUE, actually-traded absolute price level -- a back-adjusted (roll_adjust=True,
    # the default) series deliberately distorts absolute price levels to preserve return continuity across
    # rolls, exactly the pitfall engine/corpus.py's own docstring warns against for absolute-level
    # comparisons. Caught by noticing an implausibly large (~861 pt) mean "basis" on the first attempt.
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31), roll_adjust=False)
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = ndx.merge(daily[["date_only", "close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched days")

    panel["basis"] = panel["close"] - panel["ndx_close"]
    print(f"\nBasis (MNQ futures - NDX spot) distribution:\n{panel['basis'].describe().round(2).to_string()}")

    panel["basis_trailing_avg"] = panel["basis"].rolling(TRAILING_WINDOW, min_periods=TRAILING_WINDOW).mean().shift(1)
    panel["basis_deviation"] = (panel["basis"] - panel["basis_trailing_avg"]).shift(1)  # causal, prior-day deviation
    panel = panel.dropna(subset=["basis_deviation"])
    print(f"  {len(panel)} days with a valid, causal basis-deviation measure")

    closes = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[closes[h:] - closes[:-h], [np.nan] * h]

    print("\n=== Check 1 (the actual claim): does an ELEVATED basis deviation predict a subsequent "
          "NEGATIVE futures return (mean reversion pulling the futures price back down toward spot)? ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "basis_deviation"])
        res = block_bootstrap_correlation(sub["basis_deviation"].tolist(), sub[col].tolist(), block_size=h,
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: extreme basis deviations only (top and bottom decile) -- should show the "
          "STRONGEST reversion if the mechanism is real ===")
    q10, q90 = panel["basis_deviation"].quantile([0.10, 0.90])
    high_dev = panel[panel["basis_deviation"] >= q90].dropna(subset=["fwd_ret_5d"])
    low_dev = panel[panel["basis_deviation"] <= q10].dropna(subset=["fwd_ret_5d"])
    res_high = block_bootstrap_mean(high_dev["fwd_ret_5d"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    res_low = block_bootstrap_mean(low_dev["fwd_ret_5d"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    baseline = panel.dropna(subset=["fwd_ret_5d"])["fwd_ret_5d"].mean()
    print(f"  High deviation (n={len(high_dev)}): mean fwd 5d={res_high.point_estimate:+.2f} "
          f"(baseline={baseline:+.2f}), p={res_high.p_value:.4f}")
    print(f"  Low deviation (n={len(low_dev)}): mean fwd 5d={res_low.point_estimate:+.2f} "
          f"(baseline={baseline:+.2f}), p={res_low.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, 5d horizon ===")
    panel2 = panel.dropna(subset=["fwd_ret_5d", "basis_deviation"]).copy()
    panel2["year"] = pd.to_datetime(panel2["date_only"]).dt.year
    for yr in sorted(panel2["year"].unique()):
        sub = panel2[panel2["year"] == yr]
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["basis_deviation"], sub["fwd_ret_5d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f} (naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
