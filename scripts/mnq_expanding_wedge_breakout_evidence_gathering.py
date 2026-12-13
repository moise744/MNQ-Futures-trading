"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.178+)
-- the natural complementary test to the just-closed converging-triangle
screen (v22.178, NULL): the EXPANDING WEDGE / "MEGAPHONE" pattern --
successive swing highs INCREASING while successive swing lows DECREASE
simultaneously (a broadening range, the mirror-opposite geometric
configuration). Classical technical analysis treats this as an unstable,
exhaustion-prone pattern (increasingly erratic, emotionally-driven
trading), often cited as preceding a reversal rather than a
continuation-favoring compression release.

This is NOT a rescue of the converging-triangle null (Part I Sec 12) --
it is a distinct, independently-motivated geometric configuration
(expansion, not compression) that was always a natural complementary
question the moment the triangle infrastructure was built, mirroring
this program's own established practice of testing genuinely
complementary constructions back to back (e.g. absorption-fade v22.6 /
continuation-after-absorption v22.7).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: EXHAUSTION/REVERSAL account -- an expanding range reflects
increasingly erratic, high-emotion two-sided participation with no
genuine consensus forming, a classic precursor to capitulation and
reversal once the last, most extreme move exhausts the remaining
participants on that side. ACCELERATION/CONTINUATION account (equally
plausible) -- a genuinely expanding range could instead reflect a real,
strengthening trend where each new swing extreme reflects legitimately
growing conviction, favoring continuation once either boundary is
decisively broken.

Construction: reuses the identical fractal-confirmed K=3 swing-point
detection and event/breakout machinery from v22.178 verbatim -- only the
compression condition is inverted to an expansion condition (last two
confirmed swing highs strictly INCREASING AND last two confirmed swing
lows strictly DECREASING, simultaneously). Forward 5/10/15-minute return
signed onto the breakout's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025. Data scope: pure OHLC
only, RTH session only (Part I Sec 3).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_converging_triangle_breakout_evidence_gathering import SWING_K, detect_swings
from mnq_phaseB_swing_structure_break_evidence_gathering import to_rth

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    closes = df["close"].to_numpy()
    n = len(df)
    is_swing_high, is_swing_low = detect_swings(df)

    last2_high = [np.nan, np.nan]
    last2_low = [np.nan, np.nan]
    breakout_dir = np.zeros(n, dtype=int)
    wedge_active = False
    active_hi, active_lo = np.nan, np.nan

    for i in range(n):
        confirm_idx = i - SWING_K
        if confirm_idx >= 0:
            if is_swing_high[confirm_idx]:
                last2_high = [last2_high[1], highs[confirm_idx]]
            if is_swing_low[confirm_idx]:
                last2_low = [last2_low[1], lows[confirm_idx]]

        h0, h1 = last2_high
        l0, l1 = last2_low
        expanding = (not np.isnan(h0) and not np.isnan(h1) and h1 > h0) and \
                    (not np.isnan(l0) and not np.isnan(l1) and l1 < l0)

        if expanding and not wedge_active:
            wedge_active = True
            active_hi, active_lo = h1, l1

        if wedge_active:
            if closes[i] > active_hi:
                breakout_dir[i] = 1
                wedge_active = False
            elif closes[i] < active_lo:
                breakout_dir[i] = -1
                wedge_active = False
            elif not expanding:
                wedge_active = False

    df["breakout_dir"] = breakout_dir
    for h in FORWARD_HORIZONS_MIN:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["breakout_dir"]
    return df


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["breakout_dir"] != 0]
    print(f"  n expanding-wedge breakout events: {len(events):,} "
          f"({(events['breakout_dir'] == 1).sum():,} upward, {(events['breakout_dir'] == -1).sum():,} downward)")
    if len(events) < 30:
        print("  too few events, skipping")
        return
    for h in FORWARD_HORIZONS_MIN:
        col = f"fwd_ret_signed_{h}m"
        signed = events[col].dropna().tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "ACCELERATION/CONTINUATION" if res.point_estimate > 0 else "EXHAUSTION/REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Detecting expanding-wedge (broadening swing-high/swing-low) breakout events...")
    signal = build_signal(rth)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Classical expanding-wedge/megaphone pattern -- the mirror-opposite geometric configuration")
    print("from the just-closed converging-triangle screen. Exhaustion/reversal and acceleration/")
    print("continuation pre-registered as equally plausible outcomes.")


if __name__ == "__main__":
    main()
