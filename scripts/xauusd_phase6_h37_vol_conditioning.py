"""XAU/USD Phase 6 -- H37 regime-conditioning follow-up (prior-week
realized-range-conditioned weekly gap reversion). Implements EXACTLY the
frozen pre-registration in
`reports/XAUUSD_PHASE6_HYPOTHESIS_H37_VOL_CONDITIONING.md`. Reuses H37's own
sample and construction exactly. Nothing here may be adjusted based on the
result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
GAP_DETECT_MINUTES = 90
HORIZON = pd.Timedelta(hours=24)
H37_WORST_CASE_COST = 2.2150  # from reports/XAUUSD_PHASE5_HYPOTHESIS_H37_RESULTS.md, not recomputed


def main():
    print(f"Loading XAU/USD {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df = df.set_index("timestamp").sort_index()
    print(f"  {len(df):,} minute bars loaded")

    ts = df.index.to_series()
    gaps_minutes = ts.diff().dt.total_seconds() / 60.0
    gap_positions = np.where(gaps_minutes.to_numpy() > GAP_DETECT_MINUTES)[0]
    print(f"  Detected {len(gap_positions)} weekly gaps")

    events = []
    for i, pos in enumerate(gap_positions):
        week_close = df["close"].iloc[pos - 1]
        reopen_ts = df.index[pos]
        week_open = df["open"].iloc[pos]
        gap = week_open - week_close
        if gap == 0:
            continue
        target_ts = reopen_ts + HORIZON
        loc = df.index.get_indexer([target_ts], method="nearest")[0]
        if loc < 0 or loc >= len(df):
            continue
        price_24h = df["open"].iloc[loc]
        aligned_return = -np.sign(gap) * (price_24h - week_open)

        if i == 0:
            continue  # no prior week available
        prior_week = df.iloc[gap_positions[i - 1]:pos]
        if len(prior_week) < 30:
            continue
        prior_week_range = prior_week["high"].max() - prior_week["low"].min()

        events.append({"reopen_ts": reopen_ts, "aligned_return": aligned_return,
                        "prior_week_range": prior_week_range})

    ev = pd.DataFrame(events)
    print(f"  Effective bets with a valid prior-week range: {len(ev)}")

    median_range = ev["prior_week_range"].median()
    print(f"  Median prior-week range: {median_range:.2f} pts")
    above = ev[ev["prior_week_range"] > median_range]
    below = ev[ev["prior_week_range"] <= median_range]
    print(f"  Above-median: n={len(above)}   Below-median: n={len(below)}")

    res_above = block_bootstrap_mean(above["aligned_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    res_below = block_bootstrap_mean(below["aligned_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)

    print("\n" + "=" * 70)
    print("REGIME SPLIT (Phase 6, diagnostic) -- above-median vs below-median prior-week range")
    print("=" * 70)
    print(f"  ABOVE-median: n={res_above.n_observations}  mean={res_above.point_estimate:+.4f}  "
          f"CI=[{res_above.ci_low:+.4f},{res_above.ci_high:+.4f}]  p={res_above.p_value:.4f}")
    print(f"  BELOW-median: n={res_below.n_observations}  mean={res_below.point_estimate:+.4f}  "
          f"CI=[{res_below.ci_low:+.4f},{res_below.ci_high:+.4f}]  p={res_below.p_value:.4f}")

    print("\n" + "=" * 70)
    print(f"DECISION (frozen rule): does ABOVE-median group clear H37's own {H37_WORST_CASE_COST}pt worst-case cost?")
    print("=" * 70)
    above_significant = res_above.p_value < 0.05 and res_above.point_estimate > 0
    above_clears_cost = res_above.point_estimate > H37_WORST_CASE_COST
    if above_significant and above_clears_cost:
        finding = "GENUINE ECONOMICALLY MEANINGFUL CONCENTRATION (still requires its own full re-validation before any Category C claim)"
    elif above_significant:
        finding = "CONCENTRATES/SIGNIFICANT BUT STILL SHORT OF COST"
    else:
        finding = "NO MEANINGFUL CONCENTRATION FOUND (above-median group not even individually significant/correctly signed)"
    print(f"  {finding}")

    logged_series = above["aligned_return"].tolist()
    log_trial(
        hypothesis_id="XAU_H38_h37_vol_conditioning",
        description="H37 (weekly gap reversion) conditioned on prior-week realized range, median split -- "
                    "Phase 6 regime-discovery follow-up, analogous to H35's conditioning of H27",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "conditioning": "prior_week_range",
                     "split": "median"},
        fold_or_split="development_2008_2018",
        phase="6",
        n_bets=len(above),
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="24h_post_reopen",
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
        print(f"  H38 (above-median group) Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
