"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.322+) --
Track B, standing autonomous mechanism hunting (OHLC+volume only, per
feedback_ohlc_only_not_macro_for_track_b). A genuinely fresh mechanism:
REPEATED BREAKOUT ATTEMPTS at the prior RTH day's own high/low --
distinct from every prior level-based screen in this program, all of
which measured either the FADE REACTION at a single first touch/sweep
(liquidity-sweep-failure-reclaim, v21.3, NULL; absorption near a level,
v22.6-11, MNQ_CAA1) or the magnitude of a fade reaction bucketed by
same-day touch NUMBER without reference to breakout success (level
fatigue, v22.109, NULL; repeated-level-tests-multi-representation,
v22.318, NULL). This screen instead asks a genuinely different question:
does the ATTEMPT NUMBER itself (1st vs. 2nd+ genuine breakout attempt at
the SAME level, same day, same direction) predict whether that specific
attempt SUCCEEDS (holds beyond the level) or FAILS (reclaimed within a
short window) -- a "level attrition" question, not a fade-magnitude
question.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: WEAKENING account -- a level that has already repelled one
attempt today reflects genuine, still-present resting liquidity/defense;
counter-trend fader from the first failed attempt remain in control, so
a SECOND attempt is MORE likely to fail again (and, if it also fails,
the eventual reclaim/fade move should be at least as strong). STRENGTHENING
account -- each attempt consumes some of the level's own defending
liquidity (limit orders get filled and are not replaced indefinitely);
a level tested twice in one day is measurably weaker, so the SECOND
attempt is MORE likely to succeed (a genuine breakout), with the
breakout-chasers from the FIRST failed attempt now the structurally
wrong-footed, forced-to-cover losing side.

Construction: reuses the prior-RTH-day high/low level and RTH-session
infrastructure verbatim from the liquidity-sweep-failure-reclaim screen
(v21.3). Unlike that screen (which only tracks the FIRST sweep per day
per direction), this construction tracks a full SEQUENCE of attempts:
an "attempt" begins the first time price closes beyond the level having
not been beyond it on the immediately preceding bar; an attempt SUCCEEDS
if price does not close back on the origin side of the level for at
least ATTEMPT_HOLD_MIN minutes (ending that direction's own attempt
sequence for the day -- a genuine breakout has occurred); an attempt
FAILS if price closes back on the origin side within that window,
re-arming the level for a possible further attempt later the same day.
Both the SUCCESS-RATE-BY-ATTEMPT-NUMBER question (a binary outcome) and
the forward-return-conditional-on-success question (signed onto the
breakout's own direction, a continuation bet) are reported.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. Data scope: pure OHLC, RTH session only (Part I
Sec 3). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels, to_rth,
)

