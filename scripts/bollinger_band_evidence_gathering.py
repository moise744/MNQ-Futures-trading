"""Discovery-phase evidence-gathering: Bollinger Bands, two distinct claims
from the same well-known indicator family. Closes actual backlog debt --
catalog item #106/Q_HM27.1 (`PHASE1_KNOWLEDGE_MAP.md`, `PHASE4_PRIORITIZED_
RESEARCH_QUESTIONS.md`) flagged BB/z-score mean-reversion as "a low-prior
baseline check, not a priority" and left it untested; this closes it,
plus a second, distinct claim (squeeze/breakout) not previously catalogued.

**Explicit staleness-gate scrutiny (RESEARCH_RULES.md 0.7)**: Bollinger Bands are
one of the most well-known retail technical indicators in existence --
tested with an appropriately LOW prior stated up front, consistent with
this project's treatment of every other famous public pattern (pre-holiday
effect, turn-of-month, etc.).

Claim A -- mean-reversion (the already-catalogued, previously untested
item): price touching or exceeding a Bollinger Band (%B near 0 or 1)
should revert toward the mean. Mechanism as usually stated: bands mark
statistically extended levels (2 std devs) where mean-reversion pressure
from value-oriented participants should dominate. Named loser: momentum
chasers buying/selling at statistical extremes.

Claim B -- squeeze/breakout (new, not previously catalogued): a period of
unusually LOW band width (volatility compression, a "squeeze") should
precede a volatility EXPANSION, and the direction of the eventual breakout
from a squeeze should show continuation. Mechanism: volatility is
mean-reverting/regime-switching (well-documented, e.g. GARCH clustering);
compressed volatility periods are followed by expansion as the market
resolves accumulated uncertainty. Named loser: participants caught
positioned against a low-volatility-to-high-volatility regime transition.

Data: MNQ daily bars (resampled from 1-minute OHLCV), 2020-2023
development block. Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the variant
budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

BB_WINDOW = 20
BB_STD = 2.0
SQUEEZE_LOOKBACK = 120  # trailing window for the bandwidth percentile
SQUEEZE_PERCENTILE = 0.10  # bottom decile = "squeeze"
HORIZONS = {"5d": 5, "10d": 10, "20d": 20}
N_BOOTSTRAP = 5000


def main():
    print("Loading MNQ daily bars, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"high": "max", "low": "min", "close": "last"}).dropna()
    print(f"  {len(daily)} daily bars")

    mean = daily["close"].rolling(BB_WINDOW).mean()
    std = daily["close"].rolling(BB_WINDOW).std()
    upper = mean + BB_STD * std
    lower = mean - BB_STD * std
    daily["pct_b"] = (daily["close"] - lower) / (upper - lower)
    daily["bandwidth"] = (upper - lower) / mean

    close_arr = daily["close"].to_numpy()
    for label, h in HORIZONS.items():
        daily[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print(f"\n{'='*70}\nCLAIM A (previously catalogued, untested): BB mean-reversion -- does an "
          f"extreme %B predict reversion?\n{'='*70}")
    daily["pct_b_extreme"] = daily["pct_b"] - 0.5  # signed distance from center; reversion bet = -sign(this)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = daily.dropna(subset=[col, "pct_b_extreme"])
        res = block_bootstrap_correlation(sub["pct_b_extreme"].tolist(), sub[col].tolist(), block_size=h,
                                           n_bootstrap=N_BOOTSTRAP, seed=0)
        direction = "REVERSION (touching upper band predicts down)" if res.point_estimate < 0 else \
                    "MOMENTUM (touching upper band predicts up further)" if res.point_estimate > 0 else "flat"
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f} [{direction}]")

    # Economic check: reversion trading rule at the 10d horizon (an extreme %B day only, top/bottom decile)
    ext = daily.dropna(subset=["pct_b_extreme", "fwd_ret_10d"])
    threshold = ext["pct_b_extreme"].abs().quantile(1 - SQUEEZE_PERCENTILE)  # reuse the 10% tail definition
    extreme_days = ext[ext["pct_b_extreme"].abs() >= threshold]
    side = -np.sign(extreme_days["pct_b_extreme"])  # reversion bet
    pnl = (side * extreme_days["fwd_ret_10d"]).to_numpy()
    res_pnl = block_bootstrap_mean(list(pnl), block_size=10, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Reversion trading rule, top/bottom decile %B extremes, 10d: n={len(extreme_days)}, "
          f"mean={res_pnl.point_estimate:+.2f}pt, p={res_pnl.p_value:.4f}")

    print(f"\n{'='*70}\nCLAIM B (new): squeeze predicts volatility EXPANSION\n{'='*70}")
    daily["bandwidth_pctile"] = daily["bandwidth"].rolling(SQUEEZE_LOOKBACK).apply(
        lambda x: stats.percentileofscore(x, x.iloc[-1]) / 100.0, raw=False)
    daily["squeeze"] = daily["bandwidth_pctile"] <= SQUEEZE_PERCENTILE
    print(f"  {daily['squeeze'].sum()} squeeze days identified (bottom {int(SQUEEZE_PERCENTILE*100)}% "
          f"bandwidth, trailing {SQUEEZE_LOOKBACK}d)")

    # Realized volatility in the N days AFTER a squeeze day, vs. unconditional baseline.
    daily["fwd_realized_vol_10d"] = daily["close"].pct_change().rolling(10).std().shift(-10)
    squeeze_days = daily.dropna(subset=["squeeze", "fwd_realized_vol_10d"])
    sq = squeeze_days[squeeze_days["squeeze"]]
    non_sq = squeeze_days[~squeeze_days["squeeze"]]
    res_sq_vol = block_bootstrap_mean(sq["fwd_realized_vol_10d"].tolist(), block_size=10,
                                       n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Post-squeeze 10d realized vol: n={len(sq)}, mean={res_sq_vol.point_estimate:.5f}")
    print(f"  Non-squeeze 10d realized vol:  n={len(non_sq)}, mean={non_sq['fwd_realized_vol_10d'].mean():.5f}")
    from engine.features.significance import block_bootstrap_difference
    res_diff_vol = block_bootstrap_difference(sq["fwd_realized_vol_10d"].tolist(),
                                               non_sq["fwd_realized_vol_10d"].tolist(),
                                               block_size_a=10, block_size_b=10, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Difference (squeeze minus non-squeeze): {res_diff_vol.point_estimate:+.5f}, "
          f"p={res_diff_vol.p_value:.4f} (theory predicts POSITIVE -- squeeze should precede HIGHER vol)")

    print(f"\n{'='*70}\nCLAIM B continued: does the BREAKOUT DIRECTION after a squeeze predict "
          f"continuation?\n{'='*70}")
    # Breakout direction: sign of the return on the squeeze day itself vs. the prior close (a simple,
    # honest proxy for "which way price broke out of the compression" -- not fitted).
    sq2 = sq.copy()
    sq2["breakout_dir"] = np.sign(sq2["close"].diff())
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = daily.loc[sq2.index].dropna(subset=[col])
        sub = sub.join(sq2[["breakout_dir"]], how="inner").dropna(subset=["breakout_dir", col])
        if len(sub) < 20:
            continue
        side = sub["breakout_dir"]
        pnl = (side * sub[col]).to_numpy()
        res = block_bootstrap_mean(list(pnl), block_size=h, n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"  {label}: n={len(sub)}, mean P&L={res.point_estimate:+.2f}pt, p={res.p_value:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
