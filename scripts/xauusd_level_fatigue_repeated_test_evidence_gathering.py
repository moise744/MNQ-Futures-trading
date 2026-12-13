"""XAU/USD track (RESEARCH_RULES.md v22.109+) -- the LEVEL FATIGUE construction
just tested on MNQ (v22.109, NULL discrimination -- ordering flips
between blocks), applied fresh to XAU/USD, per Part I Sec 2/22's own
cross-asset-independence requirement -- NOT assumed to transfer.

Does the fade reaction at the prior NY-session day's own high/low
weaken across successive same-day tests (1st vs 2nd vs 3rd+)?

Construction: identical logic to the MNQ version. "Prior day" = the
preceding NY-session trading day (reusing v22.53's own verified
infrastructure); a "test" = a bar's own high (low) coming within a
causal, volatility-scaled tolerance (10% of the prior day's own range)
of the level without breaking it, debounced by a minimum 5-minute gap
since the level's own last qualifying test that day; events bucketed by
same-day touch number; forward return in the fade direction at
5/10/15-minute horizons, compared across buckets.

Mechanism, named loser: DIMINISHING-REACTION account (fresh resting
liquidity consumed by each test) vs. NO-DIFFERENCE, both tested with
equal seriousness.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis. Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_liquidity_sweep_failure_reclaim_evidence_gathering import build_prior_day_levels

TOLERANCE_FRACTION = 0.10
MIN_GAP_BARS = 5
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_all_tests(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    prior_range = ny["prior_day_high"] - ny["prior_day_low"]
    tol = (prior_range * TOLERANCE_FRACTION).to_numpy()

    highs, lows = ny["high"].to_numpy(), ny["low"].to_numpy()
    phi, plo = ny["prior_day_high"].to_numpy(), ny["prior_day_low"].to_numpy()
    dates = ny["trade_date"].to_numpy()

    touch_dir = np.zeros(len(ny), dtype=int)
    touch_num = np.zeros(len(ny), dtype=int)
    day_res_count: dict = {}
    day_sup_count: dict = {}
    last_res_bar: dict = {}
    last_sup_bar: dict = {}

    for i in range(len(ny)):
        if np.isnan(phi[i]) or np.isnan(tol[i]):
            continue
        d = dates[i]
        is_res_test = (phi[i] - tol[i]) <= highs[i] < phi[i]
        is_sup_test = plo[i] < lows[i] <= (plo[i] + tol[i])

        if is_res_test and (d not in last_res_bar or i - last_res_bar[d] >= MIN_GAP_BARS):
            day_res_count[d] = day_res_count.get(d, 0) + 1
            touch_dir[i] = 1
            touch_num[i] = day_res_count[d]
            last_res_bar[d] = i
        elif is_sup_test and (d not in last_sup_bar or i - last_sup_bar[d] >= MIN_GAP_BARS):
            day_sup_count[d] = day_sup_count.get(d, 0) + 1
            touch_dir[i] = -1
            touch_num[i] = day_sup_count[d]
            last_sup_bar[d] = i

    ny["touch_dir"] = touch_dir
    ny["touch_num"] = touch_num
    return ny


def bucket(n: int) -> str:
    if n == 1:
        return "1st"
    if n == 2:
        return "2nd"
    return "3rd+"


def run_block(ny: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = ny[(ny.index >= pd.Timestamp(start, tz=ny.index.tz)) & (ny.index <= pd.Timestamp(end, tz=ny.index.tz))]
    marked = find_all_tests(block)
    events = marked[marked["touch_dir"] != 0].copy()
    events["bucket"] = events["touch_num"].apply(bucket)
    print(f"  n tests total: {len(events):,} -- 1st: {(events['bucket']=='1st').sum():,}, "
          f"2nd: {(events['bucket']=='2nd').sum():,}, 3rd+: {(events['bucket']=='3rd+').sum():,}")

    log_close = np.log(marked["close"])
    idx_pos = {ts: i for i, ts in enumerate(marked.index)}
    n = len(marked)

    for b in ["1st", "2nd", "3rd+"]:
        sub = events[events["bucket"] == b]
        print(f"\n  --- {b} test of the day ---")
        for h in FORWARD_HORIZONS_MIN:
            rows = []
            for ts, row in sub.iterrows():
                pos = idx_pos[ts]
                if pos + h >= n:
                    continue
                fwd = log_close.iloc[pos + h] - log_close.iloc[pos]
                fade_dir = -row["touch_dir"]
                rows.append(fwd * fade_dir)
            if len(rows) < 20:
                print(f"    horizon={h}m: n={len(rows)} (too few, skipped)")
                continue
            res = block_bootstrap_mean(rows, block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(rows):,}, fade_mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_prior_day_levels(ny)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests whether the FADE reaction at a prior-day high/low level weakens across successive")
    print("same-day tests on XAU/USD -- built fresh, not assumed to transfer from MNQ's own result.")


if __name__ == "__main__":
    main()
