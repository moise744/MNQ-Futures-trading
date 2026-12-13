"""Phase 8 diagnostic -- adds a genuine, causal RE-ENTRY rule on top of the
day-5 midday profit-take overlay (`phase8_hypothesis_s_intraday_day5_midday_exit.py`),
completing both halves of the owner's original request: "execute there
take some profits and if the mechanism or edge still hold on our day
timeframe we keep finding entries."

THE COMBINED RULE (single, pre-specified, no threshold-tuning, no
look-ahead):
  1. Hold days 1-4 exactly as H_S's own validated construction already
     does -- completely unchanged.
  2. On day 5, track the position's own running peak CLOSE price up
     through 12:00 ET (the same, already-tested exit time).
  3. At the first 1-minute bar at or after 12:00 ET, exit (lock in
     whatever gain exists at that point) -- identical to the already-
     tested midday-exit overlay.
  4. RE-ENTRY TRIGGER (causal -- uses only information available at each
     later minute, never the day's own future close): scanning forward
     minute-by-minute for the REST of day 5's RTH session, if price
     recovers to close at or above the pre-exit running peak (step 2),
     re-enter the FULL position at that bar's close and hold to day 5's
     actual close. This reuses an already-established reference point
     (the morning's own peak) rather than inventing a new tuned
     threshold -- the mechanism-consistent story is "if price reclaims
     where it already showed strength, the midday giveback was
     consolidation, not a reversal; if it doesn't, staying out was
     correct."
  5. If no bar ever reclaims the peak before day 5's close, the exit
     from step 3 stands (no re-entry) -- exactly the already-tested
     overlay's result for that event.

Days 1-4 are identical across all three arms compared below (baseline,
exit-only, exit+re-entry) -- entry_close is the same anchor in all three,
so full 5-day forward return = (whatever happens through day 5) - entry.

Uses the FULLY CORRECTED trading-day construction and the identical
n=141 signal-event list as the core re-validated H_S trial.

Diagnostic/exploratory, Discovery-phase per RESEARCH_RULES.md 0.20 -- not logged
against the variant budget, same convention as this project's other
Phase 8 execution-structure follow-ups on H_S.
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

    baseline_rets, exit_only_rets, exit_reentry_rets = [], [], []
    reentered_flags = []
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
        if len(day5_bars) < 30:
            skipped += 1
            continue

        day5_close = day5_bars["close"].iloc[-1]
        before_exit = day5_bars[day5_bars["ny_time"] < DAY5_EXIT_TIME]
        at_or_after_exit = day5_bars[day5_bars["ny_time"] >= DAY5_EXIT_TIME]
        if len(before_exit) == 0 or len(at_or_after_exit) == 0:
            skipped += 1
            continue

        running_peak = before_exit["close"].max()
        exit_price = at_or_after_exit["close"].iloc[0]

        # Causal re-entry scan: strictly after the exit bar, first close >= running_peak.
        after_exit = at_or_after_exit.iloc[1:]
        reentry_hits = after_exit[after_exit["close"] >= running_peak]
        reentered = len(reentry_hits) > 0

        baseline_rets.append(day5_close - entry_close)
        exit_only_rets.append(exit_price - entry_close)
        if reentered:
            reentry_price = reentry_hits["close"].iloc[0]
            combined = (exit_price - entry_close) + (day5_close - reentry_price)
        else:
            combined = exit_price - entry_close
        exit_reentry_rets.append(combined)
        reentered_flags.append(reentered)

    print(f"(day-5 data missing/incomplete for {skipped} events -- excluded from all arms, paired comparison)")
    n_reentered = sum(reentered_flags)
    print(f"Re-entry triggered in {n_reentered}/{len(reentered_flags)} events "
          f"({n_reentered/len(reentered_flags)*100:.1f}%)\n")

    base = pd.Series(baseline_rets)
    exit_only = pd.Series(exit_only_rets)
    combined = pd.Series(exit_reentry_rets)

    print("=" * 78)
    print("THREE-WAY COMPARISON: baseline (day-5 close) vs exit-only (12:00 ET) vs exit+re-entry")
    print("=" * 78)
    for label, s in (("BASELINE (day-5 close)", base),
                      ("EXIT-ONLY (12:00 ET)", exit_only),
                      ("EXIT + RE-ENTRY", combined)):
        res = block_bootstrap_mean(s.tolist(), block_size=1, n_bootstrap=5000, seed=0)
        significant = res.p_value < ALPHA and res.point_estimate > 0
        material = res.point_estimate > MATERIALITY_FLOOR
        print(f"{label:<26}: n={len(s)}, mean={res.point_estimate:+.2f}pt, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}], significant={significant}, material={material}")

    diff_vs_baseline = combined - base
    res_d1 = block_bootstrap_mean(diff_vs_baseline.tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"\nPAIRED DIFFERENCE (exit+re-entry MINUS baseline): mean={res_d1.point_estimate:+.2f}pt, "
          f"p={res_d1.p_value:.4f}, CI=[{res_d1.ci_low:+.2f},{res_d1.ci_high:+.2f}]")
    print(f"Improved vs baseline in {(diff_vs_baseline > 0).sum()}/{len(diff_vs_baseline)} events "
          f"({(diff_vs_baseline > 0).mean()*100:.1f}%)")

    diff_vs_exit_only = combined - exit_only
    res_d2 = block_bootstrap_mean(diff_vs_exit_only.tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"\nPAIRED DIFFERENCE (exit+re-entry MINUS exit-only): mean={res_d2.point_estimate:+.2f}pt, "
          f"p={res_d2.p_value:.4f}, CI=[{res_d2.ci_low:+.2f},{res_d2.ci_high:+.2f}]")
    print(f"(isolates the re-entry rule's own marginal contribution, holding the midday-exit decision fixed)")


if __name__ == "__main__":
    main()
