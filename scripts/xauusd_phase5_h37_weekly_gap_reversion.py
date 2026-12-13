"""XAU/USD Phase 5 -- Hypothesis H37 (weekly Sunday-reopen gap reversion)
test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H37_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
GAP_DETECT_MINUTES = 90
HORIZON = pd.Timedelta(hours=24)
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading XAU/USD {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df = df.set_index("timestamp").sort_index()
    print(f"  {len(df):,} minute bars loaded")

    ts = df.index.to_series()
    gaps_minutes = ts.diff().dt.total_seconds() / 60.0
    gap_positions = np.where(gaps_minutes.to_numpy() > GAP_DETECT_MINUTES)[0]
    print(f"  Detected {len(gap_positions)} weekly gaps (>{GAP_DETECT_MINUTES}min)")

    events = []
    for pos in gap_positions:
        week_close = df["close"].iloc[pos - 1]
        reopen_ts = df.index[pos]
        week_open = df["open"].iloc[pos]
        reopen_spread = df["spread"].iloc[pos]
        gap = week_open - week_close
        if gap == 0:
            continue
        target_ts = reopen_ts + HORIZON
        loc = df.index.get_indexer([target_ts], method="nearest")[0]
        if loc < 0 or loc >= len(df):
            continue
        price_24h = df["open"].iloc[loc]
        spread_24h = df["spread"].iloc[loc]
        target_return = price_24h - week_open
        aligned_return = -np.sign(gap) * target_return
        events.append({"reopen_ts": reopen_ts, "gap": gap, "aligned_return": aligned_return,
                        "reopen_spread": reopen_spread, "spread_24h": spread_24h})

    ev = pd.DataFrame(events)
    print(f"  Effective bets (non-zero gap, valid 24h read): {len(ev)}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- weekly gap reversion, one-sided positive")
    print("=" * 70)
    result = block_bootstrap_mean(ev["aligned_return"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  n={result.n_observations}  mean={result.point_estimate:+.4f}  "
          f"CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  p={result.p_value:.4f}")

    significant = result.p_value < 0.05
    correctly_signed = result.point_estimate > 0
    logged_series = ev["aligned_return"].tolist()

    if not significant:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif not correctly_signed:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={result.p_value:.4f} < 0.05 but mean={result.point_estimate:+.4f} is NOT positive"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- cost-net check")
        print("=" * 70)
        best_case = np.array([
            round_trip_spread_cost_points(e, x)
            for e, x in zip(ev["reopen_spread"], ev["spread_24h"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        mean_edge = ev["aligned_return"].mean()
        print(f"  mean signed edge return = {mean_edge:.4f}")
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {mean_edge > mean_cost}")
        if mean_edge > mean_cost:
            decision, reason = "CATEGORY C", f"p={result.p_value:.4f}, mean {mean_edge:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={result.p_value:.4f}, mean {mean_edge:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H37_weekly_gap_reversion",
        description="Weekly Sunday-reopen gap (Fri close -> Sun 00:00 UTC reopen), tested for partial "
                    "reversion within 24 hours of reopening -- first XAU/USD test of the weekly closure "
                    "specifically",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "horizon_hours": 24,
                    "gap_detect_minutes": GAP_DETECT_MINUTES},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=result.n_observations,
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
        print(f"  H37 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
