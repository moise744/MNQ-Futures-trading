"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.313+) --
Alternative-sampling directional discovery track for MNQ. Screen #7: a
"compression -> expansion" mechanism (per the owner's own explicitly
requested category), operationalized in a way that has no clean
fixed-time-bar analogue -- a regime TRANSITION in volume-bar FILL SPEED
(the same state variable introduced in v22.309) rather than in price
range. A run of consecutively SLOW-filling bars (calm, low-urgency
regime) immediately followed by a sudden FAST-filling bar (a burst of
concentrated pressure) is a genuine compression-to-expansion event in
activity-time, distinct from v22.309's own static FAST/SLOW decile split
(which conditioned on the CURRENT bar's own speed alone, without regard
to what regime immediately preceded it).

Named loser, market-behavior mechanism (Part I Sec 13): a sudden burst
breaking a preceding calm/compressed period could reflect (a)
CONTINUATION: genuine new information/impulse entering a market that had
been quiet, with real directional follow-through as participants react;
or (b) REVERSAL/EXHAUSTION: the burst is a stop-hunt or a false alarm
against a backdrop of thin resting liquidity that built up during the
quiet period specifically because it was quiet -- the very thinness that
allowed the burst to move price so fast is also why it over-extends and
reverts. Both tested with equal seriousness.

Construction: reuses engine.features.alt_bars.build_volume_bars and the
duration_z computation from v22.309's own build_signal (causal, already
boundary-case validated). SLOW-regime = the trailing 5 bars' own mean
duration_z in the top tercile (per-block); EVENT = the very next bar's
own duration_z in the bottom decile (FAST), following that SLOW regime.
Direction = sign(close-open) of the triggering FAST bar. Forward return
in volume-bar units (1/3/5 bars forward), signed onto that direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.alt_bars import build_volume_bars
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

TRAILING_SLOW_WINDOW = 5
DURATION_ZSCORE_WINDOW_BARS = 1100
FAST_DECILE = 0.10
FORWARD_HORIZONS_BARS = [1, 3, 5]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(bars: pd.DataFrame) -> pd.DataFrame:
    bars = bars.copy()
    bars["duration_s"] = (pd.to_datetime(bars["end"]) - pd.to_datetime(bars["start"])).dt.total_seconds()
    trailing_mean = bars["duration_s"].rolling(DURATION_ZSCORE_WINDOW_BARS, min_periods=390).mean().shift(1)
    trailing_std = bars["duration_s"].rolling(DURATION_ZSCORE_WINDOW_BARS, min_periods=390).std().shift(1)
    bars["duration_z"] = (bars["duration_s"] - trailing_mean) / trailing_std
    # trailing regime = mean duration_z of the PRECEDING TRAILING_SLOW_WINDOW bars
    # (strictly prior to the current bar -- shift(1) before the rolling mean)
    bars["preceding_regime_z"] = bars["duration_z"].shift(1).rolling(TRAILING_SLOW_WINDOW, min_periods=TRAILING_SLOW_WINDOW).mean()
    bars["direction"] = np.sign(bars["close"] - bars["open"])
    log_close = np.log(bars["close"])
    for h in FORWARD_HORIZONS_BARS:
        bars[f"fwd_ret_{h}b"] = log_close.shift(-h) - log_close
    return bars


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    valid = df.dropna(subset=["duration_z", "preceding_regime_z"])
    valid = valid[valid["direction"] != 0]

    slow_regime_thresh = valid["preceding_regime_z"].quantile(2 / 3)  # top tercile = SLOW regime
    fast_event_thresh = valid["duration_z"].quantile(FAST_DECILE)  # bottom decile = FAST burst

    events = valid[(valid["preceding_regime_z"] >= slow_regime_thresh) & (valid["duration_z"] <= fast_event_thresh)]
    print(f"  n compression->expansion events (SLOW regime -> sudden FAST bar): {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for h in FORWARD_HORIZONS_BARS:
        col = f"fwd_ret_{h}b"
        sub = events.dropna(subset=[col])
        signed = sub[col] * sub["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}b: n={len(sub):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print("Building causal volume bars (reusing v22.307's own construction, target 60 bars/day)...")
    vbars = build_volume_bars(rth, window_days=20, target_bars_per_day=60)
    print(f"Total volume bars: {len(vbars):,}")

    sig = build_signal(vbars)
    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests a compression->expansion transition in volume-bar FILL SPEED (not price range) --")
    print("a genuinely distinct mechanism from the static FAST/SLOW split already tested (v22.309).")


if __name__ == "__main__":
    main()
