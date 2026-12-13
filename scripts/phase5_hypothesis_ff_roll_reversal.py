"""Phase 5 -- Hypothesis FF: MNQ Quarterly Contract-Roll Price-Pressure
Reversal. Tests whether the roll date's own realized price move
(concentrated systematic-fund rebalancing flow, a temporary,
non-informational order-flow shock) partially reverses over the
following 5 trading days.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_FF_PREREGISTRATION.md` -- no definition,
threshold, or window may be changed after seeing output.

Uses roll_adjust=False (raw front-month series) deliberately -- the
default back-adjustment mechanically removes the exact price jump at
each roll date this hypothesis needs to observe.
"""
from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month, _load_schedule, load_full_corpus
from engine.features.roll_adjustment import compute_roll_gaps
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (RAW, roll_adjust=False)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31), roll_adjust=False)

    daily_close = minute.resample("1D").agg({"close": "last"}).dropna()
    daily_close = daily_close[daily_close.index.dayofweek < 5]  # trading days only, matches project convention
    dates = list(daily_close.index)
    closes = daily_close["close"].to_numpy()
    date_to_pos = {d.date(): i for i, d in enumerate(dates)}

    print("Determining roll dates from the already-validated front-month schedule...")
    schedule = _load_schedule()
    full_df = load_full_corpus(start=date(2020, 1, 1), end=date(2023, 12, 31))
    roll_events = compute_roll_gaps(full_df, schedule)
    raw_roll_dates = sorted(date.fromisoformat(e.date) for e in roll_events)

    # `engine/instruments.py`'s schedule construction groups by raw UTC calendar date (same
    # construction-bug class found and fixed in H_S's own signal construction this session,
    # `PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`): Sunday's thin Globex-reopen
    # sliver gets its own schedule key, so a roll whose real volume-crossover is driven by Friday's
    # full-day data can end up LABELED under the following Sunday's date rather than Monday's.
    # Verified this does NOT corrupt the roll GAP values themselves (each of the 16 events has
    # exactly one clean, reasonable-magnitude gap, no duplication) -- it only mislabels the date,
    # which breaks a trading-day-indexed lookup (as this script's own first pass discovered: 5 of
    # 16 events silently dropped because "Sunday" isn't a key in the trading-day series). Fixed
    # here by mapping any Sunday-labeled roll date forward to the next trading day, the same
    # Sunday-merge convention already validated for H_S.
    roll_dates = [d + timedelta(days=1) if d.weekday() == 6 else d for d in raw_roll_dates]
    n_remapped = sum(1 for d in raw_roll_dates if d.weekday() == 6)
    print(f"Roll events found: {len(roll_dates)} ({n_remapped} Sunday-labeled, remapped to the following Monday)")
    for orig, d in zip(raw_roll_dates, roll_dates):
        marker = f"  <- remapped from {orig}" if orig != d else ""
        print(f"  {d}{marker}")

    rows = []
    for rd in roll_dates:
        pos = date_to_pos.get(rd)
        if pos is None or pos == 0 or pos + 5 >= len(closes):
            continue
        roll_day_ret = closes[pos] - closes[pos - 1]
        fwd_ret_5d = closes[pos + 5] - closes[pos]
        rows.append({"roll_date": rd, "roll_day_ret": roll_day_ret, "fwd_ret_5d": fwd_ret_5d})

    df = pd.DataFrame(rows)
    df = df[df["roll_day_ret"] != 0]  # zero-return roll days give no directional signal, excluded per frozen rule
    df["aligned"] = -np.sign(df["roll_day_ret"]) * df["fwd_ret_5d"]

    print(f"\nEffective bets (non-zero roll-day return): {len(df)}")
    print(df.to_string(index=False))

    res = block_bootstrap_mean(df["aligned"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS FF RESULT: Roll-day return -> 5-day reversal")
    print("=" * 78)
    print(f"n={len(df)}, mean(aligned)={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_FF {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="H_FF_quarterly_roll_pressure_reversal",
        description="Sign of MNQ's own quarterly-roll-date realized return (raw, non-back-adjusted series) "
                    "predicts a REVERSING 5-trading-day-forward return, via concentrated systematic-fund "
                    "roll flow creating temporary, non-informational price pressure",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "horizon_trading_days": 5,
                    "roll_adjust": False},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(df),
        sharpe_ratio=None,
        return_series=df["aligned"].tolist(),
        return_series_horizon="5d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
