"""Phase 8 diagnostic -- follow-up to the RTH intraday characterization
(`phase8_hypothesis_s_intraday_characterization.py`), which found that
H_S's 5-trading-day hold accumulates a mean +82.5pt net gain across days
1-4, then gives back a mean -24.9pt on day 5 alone (both overnight and
RTH), with the RTH give-back concentrated in day 5's afternoon
(post-13:30 ET). This is a mechanism-consistent lead, not a mined
pattern -- it falls directly out of the day-by-day decomposition, not out
of searching many candidate exit rules for one that looks good.

This script tests it at the DAILY level first (does cutting the hold to
4 trading days actually improve the result, using the SAME daily-close
convention and SAME frozen significance/materiality rule as the core
re-validated H_S trial), before descending to any 1-minute-level
intraday exit-timing design. Does NOT change H_S's own entry rule,
breakout definition, or signal construction -- ONLY tests an alternative
EXIT horizon (4 trading days instead of 5) on top of the identical,
already-corrected signal-event list.

Uses the FULLY CORRECTED trading-day construction throughout
(`build_fully_corrected_profile`), matching the final, fully-verified
core re-validation (n=141, mean +65.81pt, p=0.0560).

Diagnostic/exploratory, Phase 8 execution-structure research on an
already-discovered mechanism -- not logged against the variant budget,
same convention as this project's other Phase 8 follow-ups on H_S
(delayed-confirmation entry, early VAL-recovery exit, hybrid stop).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile
from scripts.phase8_hypothesis_s_intraday_characterization import build_signal_events

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))

    profile = build_fully_corrected_profile(minute)
    eff_sample = build_signal_events(profile)

    closes = profile["close"].to_numpy()
    n = len(closes)
    for horizon in (4, 5):
        col = f"fwd_ret_{horizon}d"
        profile[col] = np.r_[closes[horizon:] - closes[:-horizon], [np.nan] * horizon]

    # Re-attach the two forward-return horizons to the same effective signal events used
    # by the core re-validated trial (signal_row_idx already computed, identical filter).
    idx = eff_sample["signal_row_idx"].to_numpy()
    eff_sample["fwd_ret_4d"] = [profile["fwd_ret_4d"].iloc[i] if i + 4 < n else np.nan for i in idx]
    eff_sample["fwd_ret_5d"] = [profile["fwd_ret_5d"].iloc[i] if i + 5 < n else np.nan for i in idx]
    # Day 5 alone: the incremental return from day-4's close to day-5's close.
    eff_sample["day5_alone_ret"] = eff_sample["fwd_ret_5d"] - eff_sample["fwd_ret_4d"]

    print(f"Effective signal events: {len(eff_sample)}\n")

    print("=" * 78)
    print("4-DAY HOLD vs 5-DAY HOLD -- same signal events, same daily-close convention")
    print("=" * 78)
    for horizon, col in ((4, "fwd_ret_4d"), (5, "fwd_ret_5d")):
        s = eff_sample.dropna(subset=[col])
        res = block_bootstrap_mean(s[col].tolist(), block_size=1, n_bootstrap=5000, seed=0)
        significant = res.p_value < ALPHA and res.point_estimate > 0
        material = res.point_estimate > MATERIALITY_FLOOR
        print(f"{horizon}-day hold: n={len(s)}, mean={res.point_estimate:+.2f}pt, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}], significant={significant}, material={material}")

    print("\n" + "=" * 78)
    print("DAY 5 ALONE (incremental return from day-4 close to day-5 close)")
    print("=" * 78)
    s5 = eff_sample.dropna(subset=["day5_alone_ret"])
    res5 = block_bootstrap_mean(s5["day5_alone_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"n={len(s5)}, mean={res5.point_estimate:+.2f}pt, p={res5.p_value:.4f}, "
          f"CI=[{res5.ci_low:+.2f},{res5.ci_high:+.2f}]")
    print(f"(negative and significant would mean day 5 is a genuine, systematic drag on the trade, "
          f"not noise -- decisive evidence FOR cutting the hold short or adding an intraday exit on day 5)")

    print("\n=== Regime breakdown, 4-day hold ===")
    s4 = eff_sample.dropna(subset=["fwd_ret_4d"]).copy()
    s4["year"] = pd.to_datetime(s4["date_only"]).dt.year
    for yr in sorted(s4["year"].unique()):
        sy = s4[s4["year"] == yr]
        if len(sy) < 8:
            continue
        res_y = block_bootstrap_mean(sy["fwd_ret_4d"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.2f}, p={res_y.p_value:.4f}")


if __name__ == "__main__":
    main()
