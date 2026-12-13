"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.71+) --
a genuinely fresh, classical technical-analysis construction never
tested in this program: reaction at the 61.8% Fibonacci retracement
level of the most recent confirmed swing leg -- one of the most widely
used discretionary tools in retail technical analysis, and per the
staleness gate (Part II Sec II.7), a strong prior expectation of a null
result applies, disclosed here before any result is seen.

Reuses the already-built, already-tested K=3 fractal swing-point
detector verbatim (Phase B screen 1, v19.6/v19.7/v19.8 -- MARGINAL after
its own year-by-year downgrade) as the source of confirmed swing highs
and lows; builds the Fibonacci-leg/retracement-reaction logic fresh on
top of it, per Part II Sec II.8's own reuse discipline.

Mechanism, named loser (Part II Sec II.6): a BOUNCE account -- enough
discretionary traders watch the 61.8% ("golden ratio") retracement level
that it becomes a genuine, self-fulfilling area of renewed buying/
selling interest, resuming the ORIGINAL swing leg's own direction, with
traders who chase the retracement itself (extrapolating it further) the
losing side. A BREAK-THROUGH account -- the level carries no genuine
informational content, and a retracement reaching it is just as likely
to continue past it (invalidating the original leg), wrong-footing
traders who blindly buy/sell the Fib level itself. Both tested with
equal seriousness.

Construction: RTH-only, pure OHLC. The K=3 fractal swing detector's own
`last_swing_high`/`last_swing_low` tracked levels define the current
"leg" -- whichever of the two was CONFIRMED MORE RECENTLY sets the leg's
own direction (an up-leg runs from the older low to the newer high, and
is now retracing down; a down-leg runs from the older high to the newer
low, and is now retracing up). The 61.8% retracement level of that leg
is computed from the leg's own high/low. An event fires the first time
price (intrabar high/low) reaches that level while the leg remains
current (re-arms whenever the tracked swing levels themselves update).
Forward return signed onto the ORIGINAL leg's own direction (the
direction a "bounce" would resume) -- positive = bounce-consistent,
negative = break-through/continuation of the retracement.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

SWING_K = 3
FIB_RATIO = 0.618
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_swing_levels(df: pd.DataFrame, swing_k: int = SWING_K) -> pd.DataFrame:
    df = df.copy()
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    n = len(df)

    is_swing_high = np.zeros(n, dtype=bool)
    is_swing_low = np.zeros(n, dtype=bool)
    for i in range(swing_k, n - swing_k):
        wh = highs[i - swing_k:i + swing_k + 1]
        if highs[i] == wh.max() and (highs[i] > highs[i - swing_k:i]).all() and (highs[i] > highs[i + 1:i + swing_k + 1]).all():
            is_swing_high[i] = True
        wl = lows[i - swing_k:i + swing_k + 1]
        if lows[i] == wl.min() and (lows[i] < lows[i - swing_k:i]).all() and (lows[i] < lows[i + 1:i + swing_k + 1]).all():
            is_swing_low[i] = True

    last_high = np.full(n, np.nan)
    last_low = np.full(n, np.nan)
    high_age = np.zeros(n, dtype=np.int64)   # bar index of the confirmation event that set this level
    low_age = np.zeros(n, dtype=np.int64)
    cur_high, cur_low = np.nan, np.nan
    cur_high_age, cur_low_age = -1, -1
    for i in range(n):
        confirm_idx = i - swing_k
        if confirm_idx >= 0:
            if is_swing_high[confirm_idx]:
                cur_high = highs[confirm_idx]
                cur_high_age = confirm_idx
            if is_swing_low[confirm_idx]:
                cur_low = lows[confirm_idx]
                cur_low_age = confirm_idx
        last_high[i] = cur_high
        last_low[i] = cur_low
        high_age[i] = cur_high_age
        low_age[i] = cur_low_age

    df["last_swing_high"] = last_high
    df["last_swing_low"] = last_low
    df["high_age"] = high_age
    df["low_age"] = low_age
    return df


def build_fib_events(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    valid = df["last_swing_high"].notna() & df["last_swing_low"].notna()
    # leg direction: +1 = up-leg (low is older, high is more recent -> now retracing DOWN toward fib)
    #               -1 = down-leg (high is older, low is more recent -> now retracing UP toward fib)
    leg_dir = np.where(df["high_age"] > df["low_age"], 1, -1)
    df["leg_dir"] = np.where(valid, leg_dir, 0)

    rng = df["last_swing_high"] - df["last_swing_low"]
    # fib level: for an up-leg (retracing down from the high), measured down from the high;
    # for a down-leg (retracing up from the low), measured up from the low.
    fib_level = np.where(
        df["leg_dir"] == 1,
        df["last_swing_high"] - FIB_RATIO * rng,
        df["last_swing_low"] + FIB_RATIO * rng,
    )
    df["fib_level"] = np.where(valid, fib_level, np.nan)

    # event: intrabar reach of the fib level while retracing (up-leg -> low <= fib; down-leg -> high >= fib)
    reached = np.where(
        df["leg_dir"] == 1,
        df["low"] <= df["fib_level"],
        df["high"] >= df["fib_level"],
    )
    reached = reached & valid

    # first reach only, re-arming whenever the underlying leg (age pair) itself changes
    leg_id = (df["high_age"].astype(str) + "_" + df["low_age"].astype(str))
    group = (leg_id != leg_id.shift(1)).cumsum()
    reached_series = pd.Series(reached, index=df.index)
    first_reach = reached_series & (reached_series.astype(int).groupby(group).cumsum() == 1)

    df["fib_event"] = 0
    df.loc[first_reach, "fib_event"] = df.loc[first_reach, "leg_dir"]
    return df


def run_block(full_rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = full_rth[(full_rth.index >= pd.Timestamp(start, tz=full_rth.index.tz)) &
                      (full_rth.index <= pd.Timestamp(end, tz=full_rth.index.tz))].copy()
    marked = build_swing_levels(block)
    marked = build_fib_events(marked)
    events = marked[marked["fib_event"] != 0].copy()
    print(f"  n Fibonacci-61.8%-retracement events: {len(events):,}")

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        # bounce-consistent = resumes original leg direction: up-leg (leg_dir=1) implies a bounce
        # continues DOWN (the retracement's original leg was UP, price is retracing down toward the
        # fib level; "bounce" means it turns back UP, i.e. matches leg_dir sign) -- signed directly
        # onto leg_dir, positive = bounce-consistent (resumes the original leg's own direction).
        signed = sub_fwd * e["fib_event"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "BOUNCE (resumes original leg)" if res.point_estimate > 0 else "BREAK-THROUGH (retracement continues)"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests reaction at the 61.8% Fibonacci retracement of the most recent confirmed swing leg (K=3")
    print("fractal detector, reused verbatim) -- a classical, widely-known TA tool never tested before.")


if __name__ == "__main__":
    main()
