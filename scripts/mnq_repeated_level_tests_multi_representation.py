"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.316+) --
Alternative-sampling directional discovery track for MNQ. Mechanism
family #2: REPEATED TESTS of a price/level -> subsequent directional
response, tested identically across all four representations (1-minute
time bars, causal volume bars, causal dollar bars, causal BVC-imbalance
bars) in a single run, per the owner's own explicit instruction:
representation is part of the registered hypothesis, not chosen after
seeing results, and all results are reported together.

Genuinely distinct from the already-tested MNQ_LEVEL_FATIGUE construction
(v22.109/110, NULL, fixed prior-day-level, fixed 1-minute-bar granularity,
bucketed by SAME-DAY touch number) -- this uses a rolling, locally
-adaptive N-bar channel (the same reference already used for the failed
-breakout/acceptance-rejection screens, v22.310/315) instead of a static
daily level, and is tested across all four sampling representations, not
just 1-minute bars.

Named loser, market-behavior mechanism (Part I Sec 13): a "touch" = a
bar's own high/low comes within a small tolerance of the rolling channel
boundary WITHOUT the bar's own close breaking it (a near-test, softer
than an outright break). Touches are counted since the channel last
UPDATED (a genuine held break resets the counter -- the level itself
has moved). DIMINISHING-REACTION account: resting liquidity defending
the level is finite and is progressively consumed by each successive
test, so the fade reaction should WEAKEN with touch number (and
eventually the level should break). STRENGTHENING account: each
successfully-defended test builds more conviction/more stop-orders
cluster at the level, so the fade reaction should STRENGTHEN with touch
number. Both tested with equal seriousness across touch buckets 1st/
2nd/3rd+.

Construction: rolling 20-bar high/low channel (reused verbatim from
v22.310), shifted 1 bar. Day-boundary-aware touch-counter reset (touches
do not accumulate across an RTH day boundary). Forward return measured
in the SAME bar-type's own units (1/3/5 bars forward), signed onto the
fade direction (opposite the touched side).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered FORMAL hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 3/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely
untouched throughout.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.alt_bars import build_volume_bars, build_dollar_bars, build_bvc_imbalance_bars
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

CHANNEL_WINDOW_BARS = 20
NEAR_PCT = 0.001  # within 0.1% of the channel boundary counts as a "touch"
FORWARD_HORIZONS_BARS = [1, 3, 5]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_touch_signal(bars: pd.DataFrame) -> pd.DataFrame:
    bars = bars.copy()
    channel_high = bars["high"].rolling(CHANNEL_WINDOW_BARS, min_periods=CHANNEL_WINDOW_BARS).max().shift(1).to_numpy()
    channel_low = bars["low"].rolling(CHANNEL_WINDOW_BARS, min_periods=CHANNEL_WINDOW_BARS).min().shift(1).to_numpy()
    high = bars["high"].to_numpy()
    low = bars["low"].to_numpy()
    close = bars["close"].to_numpy()
    dates = bars.index.date
    n = len(bars)

    touch_num = np.zeros(n, dtype=int)
    fade_dir = np.zeros(n, dtype=int)
    up_count = 0
    down_count = 0
    for i in range(n):
        ch_hi = channel_high[i]
        ch_lo = channel_low[i]
        if np.isnan(ch_hi) or np.isnan(ch_lo):
            continue
        if i > 0 and dates[i] != dates[i - 1]:
            up_count = 0
            down_count = 0
        broke_up = close[i] > ch_hi
        broke_down = close[i] < ch_lo
        if broke_up:
            up_count = 0
        if broke_down:
            down_count = 0
        near_up = (not broke_up) and (high[i] >= ch_hi * (1 - NEAR_PCT))
        near_down = (not broke_down) and (low[i] <= ch_lo * (1 + NEAR_PCT))
        if near_up and not near_down:
            up_count += 1
            touch_num[i] = up_count
            fade_dir[i] = -1
        elif near_down and not near_up:
            down_count += 1
            touch_num[i] = down_count
            fade_dir[i] = 1
        # simultaneous near_up and near_down (rare, wide bar spanning both channel
        # edges) is skipped as ambiguous -- neither counter increments, no event

    bars["touch_num"] = touch_num
    bars["fade_dir"] = fade_dir
    log_close = np.log(bars["close"])
    for h in FORWARD_HORIZONS_BARS:
        bars[f"fwd_ret_{h}b"] = log_close.shift(-h) - log_close
    return bars


def run_block(df: pd.DataFrame, label: str, unit: str):
    print(f"\n{'-' * 90}\n{label}\n{'-' * 90}")
    events = df[df["fade_dir"] != 0].copy()
    bucket1 = events[events["touch_num"] == 1]
    bucket2 = events[events["touch_num"] == 2]
    bucket3p = events[events["touch_num"] >= 3]
    print(f"  n touch events: {len(events):,} (1st={len(bucket1):,}, 2nd={len(bucket2):,}, 3rd+={len(bucket3p):,})")

    for name, sub_g in [("1st touch", bucket1), ("2nd touch", bucket2), ("3rd+ touch", bucket3p)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_BARS:
            col = f"fwd_ret_{h}b"
            sub = sub_g.dropna(subset=[col])
            if len(sub) < 30:
                print(f"    horizon={h}{unit}: too few obs (n={len(sub)}), skipping")
                continue
            signed = sub[col] * sub["fade_dir"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "FADE (level holds)" if res.point_estimate > 0 else "BREAK (level fails)"
            print(f"    horizon={h}{unit}: n={len(sub):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def run_representation(rep_name: str, bars: pd.DataFrame, unit: str):
    print(f"\n{'=' * 90}\nREPRESENTATION: {rep_name} (n bars = {len(bars):,})\n{'=' * 90}")
    sig = build_touch_signal(bars)
    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]
    run_block(dev, f"{rep_name} -- DEVELOPMENT ({DEV_START}..{DEV_END})", unit)
    run_block(val, f"{rep_name} -- VALIDATION ({VAL_START}..{VAL_END})", unit)


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building all four representations (this run tests the IDENTICAL repeated-touch construction on each)...")
    run_representation("1-MINUTE TIME BARS", rth, "m")

    vbars = build_volume_bars(rth, window_days=20, target_bars_per_day=60)
    run_representation("VOLUME BARS", vbars, "b")

    dbars = build_dollar_bars(rth, window_days=20, target_bars_per_day=60)
    run_representation("DOLLAR BARS", dbars, "b")

    ibars = build_bvc_imbalance_bars(rth, window_days=20, target_bars_per_day=60)
    run_representation("BVC-IMBALANCE BARS", ibars, "b")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests REPEATED TESTS of a rolling channel level (touch-number buckets 1st/2nd/3rd+),")
    print("identically across all 4 representations -- registered together, no cherry-picking.")


if __name__ == "__main__":
    main()
