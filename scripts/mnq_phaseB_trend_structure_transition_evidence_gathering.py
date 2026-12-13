"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase B, second
screen: trend-structure transition (higher-high/higher-low vs.
lower-high/lower-low sequences). Genuinely distinct from the first Phase
B screen (a single break of one confirmed swing level) -- this one
conditions on the STATE of the local trend structure itself (whether the
last two confirmed swing highs and lows form an uptrend, downtrend, or
neither), and specifically on the TRANSITION out of that state, which is
a different market-structure concept than a level break.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start, AND, per the lesson
just relearned on the swing-structure-break candidate this same session,
any promising pooled/split-passing result here will also be checked
year-by-year before being treated as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: reusing the same fractal-confirmed swing-point detection
(K=3, no-lookahead confirmation lag) as the first Phase B screen. At each
bar, classify the local trend structure using the two most recently
confirmed swing highs and the two most recently confirmed swing lows:
UPTREND if the latest confirmed swing high > the previous confirmed swing
high AND the latest confirmed swing low > the previous confirmed swing
low (a genuine higher-high/higher-low sequence); DOWNTREND is the mirror
image (lower-high/lower-low); anything else (mixed) is NEITHER. A
TRANSITION bar is the first bar where the classification changes from
UPTREND to NEITHER-or-DOWNTREND (a "structure break" out of an uptrend)
or from DOWNTREND to NEITHER-or-UPTREND. Forward 5/10/15-minute return
signed onto the transition's own implied direction (a break out of an
uptrend implies further downside; a break out of a downtrend implies
further upside).

Mechanism, named loser (Part II Sec II.6): a genuine HH/HL or LH/LL
sequence is itself a signal many trend-following and momentum
participants condition on. TRANSITION-CONTINUATION (a break of trend
structure genuinely signals exhaustion, with trend-following participants
still positioned for the old trend the losing counterparty as it
unwinds) vs. TRANSITION-FAILURE/RECLAIM (structure transitions are noisy
and often revert back into the prior trend, with early countertrend
entrants the losing counterparty). Both tested, neither assumed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.mnq_phaseB_swing_structure_break_evidence_gathering import SWING_K, to_rth

FORWARD_HORIZONS = [5, 10, 15]
BLOCK_SIZE = 30

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(df: pd.DataFrame, swing_k: int = SWING_K) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    n = len(df)

    is_swing_high = np.zeros(n, dtype=bool)
    is_swing_low = np.zeros(n, dtype=bool)
    for i in range(swing_k, n - swing_k):
        if highs[i] > highs[i - swing_k:i].max(initial=-np.inf) and highs[i] > highs[i + 1:i + swing_k + 1].max(initial=-np.inf):
            is_swing_high[i] = True
        if lows[i] < lows[i - swing_k:i].min(initial=np.inf) and lows[i] < lows[i + 1:i + swing_k + 1].min(initial=np.inf):
            is_swing_low[i] = True

    # Track the two most recently CONFIRMED swing highs/lows (confirmation lag: usable only from
    # swing_k bars after the swing bar itself -- no lookahead).
    swing_high_hist = []  # (confirm_idx, value) pairs, most recent last
    swing_low_hist = []
    state = np.zeros(n, dtype=int)  # 1=uptrend, -1=downtrend, 0=neither/undetermined
    latest_high_1 = latest_high_2 = np.nan
    latest_low_1 = latest_low_2 = np.nan

    for i in range(n):
        confirm_idx = i - swing_k
        if confirm_idx >= 0:
            if is_swing_high[confirm_idx]:
                latest_high_2 = latest_high_1
                latest_high_1 = highs[confirm_idx]
            if is_swing_low[confirm_idx]:
                latest_low_2 = latest_low_1
                latest_low_1 = lows[confirm_idx]

        if not (np.isnan(latest_high_1) or np.isnan(latest_high_2) or np.isnan(latest_low_1) or np.isnan(latest_low_2)):
            higher_high = latest_high_1 > latest_high_2
            higher_low = latest_low_1 > latest_low_2
            lower_high = latest_high_1 < latest_high_2
            lower_low = latest_low_1 < latest_low_2
            if higher_high and higher_low:
                state[i] = 1
            elif lower_high and lower_low:
                state[i] = -1
            else:
                state[i] = 0
        else:
            state[i] = 0

    df["trend_state"] = state

    prev_state = pd.Series(state, index=df.index).shift(1).fillna(0).astype(int)
    cur_state = pd.Series(state, index=df.index)

    # Transition OUT of uptrend (was 1, now not 1) implies further downside; out of downtrend
    # implies further upside.
    transition_dir = pd.Series(0, index=df.index)
    transition_dir[(prev_state == 1) & (cur_state != 1)] = -1
    transition_dir[(prev_state == -1) & (cur_state != -1)] = 1
    df["transition_dir"] = transition_dir

    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["transition_dir"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    trans_bars = df[df["transition_dir"] != 0]
    print(f"\n  --- trend-structure transitions (up+down pooled, n={len(trans_bars):,}) ---")
    for h in FORWARD_HORIZONS:
        sub = trans_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS transition (continuation)" if res.point_estimate > 0 else "CONTRADICTS transition (reclaim of old trend)"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)
    n_up = (sig["transition_dir"] == 1).sum()
    n_down = (sig["transition_dir"] == -1).sum()
    print(f"Uptrend-exit transitions (implies down): {n_down:,}  Downtrend-exit transitions (implies up): {n_up:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Split-sample discipline (Part I Sec 10): a result is only described as encouraging if BOTH")
    print("development and validation show the same sign and clear significance at the same horizon --")
    print("and, per this session's own relearned lesson, checked year-by-year before being trusted.")


if __name__ == "__main__":
    main()
