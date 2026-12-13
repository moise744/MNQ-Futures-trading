"""Phase 5 -- Hypothesis NN: Overnight Gap-Fill Reversion.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_NN_PREREGISTRATION.md` -- construction, decision
rule, and sample fixed before this script was run.
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import HOLIDAY_MERGE_DATES

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
RTH_START = time(9, 30)
RTH_END = time(16, 0)
GAP_60M_CUTOFF = time(10, 30)
SECONDARY_GAP_THRESHOLD = 10.0


def build_corrected_trading_date(minute: pd.DataFrame) -> pd.DataFrame:
    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    ny_date = np.array(ny_index.date, dtype=object)
    ny_weekday = ny_index.to_series(index=m.index).dt.weekday.to_numpy()
    ny_time = ny_index.to_series(index=m.index).dt.time.to_numpy()

    adjusted_date = ny_date.copy()
    for i in np.where(ny_weekday == 6)[0]:
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adjusted_date)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date
    m["ny_time"] = ny_time
    return m


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    m = build_corrected_trading_date(minute)

    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}
    trading_dates = sorted(rth_by_date.keys())
    print(f"Total corrected trading days with RTH bars: {len(trading_dates)}")

    events = []
    skipped_thin_rth = 0
    skipped_no_60m = 0
    for i in range(1, len(trading_dates)):
        d = trading_dates[i]
        prior_d = trading_dates[i - 1]
        day_bars = rth_by_date[d]
        prior_bars = rth_by_date[prior_d]
        if len(day_bars) < 30 or len(prior_bars) < 30:
            skipped_thin_rth += 1
            continue
        rth_open = day_bars["open"].iloc[0]
        prior_rth_close = prior_bars["close"].iloc[-1]
        gap = rth_open - prior_rth_close
        if gap == 0:
            continue
        early = day_bars[day_bars["ny_time"] < GAP_60M_CUTOFF]
        if len(early) == 0:
            skipped_no_60m += 1
            continue
        price_60m = early["close"].iloc[-1]
        target_return = price_60m - rth_open
        aligned_return = -np.sign(gap) * target_return
        events.append({"date": d, "gap": gap, "target_return": target_return,
                        "aligned_return": aligned_return})

    ev = pd.DataFrame(events)
    print(f"Days skipped (thin RTH, either day): {skipped_thin_rth}; days skipped (no bar before 10:30): {skipped_no_60m}")
    print(f"Effective bets (non-zero-gap days with a valid 60-min read): {len(ev)}")

    res = block_bootstrap_mean(ev["aligned_return"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS NN RESULT: overnight gap -> 60-min RTH partial reversion")
    print("=" * 78)
    print(f"n={len(ev)}, mean={res.point_estimate:+.4f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_NN {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Secondary, descriptive: |gap| >= 10pt subset (threshold-artifact check, RESEARCH_RULES.md 0.7) ===")
    big = ev[ev["gap"].abs() >= SECONDARY_GAP_THRESHOLD]
    if len(big) >= 10:
        res_big = block_bootstrap_mean(big["aligned_return"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
        print(f"n={len(big)}, mean={res_big.point_estimate:+.4f} pts, p={res_big.p_value:.4f}")
    else:
        print(f"n={len(big)} too small to report")

    print("\n=== Regime breakdown (descriptive) ===")
    ev2 = ev.copy()
    ev2["year"] = pd.to_datetime(ev2["date"]).dt.year
    for yr in sorted(ev2["year"].unique()):
        sy = ev2[ev2["year"] == yr]
        if len(sy) < 8:
            continue
        res_y = block_bootstrap_mean(sy["aligned_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.4f}, p={res_y.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_NN_overnight_gap_fill_reversion",
        description="Overnight RTH-close-to-RTH-open gap, tested for partial reversion within the first 60 "
                    "minutes of RTH (09:30-10:30 ET) -- directional gap-fill mechanism, distinct from the "
                    "already-closed magnitude-only gap-vs-range finding",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "horizon": "60min_post_rth_open",
                    "rth_start": "09:30", "gap_60m_cutoff": "10:30"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(ev),
        sharpe_ratio=None,
        return_series=ev["aligned_return"].tolist(),
        return_series_horizon="60min_post_rth_open",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
