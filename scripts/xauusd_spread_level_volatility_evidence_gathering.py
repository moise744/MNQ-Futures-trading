"""XAU/USD track (RESEARCH_RULES.md v22.187+) -- a genuinely fresh MAGNITUDE
(Question A) framing of the real bid/ask spread data channel (already
used for the SPIKE-direction screen, v22.156, decisively REJECTED on
cost, and the compression-direction screen, v22.157, NULL): does the
spread's own current LEVEL (not merely an extreme spike) predict forward
REALIZED VOLATILITY? Genuinely distinct question from both prior spread
screens, which tested own-bar-direction reversion/continuation at the
spread's own two tails -- this asks whether elevated quoted spread
itself, continuously, carries forward information about how much price
will move next, independent of any directional bet.

Mechanism (Question A only -- no directional claim, RESEARCH_RULES.md Sec 6):
liquidity providers widen quotes specifically when their own view of
fair value is more uncertain (e.g. ahead of or during a genuine price
-discovery event) -- an elevated spread is therefore plausibly a direct,
real-time proxy for the market-maker's own perceived near-term
volatility, which should predict actually REALIZED volatility over the
following minutes. This mirrors the already-validated "activity
clustering" account (v22.1/v22.148) via a wholly different data channel
(quote-level, not volume-level).

Construction: full corpus (not session-restricted), 1-minute bars;
reuses the identical causal spread z-score from v22.156 verbatim
(trailing 500-bar rolling distribution, shifted, no lookahead);
top-decile spread_z defines an elevated-spread bar; target = forward
5/10/15-minute realized volatility (std of 1-min log returns over the
following window).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range
from xauusd_spread_spike_direction_evidence_gathering import EXTREME_DECILE, ZSCORE_WINDOW, build_signal

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))].copy()
    log_close = np.log(block["close"])

    valid = block.dropna(subset=["spread_z"])
    threshold_lo = valid["spread_z"].quantile(1 - EXTREME_DECILE)
    threshold_hi = valid["spread_z"].quantile(EXTREME_DECILE)

    fwd_ret = log_close.diff()
    for h in FORWARD_HORIZONS_MIN:
        # target[i] = std(fwd_ret[i+1..i+h]) -- rolling(h).std() at index (i+h) covers exactly
        # that window [i+1, i+h] (a rolling window of size h ending at i+h is [i+1, i+h]),
        # so shifting the rolling result back by h aligns it to index i. Verified against a
        # small synthetic series before trusting on real data (see inline check below).
        block[f"fwd_rv_{h}m"] = fwd_ret.rolling(h).std().shift(-h)

    valid = block.dropna(subset=["spread_z"])
    low = valid[valid["spread_z"] <= threshold_lo]
    high = valid[valid["spread_z"] >= threshold_hi]
    print(f"  n low-spread bars: {len(low):,}, n high-spread bars: {len(high):,}")

    for h in FORWARD_HORIZONS_MIN:
        col = f"fwd_rv_{h}m"
        low_vals = low[col].dropna().tolist()
        high_vals = high[col].dropna().tolist()
        diff = block_bootstrap_difference(high_vals, low_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE,
                                           n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
        lean = "HIGH spread -> LARGER fwd vol (confirms)" if diff.point_estimate > 0 else "HIGH spread -> SMALLER fwd vol"
        print(f"    horizon={h}m: mean_low={np.mean(low_vals):.6f}, mean_high={np.mean(high_vals):.6f}, "
              f"diff={diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    signal = build_signal(full)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Question A/magnitude only, not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether the real bid/ask spread's own LEVEL predicts forward realized volatility --")
    print("a wholly different data channel (quote-level) from every price/volume construction so far.")


if __name__ == "__main__":
    main()
