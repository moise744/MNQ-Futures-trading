"""XAU/USD Phase 5 -- Hypothesis H48 (intraday 5-minute Bollinger-Band
mean-reversion) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H48_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_correlation
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2003-05-05"
SAMPLE_END = "2018-12-31"
BAR_RULE = "5min"
BAND_WINDOW = 20
BAND_WIDTH = 2.0
FORWARD_BARS = 10
BLOCK_SIZE = 20


def main():
    print(f"Loading XAU/USD {SAMPLE_START} -> {SAMPLE_END}, resampling to {BAR_RULE}...")
    m1 = load_range(SAMPLE_START, SAMPLE_END)
    bars = resample(m1, BAR_RULE)
    print(f"  {len(bars):,} {BAR_RULE} bars")

    roll_mean = bars["close"].rolling(BAND_WINDOW, min_periods=BAND_WINDOW).mean()
    roll_std = bars["close"].rolling(BAND_WINDOW, min_periods=BAND_WINDOW).std()
    upper = roll_mean + BAND_WIDTH * roll_std
    lower = roll_mean - BAND_WIDTH * roll_std

    upper_dev = bars["close"] - upper   # positive when touching/exceeding the upper band
    lower_dev = bars["close"] - lower   # negative when touching/exceeding the lower band

    # Guard against degenerate (zero-variance) rolling windows -- e.g. flat/illiquid periods
    # where roll_std == 0 collapses upper==lower==roll_mean, making a flat close spuriously
    # satisfy BOTH close>=upper and close<=lower simultaneously with a meaningless zero
    # deviation. Caught via direct boundary-case verification before trusting the first run
    # (this project's own standing discipline): 37,403 of ~53,455 "touches" in a 2003-2005
    # diagnostic subsample had signed_deviation == 0 exactly -- economically meaningless noise
    # contaminating the real signal. A valid touch requires genuine, nonzero rolling variance.
    valid_window = roll_std > 0

    signed_deviation = pd.Series(np.nan, index=bars.index)
    touched_upper = (bars["close"] >= upper) & valid_window
    touched_lower = (bars["close"] <= lower) & valid_window
    signed_deviation[touched_upper] = upper_dev[touched_upper]
    signed_deviation[touched_lower] = lower_dev[touched_lower]

    log_close = np.log(bars["close"].to_numpy())
    fwd_ret = np.full(len(bars), np.nan)
    fwd_ret[:-FORWARD_BARS] = log_close[FORWARD_BARS:] - log_close[:-FORWARD_BARS]
    bars["fwd_ret"] = fwd_ret
    bars["signed_deviation"] = signed_deviation
    bars["entry_spread"] = bars["spread"]
    bars["exit_spread"] = bars["spread"].shift(-FORWARD_BARS)

    events = bars.dropna(subset=["signed_deviation", "fwd_ret"]).reset_index(drop=True)
    print(f"  Valid band-touch events with a forward return: {len(events):,}")
    print(f"  Upper-band touches: {(events['signed_deviation'] > 0).sum():,}, "
          f"lower-band touches: {(events['signed_deviation'] < 0).sum():,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- correlation(signed_deviation, fwd_ret) -- requires p<0.05 AND NEGATIVE (reversion)")
    print("=" * 70)
    result = block_bootstrap_correlation(
        events["signed_deviation"].tolist(), events["fwd_ret"].tolist(),
        block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"  n={result.n_observations}  r={result.point_estimate:+.4f}  "
          f"CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  p={result.p_value:.4f}")

    significant = result.p_value < 0.05
    correctly_signed = result.point_estimate < 0
    # Direction-adjusted edge return: reversion means fading the deviation's own sign.
    events["signed_edge_return"] = -np.sign(events["signed_deviation"]) * events["fwd_ret"]
    logged_series = events["signed_edge_return"].tolist()

    if not significant:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif not correctly_signed:
        decision, reason = "FALSIFIED (wrong-signed)", f"p={result.p_value:.4f} < 0.05 but r is NOT negative"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- cost-net check")
        print("=" * 70)
        best_case = np.array([
            round_trip_spread_cost_points(e, x) if pd.notna(e) and pd.notna(x) else np.nan
            for e, x in zip(events["entry_spread"], events["exit_spread"])
        ])
        best_case = best_case[~np.isnan(best_case)]
        mean_cost = float(best_case.mean())
        mean_edge = events["signed_edge_return"].mean()
        print(f"  mean signed edge return = {mean_edge:.5f}")
        print(f"  mean round-trip cost = {mean_cost:.5f}")
        print(f"  Exceeds cost? {mean_edge > mean_cost}")
        if mean_edge > mean_cost:
            decision, reason = "CATEGORY C", f"p={result.p_value:.4f}, mean {mean_edge:.5f} exceeds cost {mean_cost:.5f}"
        else:
            decision, reason = "CATEGORY B", f"p={result.p_value:.4f}, mean {mean_edge:.5f} does not exceed cost {mean_cost:.5f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H48_intraday_bollinger_reversion_CORRECTED",
        description="CORRECTED re-run of XAU_H48_intraday_bollinger_reversion (trial 49, logged "
                    "2026-08-23T09:09:53Z). The original run had a construction bug: rolling 20-bar "
                    "std-dev windows with zero variance (flat/illiquid periods, common in the thin "
                    "early-2003-era 5-minute corpus) collapsed upper==lower==roll_mean, causing a flat "
                    "close to spuriously satisfy BOTH close>=upper and close<=lower simultaneously with a "
                    "meaningless zero-valued 'deviation' -- caught via direct boundary-case verification "
                    "(37,403 of 53,455 'touches' in a 2003-2005 diagnostic subsample had signed_deviation "
                    "exactly 0, essentially impossible for genuine floating-point band distances) before "
                    "the buggy result was ever externally reported or trusted. Fixed by requiring "
                    "roll_std > 0 for a touch to be valid. This is the SAME pre-registered hypothesis "
                    "(construction, sample, decision rule all unchanged from the frozen pre-registration) "
                    "with an implementation bug corrected, not a new or re-specified hypothesis "
                    "(RESEARCH_RULES.md 0.7/0.20) -- following the same precedent as this project's own MNQ-track "
                    "JJJ pooled-P&L correction and H10 day-of-week UTC-midnight bug, both caught and fixed "
                    "before being trusted, without constituting a new hypothesis test. Intraday (5-minute) "
                    "Bollinger-Band mean-reversion, full 2003-2018 development block, motivated by Boris "
                    "Schlossberg's own repeated live-trading claim that gold's dominant regime at scalping "
                    "timeframes is mean-reversion not trend (Kathy Lien Research Foundation study), a "
                    "genuinely new short-horizon-specific reversion construction distinct from this track's "
                    "own already-closed daily (H4) and weekly (H21, H33) reversion tests",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "bar_rule": BAR_RULE,
                     "band_window": BAND_WINDOW, "band_width": BAND_WIDTH, "forward_bars": FORWARD_BARS,
                     "block_size": BLOCK_SIZE},
        fold_or_split="development_2003_2018",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="10_bars_5min",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")

    print("\n" + "=" * 70)
    print("DSR CHECK (mandatory per standing requirement)")
    print("=" * 70)
    trials = load_all_trials()
    trial_sharpes = [sharpe_ratio(t.return_series) for t in trials if t.return_series and len(t.return_series) >= 3]
    n_trials = len(trials)
    if len(logged_series) >= 3 and np.std(logged_series) > 0:
        dsr = deflated_sharpe_ratio(logged_series, trial_sharpes, n_trials=n_trials)
        print(f"  H48 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
