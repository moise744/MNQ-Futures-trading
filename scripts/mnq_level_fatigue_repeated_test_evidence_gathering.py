"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.108+) --
a genuinely novel construction never tested in this program: LEVEL
FATIGUE -- does the market's reaction to a repeated intraday test of
the SAME prior-day high/low level weaken with each successive test?

Every prior level-based screen in this program (liquidity sweep, v21.3;
absorption near objective levels, v22.6; overnight-level sweep, v21.6;
swing-point sweep, v22.13) counts only the FIRST touch of a level per
day. None ask whether a level's own reaction changes across multiple
touches within the same day -- a well-known microstructure intuition
(resting orders/liquidity at a level are a finite resource, consumed by
each successive test) that has never been directly tested here.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION (Sec 16): MARKET STATE
= the prior RTH day's own high/low (reused verbatim from v21.3). EVENT
= an RTH bar's own high (low) comes within a causal, volatility-scaled
tolerance of the level without breaking it (a "test", identical
tolerance definition to v22.6/v22.7), debounced by a minimum 5-minute
gap since the level's own last qualifying test that day so consecutive
bars hovering near the level count as ONE test episode, not many.
MICROSTRUCTURE REACTION = the forward return in the fade direction
(away from the level), compared across the level's own 1st, 2nd, and
3rd-or-later test of the SAME day.

Mechanism, named loser (Part II Sec II.6): DIMINISHING-REACTION account
-- the level's own first test consumes fresh, genuinely resting
liquidity/orders, producing the strongest rejection; each successive
test finds progressively less resting liquidity to absorb the flow,
weakening the reaction and eventually favoring a break. A NO-DIFFERENCE
account (reaction strength is independent of test count) is tested with
equal seriousness -- both pre-registered before any result is seen.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 2/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import build_prior_day_levels, to_rth

TOLERANCE_FRACTION = 0.10
MIN_GAP_BARS = 5
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_all_tests(rth: pd.DataFrame) -> pd.DataFrame:
    """Marks EVERY qualifying test of the prior-day high/low (not just the first), with a
    per-day, per-side running touch_number (1, 2, 3, ...), debounced by MIN_GAP_BARS."""
    rth = rth.copy()
    prior_range = rth["prior_day_high"] - rth["prior_day_low"]
    tol = (prior_range * TOLERANCE_FRACTION).to_numpy()

    highs, lows = rth["high"].to_numpy(), rth["low"].to_numpy()
    phi, plo = rth["prior_day_high"].to_numpy(), rth["prior_day_low"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    touch_dir = np.zeros(len(rth), dtype=int)
    touch_num = np.zeros(len(rth), dtype=int)
    day_res_count: dict = {}
    day_sup_count: dict = {}
    last_res_bar: dict = {}
    last_sup_bar: dict = {}

    for i in range(len(rth)):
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

    rth["touch_dir"] = touch_dir
    rth["touch_num"] = touch_num
    return rth


def bucket(n: int) -> str:
    if n == 1:
        return "1st"
    if n == 2:
        return "2nd"
    return "3rd+"


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth[(rth.index >= pd.Timestamp(start, tz=rth.index.tz)) & (rth.index <= pd.Timestamp(end, tz=rth.index.tz))]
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
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_prior_day_levels(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests whether the FADE reaction at a prior-day high/low level weakens across successive")
    print("same-day tests (1st vs 2nd vs 3rd+) -- a genuinely novel construction for this program.")


if __name__ == "__main__":
    main()
