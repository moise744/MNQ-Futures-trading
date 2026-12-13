"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.314+) --
Alternative-sampling directional discovery track for MNQ. Screen #8: an
"acceptance vs. rejection" mechanism (per the owner's own explicitly
requested category) -- a bar that sets a fresh N-volume-bar extreme,
classified by where its OWN close lands within its own range. A strong,
directional close near the new extreme ("acceptance" -- the market holds
and confirms the new price) is distinguished from a weak close back
toward the middle/opposite side of the bar's own range ("rejection" --
the extreme was touched but not held, a softer signal than the already
-tested outright failed-breakout, v22.310, where the CLOSE itself falls
back inside the prior channel).

Named loser, market-behavior mechanism (Part I Sec 13): ACCEPTANCE
(strong close at a fresh extreme) reflects genuine, still-unfolding
directional conviction -- CONTINUATION account. REJECTION (weak close at
a fresh extreme) reflects an extreme reached on momentum/liquidity
alone, without genuine conviction to hold it -- REVERSAL account. Both
tested with equal seriousness for BOTH close-quality regimes (strong-
close and weak-close subsets each get both a continuation and reversal
account stated, per this program's own standing discipline).

Construction: reuses engine.features.alt_bars.build_volume_bars
(causal, already boundary-case validated). Rolling 20-volume-bar
high/low channel, shifted 1 bar. A fresh-extreme bar = closes beyond the
channel (a genuine, held break, distinct from v22.310's own FAILED-
breakout construction). Close-location-value CLV = (close-low)/(high-
low) for an up-break, or (high-close)/(high-low) for a down-break (i.e.
how close the bar's own close sits to the NEW extreme it just set).
STRONG-close (top tercile of CLV, per-block) = acceptance; WEAK-close
(bottom tercile) = rejection. Forward return in volume-bar units
(1/3/5 bars forward), signed onto the break's own direction.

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

CHANNEL_WINDOW_BARS = 20
FORWARD_HORIZONS_BARS = [1, 3, 5]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(bars: pd.DataFrame) -> pd.DataFrame:
    bars = bars.copy()
    channel_high = bars["high"].rolling(CHANNEL_WINDOW_BARS, min_periods=CHANNEL_WINDOW_BARS).max().shift(1)
    channel_low = bars["low"].rolling(CHANNEL_WINDOW_BARS, min_periods=CHANNEL_WINDOW_BARS).min().shift(1)

    broke_up = bars["close"] > channel_high
    broke_down = bars["close"] < channel_low

    rng = (bars["high"] - bars["low"]).replace(0, np.nan)
    clv_up = (bars["close"] - bars["low"]) / rng           # how close to the top (the fresh high it just set)
    clv_down = (bars["high"] - bars["close"]) / rng        # how close to the bottom (the fresh low it just set)

    direction = np.zeros(len(bars), dtype=int)
    direction[broke_up.to_numpy(dtype=bool) & ~broke_down.to_numpy(dtype=bool)] = 1
    direction[broke_down.to_numpy(dtype=bool) & ~broke_up.to_numpy(dtype=bool)] = -1
    bars["break_dir"] = direction

    clv = pd.Series(np.nan, index=bars.index)
    clv[broke_up] = clv_up[broke_up]
    clv[broke_down] = clv_down[broke_down]
    bars["clv"] = clv

    log_close = np.log(bars["close"])
    for h in FORWARD_HORIZONS_BARS:
        bars[f"fwd_ret_{h}b"] = log_close.shift(-h) - log_close
    return bars


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["break_dir"] != 0].dropna(subset=["clv"]).copy()
    strong_thresh = events["clv"].quantile(2 / 3)
    weak_thresh = events["clv"].quantile(1 / 3)
    strong_g = events[events["clv"] >= strong_thresh]
    weak_g = events[events["clv"] <= weak_thresh]
    print(f"  n fresh-extreme (held-break) events: {len(events):,} (STRONG close n={len(strong_g):,}, WEAK close n={len(weak_g):,})")

    for name, sub_g in [("STRONG-close (acceptance)", strong_g), ("WEAK-close (rejection)", weak_g)]:
        print(f"  -- {name} subset --")
        for h in FORWARD_HORIZONS_BARS:
            col = f"fwd_ret_{h}b"
            sub = sub_g.dropna(subset=[col])
            if len(sub) < 30:
                print(f"    horizon={h}b: too few obs (n={len(sub)}), skipping")
                continue
            signed = sub[col] * sub["break_dir"]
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
    print("Tests ACCEPTANCE (strong close at a fresh extreme) vs. REJECTION (weak close) --")
    print("does close-location quality at a genuine volume-bar breakout predict the forward reaction?")


if __name__ == "__main__":
    main()
