"""OHLC-Based Technical Edge Discovery Program -- the FIRST screen this
entire session to use MNQ volume, explicitly labeled as a distinct
"OHLC + volume" variant per Part I Sec 3 Restriction 3 ("MNQ volume, if
used at all, must be explicitly separated from pure-OHLC findings... a
distinct variant, never silently merged with pure OHLC results"). Every
prior screen this session was pure-OHLC only; this one adds MNQ's own
genuinely exchange-reported volume (not broker-specific, unlike XAU/USD,
per Part I Sec 3's own restated volume policy) as an explicit,
labeled-separate conditioning variable.

Tests the classic, well-established "volume confirms breakout" idea
(e.g. Karpoff 1987, "The Relation Between Price Changes and Trading
Volume: A Survey," Journal of Financial and Quantitative Analysis) --
applied to the round-number barrier construction just tested pure-OHLC
this session (MNQ_OHLC_LITERATURE_ROUND_NUMBER_BARRIER_EVIDENCE_
GATHERING.md, classified MARGINAL/weaker: real at 15m in development,
p=0.0013, not confirmed in validation). This is explicitly NOT a rescue
attempt of that pure-OHLC finding -- it is a distinct, separately-labeled
variant testing a different, well-motivated question (does volume at
the break bar itself carry additional information beyond price alone),
with both regimes reported in full regardless of outcome (Part I
Sec 12's own anti-cherry-picking discipline).

Mechanism, named loser (Part II Sec II.6): a round-level break on
disproportionately high volume plausibly reflects genuine, broad
participation absorbing the level's own resting-order concentration --
a low-volume break is more likely to be a thin, easily-reversed
crossing. HIGH-VOLUME BREAKS CONTINUE more reliably; LOW-VOLUME BREAKS
FADE more reliably. Both tested, neither assumed.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied within each volume regime separately.

Data scope: RTH session only. OHLC + MNQ's own exchange-reported volume,
explicitly labeled as a distinct variant from every prior pure-OHLC
screen this session, per Part I Sec 3 Restriction 3.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.mnq_phaseB_round_number_barrier_evidence_gathering import (
    BLOCK_SIZE,
    FORWARD_HORIZONS,
    ROUND_INCREMENT,
    build_signal,
    to_rth,
)

VOLUME_LOOKBACK_MINUTES = 20 * 390  # trailing ~20 trading days of 1-minute bars
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_volume_regime(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # Causal volume z-score: the current bar's own volume relative to its own trailing
    # distribution, shifted so the current bar never contributes to its own baseline.
    vol_mean = df["volume"].rolling(VOLUME_LOOKBACK_MINUTES).mean().shift(1)
    vol_std = df["volume"].rolling(VOLUME_LOOKBACK_MINUTES).std().shift(1)
    df["volume_z"] = (df["volume"] - vol_mean) / vol_std
    return df


def run_regime(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    cross_bars = df[df["cross_dir"] != 0]
    print(f"  n crossings: {len(cross_bars):,}")
    for h in FORWARD_HORIZONS:
        sub = cross_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "ACCELERATION (continuation)" if res.point_estimate > 0 else "REJECTION (fade)"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, columns: {list(rth.columns)}")

    sig = build_signal(rth)
    sig = add_volume_regime(sig)

    for block_label, start, end in [("DEVELOPMENT", DEV_START, DEV_END), ("VALIDATION", VAL_START, VAL_END)]:
        block = sig[(sig.index.date >= pd.Timestamp(start).date()) & (sig.index.date <= pd.Timestamp(end).date())]
        cross_block = block[block["cross_dir"] != 0].dropna(subset=["volume_z"])
        vol_median = cross_block["volume_z"].median()
        hi_vol_idx = cross_block[cross_block["volume_z"] > vol_median].index
        lo_vol_idx = cross_block[cross_block["volume_z"] <= vol_median].index
        run_regime(block.loc[block.index.isin(hi_vol_idx) | (block["cross_dir"] == 0)],
                   f"{block_label} block ({start}..{end}) -- HIGH-VOLUME breaks (above own median volume_z)")
        run_regime(block.loc[block.index.isin(lo_vol_idx) | (block["cross_dir"] == 0)],
                   f"{block_label} block ({start}..{end}) -- LOW-VOLUME breaks (at/below own median volume_z)")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print(f"EXPLICIT OHLC+VOLUME VARIANT (Part I Sec 3 Restriction 3) -- round-{ROUND_INCREMENT:.0f} breaks,")
    print("volume-regime conditioned. Split-sample discipline (Part I Sec 10): only encouraging if BOTH")
    print("blocks agree in sign and significance for the SAME regime.")


if __name__ == "__main__":
    main()