ATTEMPT_HOLD_MIN = 15  # minutes an attempt must hold beyond the level to count as a genuine SUCCESS
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_attempt_sequence(rth: pd.DataFrame) -> pd.DataFrame:
    """For each direction (up/down) and each day, tracks a sequence of breakout ATTEMPTS at the
    prior-day level. Fires an event at the bar that STARTS a new attempt (the first bar closing
    beyond the level after having been on the origin side). Each event is tagged with its own
    attempt_num (1st, 2nd, 3rd+ that day/direction) and, once resolved (success or fail, known
    causally by ATTEMPT_HOLD_MIN bars later), with the attempt's own outcome."""
    dates = rth["trade_date"].to_numpy()
    closes = rth["close"].to_numpy()
    phi = rth["prior_day_high"].to_numpy()
    plo = rth["prior_day_low"].to_numpy()
    n = len(rth)

    attempt_dir = np.zeros(n, dtype=int)     # +1 = up-breakout attempt starts here, -1 = down
    attempt_num = np.zeros(n, dtype=int)     # 1st, 2nd, 3rd+ (capped display-wise, stored raw)
    outcome = np.zeros(n, dtype=int)         # 1 = SUCCESS (held), -1 = FAIL (reclaimed), 0 = unresolved/no event

    up_count, down_count = {}, {}
    beyond_up_prev, beyond_down_prev = False, False
    cur_day = None

    for i in range(n):
        if np.isnan(phi[i]):
            continue
        d = dates[i]
        if d != cur_day:
            cur_day = d
            up_count[d] = 0
            down_count[d] = 0
            beyond_up_prev, beyond_down_prev = False, False

        beyond_up_now = closes[i] > phi[i]
        beyond_down_now = closes[i] < plo[i]

        if beyond_up_now and not beyond_up_prev:
            up_count[d] += 1
            attempt_dir[i] = 1
            attempt_num[i] = up_count[d]
            end = min(i + ATTEMPT_HOLD_MIN, n - 1)
            held = True
            for j in range(i + 1, end + 1):
                if dates[j] != d:
                    break
                if closes[j] <= phi[i]:
                    held = False
                    break
            outcome[i] = 1 if held else -1

        if beyond_down_now and not beyond_down_prev:
            down_count[d] += 1
            attempt_dir[i] = -1
            attempt_num[i] = down_count[d]
            end = min(i + ATTEMPT_HOLD_MIN, n - 1)
            held = True
            for j in range(i + 1, end + 1):
                if dates[j] != d:
                    break
                if closes[j] >= plo[i]:
                    held = False
                    break
            outcome[i] = 1 if held else -1

        beyond_up_prev, beyond_down_prev = beyond_up_now, beyond_down_now

    rth = rth.copy()
    rth["attempt_dir"] = attempt_dir
    rth["attempt_num"] = attempt_num
    rth["outcome"] = outcome
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["attempt_dir"] != 0].copy()
    bucket1 = events[events["attempt_num"] == 1]
    bucket2p = events[events["attempt_num"] >= 2]
    print(f"  n breakout attempts: {len(events):,} (1st={len(bucket1):,}, 2nd+={len(bucket2p):,})")

    for name, sub in [("1st attempt", bucket1), ("2nd+ attempt", bucket2p)]:
        n_success = int((sub["outcome"] == 1).sum())
        n_fail = int((sub["outcome"] == -1).sum())
        total = n_success + n_fail
        rate = n_success / total if total > 0 else float("nan")
        print(f"  -- {name}: n={total:,}, success_rate={rate:.1%} ({n_success} success / {n_fail} fail)")

    # Success-rate discrimination test: block-bootstrap on the binary success indicator, by attempt bucket
    for name, sub in [("1st attempt", bucket1), ("2nd+ attempt", bucket2p)]:
        resolved = sub[sub["outcome"] != 0]
        if len(resolved) < 30:
            continue
        success_ind = (resolved["outcome"] == 1).astype(float)
        res = block_bootstrap_mean(success_ind.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        print(f"    {name} success-rate vs 50%: mean={res.point_estimate:.3f}, p(vs 0.5 via CI)="
              f"{'excludes 0.5' if not (res.ci_low <= 0.5 <= res.ci_high) else 'includes 0.5'} "
              f"[95% CI {res.ci_low:.3f}, {res.ci_high:.3f}]")

    # Forward-return-conditional-on-success (continuation bet), by attempt bucket
    for name, sub in [("1st attempt", bucket1), ("2nd+ attempt", bucket2p)]:
        successful = sub[sub["outcome"] == 1]
        print(f"  -- {name}, forward return | SUCCESS (continuation bet, signed onto breakout direction) --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            s = successful.dropna(subset=[col])
            if len(s) < 30:
                print(f"    horizon={h}m: too few obs (n={len(s)}), skipping")
                continue
            signed = s[col] * s["attempt_dir"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = build_attempt_sequence(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests whether repeated same-day breakout ATTEMPTS at the prior-day level succeed more or")
    print("less often than a first attempt -- a level-attrition question, distinct from every prior")
    print("fade-reaction-magnitude screen already tested (level fatigue, repeated-level-tests).")


if __name__ == "__main__":
    main()
