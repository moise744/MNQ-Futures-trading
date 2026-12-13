"""Phase 8 diagnostic -- first genuine 1-MINUTE-LEVEL intraday execution
overlay on top of H_S's frozen, unchanged daily mechanism, per the
owner's explicit request: study the mechanism, then use lower-timeframe
(1-minute) data to find tactical profit-taking opportunities WITHIN the
already-validated 5-day hold, WITHOUT changing H_S's own daily-level
parameters (entry rule, breakout definition, materiality floor, or the
5-trading-day hold horizon itself).

Motivated directly by two descriptive findings from this session's
diagnostics, not by searching many candidate rules for one that looks
good:
  1. `phase8_hypothesis_s_intraday_characterization.py`: RTH sessions
     account for 79.5% of H_S's net 5-day move; day 5 alone gives back a
     mean -24.9pt (both overnight and RTH), with the RTH give-back
     concentrated after ~12:00-13:30 ET.
  2. `phase8_hypothesis_s_day5_giveback_check.py`: a DAILY-level 4-day
     hold recovers significance (p=0.0104 vs the 5-day hold's p=0.0560),
     but "day 5 alone" is not independently significant (p=0.53) --
     meaning day 5 should NOT simply be dropped as a parameter change
     (which the owner explicitly ruled out), but an INTRADAY overlay
     that only shortens day 5's exposure, while leaving the daily
     mechanism's own 5-day definition untouched, is worth testing on its
     own terms.

THE RULE (single, pre-specified, no threshold-tuning): on day 5 only,
exit at the first 1-minute bar at or after 12:00 ET (the RTH session's
own midpoint, and roughly where the TOD profile's peak-to-decline
transition was observed) instead of waiting for day 5's own close. Days
1-4 and the entry are completely unchanged. This is the simplest
possible test of the idea -- a fixed, round, non-curve-fit clock time,
not a tuned point/ATR threshold -- specifically to avoid the
overfitting/threshold-mining risk RESEARCH_RULES.md 0.7's curve-fitting check
warns about.

Uses the FULLY CORRECTED trading-day construction and the identical
n=141 signal-event list as the core re-validated H_S trial.

Diagnostic/exploratory, Discovery-phase per RESEARCH_RULES.md 0.20 (not yet a
frozen Validation-phase claim) -- not logged against the variant budget,
same convention as this project's other Phase 8 execution-structure
follow-ups on H_S.
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile
from scripts.phase8_hypothesis_s_intraday_characterization import build_signal_events

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
DAY5_EXIT_TIME = time(12, 0)


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    ny_index = minute.index.tz_convert("America/New_York")
    minute["ny_date"] = ny_index.date
    minute["ny_time"] = ny_index.time

    profile = build_fully_corrected_profile(minute)
    eff_sample = build_signal_events(profile)
    print(f"Effective signal events: {len(eff_sample)}\n")

    all_trading_dates = list(profile["date_only"])
    minute_by_date = {d: g.sort_index() for d, g in minute.groupby("ny_date")}

    def price_at_or_after(day_bars: pd.DataFrame, t: time):
        after = day_bars[day_bars["ny_time"] >= t]
        if len(after) == 0:
            return None
        return after["close"].iloc[0]

    baseline_rets, overlay_rets = [], []
    skipped = 0
    for _, row in eff_sample.iterrows():
        signal_pos = int(row["signal_row_idx"])
        entry_close = row["close"]
        pos5 = signal_pos + 5
        if pos5 >= len(all_trading_dates):
            continue
        day5_date = all_trading_dates[pos5]
        if day5_date not in minute_by_date:
            skipped += 1
            continue
        day5_bars = minute_by_date[day5_date]
        day5_close = day5_bars["close"].iloc[-1]
        day5_midday_price = price_at_or_after(day5_bars, DAY5_EXIT_TIME)
        if day5_midday_price is None:
            skipped += 1
            continue
        baseline_rets.append(day5_close - entry_close)
        overlay_rets.append(day5_midday_price - entry_close)

    print(f"(day-5 data missing/incomplete for {skipped} events -- excluded from both arms, paired comparison)\n")

    base = pd.Series(baseline_rets)
    over = pd.Series(overlay_rets)

    print("=" * 78)
    print("BASELINE (hold to day-5 close, current validated construction) vs OVERLAY (exit day-5 at 12:00 ET)")
    print("=" * 78)
    for label, s in (("BASELINE (day-5 close)", base), ("OVERLAY (day-5 12:00 ET exit)", over)):
        res = block_bootstrap_mean(s.tolist(), block_size=1, n_bootstrap=5000, seed=0)
        significant = res.p_value < ALPHA and res.point_estimate > 0
        material = res.point_estimate > MATERIALITY_FLOOR
        print(f"{label}: n={len(s)}, mean={res.point_estimate:+.2f}pt, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}], significant={significant}, material={material}")

    diff = over - base
    res_diff = block_bootstrap_mean(diff.tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"\nPAIRED DIFFERENCE (overlay - baseline): mean={res_diff.point_estimate:+.2f}pt, "
          f"p={res_diff.p_value:.4f}, CI=[{res_diff.ci_low:+.2f},{res_diff.ci_high:+.2f}]")
    n_improved = (diff > 0).sum()
    print(f"Improved in {n_improved}/{len(diff)} events ({n_improved/len(diff)*100:.1f}%)")


if __name__ == "__main__":
    main()
