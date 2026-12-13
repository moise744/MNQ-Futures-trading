"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.303+) --
Track B, OHLC-native microstructure search, closing out the OHLC-only
spread-estimator family symmetrically.

The Corwin-Schultz (2012) high-low spread estimator (already validated
as a magnitude classifier, v22.294-295, and tested once as a LEVEL
-regime direction predictor, v22.297, NULL with a mild non-significant
sign-consistency texture) retested here as a SPIKE/change-point event --
the same treatment already applied to Roll's own estimator (v22.302,
MARGINAL spike / v22.303, NULL compression). Genuinely distinct from
v22.297: a SPIKE is a sudden jump relative to the estimator's own recent
trailing behavior (a change-point), not a static top-decile level regime.

Mechanism, named loser (Part II Sec II.6), both tested equally:
CONTINUATION (the spike bar's own price action reflects a genuine,
still-unfolding directional shock) vs. REVERSION (the spike is
transient range-based noise, correcting once normal conditions return)
-- identical two-sided account already used for the Roll-spread and
XAU/USD real-spread spike screens.

Construction: RTH-only, pure OHLC. Corwin-Schultz spread reused verbatim
from v22.294 (compute_cs_spread, causal, shifted 2 bars, per-day). Causal
z-score against a trailing 500-bar distribution computed on the compact
non-NaN cs_spread series (the same bug-fixed convention as v22.302's own
Roll-spread spike screen, since cs_spread has an even larger per-day NaN
gap -- shift(2) plus the trailing-bar shift(-1) inside compute_cs_spread
-- than Roll's own single-bar-shifted series). Top-decile z-score = spike
event; direction = sign(close - open); forward 5/10/15-minute return
signed onto that direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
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
from mnq_corwin_schultz_spread_volatility_evidence_gathering import compute_cs_spread

ZSCORE_WINDOW = 500
EXTREME_DECILE = 0.90
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    cs_spread = compute_cs_spread(rth)

    # causal z-score computed on the compact non-NaN series before
    # reindexing back -- avoids the same min_periods/NaN-gap trap already
    # caught and fixed for Roll's own spread (v22.302)
    valid_spread = cs_spread.dropna()
    trailing_mean = valid_spread.rolling(ZSCORE_WINDOW, min_periods=ZSCORE_WINDOW).mean().shift(1)
    trailing_std = valid_spread.rolling(ZSCORE_WINDOW, min_periods=ZSCORE_WINDOW).std().shift(1)
    spike_z_valid = (valid_spread - trailing_mean) / trailing_std
    rth["spread_spike_z"] = spike_z_valid.reindex(rth.index)
    rth["bar_dir"] = np.sign(rth["close"] - rth["open"])
    return rth


def run_block(rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
    valid = block.dropna(subset=["spread_spike_z"])
    threshold = valid["spread_spike_z"].quantile(EXTREME_DECILE)
    events = valid[(valid["spread_spike_z"] >= threshold) & (valid["bar_dir"] != 0)]
    print(f"  n cs-spread-spike events: {len(events):,}")

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["bar_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSION"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_signal(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests a SPIKE in Corwin-Schultz's OHLC-only implied spread estimator as a directional")
    print("predictor -- closes out the symmetric spike/compression treatment for both OHLC-only estimators.")


if __name__ == "__main__":
    main()
