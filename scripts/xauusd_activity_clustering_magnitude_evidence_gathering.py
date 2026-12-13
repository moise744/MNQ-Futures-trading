"""XAU/USD track (RESEARCH_RULES.md v22.147+) -- a genuinely fresh, independently
-motivated MAGNITUDE-only (Question A) test never performed on this
instrument: does XAU/USD's own intraday activity-clustering ratio
(Fano factor of 1-minute volume, Var/Mean, the exact construction
already decisively validated on MNQ as a forward-realized-volatility
predictor, v22.1, PROMISING/EXPLORATORY) also predict XAU/USD's own
forward realized volatility?

Genuinely distinct from the already-tested (and NULL) volume-
conditioning DIRECTIONAL screen on XAU/USD (v22.136, which tested
whether clustering discriminates a specific fade candidate's own
MAE/MFE -- a Question B/risk-shape test) -- this is a pure Question A
(magnitude) test of the underlying volatility-forecasting relationship
itself, on independent merit, mirroring MNQ's own already-validated
construction exactly rather than any existing candidate's own
conditioning needs. Disclosed: XAU/USD's own volume is broker-specific
(Dukascopy tick-count), not a consolidated tape (Part I Sec 3).

Mechanism, named loser (Part II Sec II.6): a near-critical,
self-exciting burst of trading activity (high Var/Mean of volume, i.e.
a few minutes of unusually concentrated activity rather than steady
flow) plausibly reflects a genuinely unstable, still-unfolding
liquidity/information event more likely to produce continued elevated
volatility in the following minutes -- the same account already
validated on MNQ (a 30-bar trailing Fano factor, level-controlled to
isolate burstiness from mere volume LEVEL).

Construction: NY-session-only. Causal trailing 30-bar Var(volume)/
Mean(volume); forward realized volatility (std of 1-min log returns)
at 5/10/15-minute horizons -- identical methodology to v22.1, applied
fresh to XAU/USD.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

CR_WINDOW_BARS = 30
MIN_WINDOW_BARS = 20
FORWARD_HORIZONS = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    ny["log_close"] = np.log(ny["close"])
    ny["ret_1m"] = ny["log_close"].diff(1)

    vol = ny["volume"]
    roll_mean = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).mean().shift(1)
    roll_var = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).var().shift(1)
    ny["clustering_ratio"] = roll_var / roll_mean

    for h in FORWARD_HORIZONS:
        fwd_std = ny["ret_1m"].shift(-1).rolling(h).std().shift(-(h - 1))
        ny[f"fwd_vol_{h}m"] = fwd_std
    return ny


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = df[(df.index >= pd.Timestamp(start, tz=df.index.tz)) & (df.index <= pd.Timestamp(end, tz=df.index.tz))]
    valid = block.dropna(subset=["clustering_ratio"])
    print(f"  n bars: {len(valid):,}")

    for h in FORWARD_HORIZONS:
        sub = valid.dropna(subset=[f"fwd_vol_{h}m"])
        x, y = sub["clustering_ratio"].to_numpy(), sub[f"fwd_vol_{h}m"].to_numpy()
        r = np.corrcoef(x, y)[0, 1]
        # block-bootstrap significance on the pairwise product (a standard correlation-significance proxy)
        centered = (x - x.mean()) * (y - y.mean())
        res = block_bootstrap_mean(centered.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, corr={r:+.4f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    signal = build_signal(ny)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the activity-clustering-ratio -> forward-realized-volatility relationship (already")
    print("validated on MNQ, v22.1) fresh on XAU/USD -- Question A (magnitude) only, on independent merit.")


if __name__ == "__main__":
    main()
