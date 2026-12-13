"""XAU/USD track (RESEARCH_RULES.md v22.85+) -- the same classical body-based
"Engulfing Candle" pattern just tested on MNQ (v22.85, decisive NULL),
never tested on XAU/USD. Built fresh for this instrument per Part I
Sec 2/22's own cross-asset-independence requirement.

Mechanism and construction identical to the MNQ version. Staleness-gate
expectation disclosed up front.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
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

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    op = df["open"].to_numpy()
    cl = df["close"].to_numpy()
    n = len(df)

    direction = np.zeros(n, dtype=int)
    for i in range(1, n):
        prior_bearish = cl[i - 1] < op[i - 1]
        prior_bullish = cl[i - 1] > op[i - 1]
        cur_bullish = cl[i] > op[i]
        cur_bearish = cl[i] < op[i]
        if prior_bearish and cur_bullish and op[i] <= cl[i - 1] and cl[i] >= op[i - 1]:
            direction[i] = 1
        elif prior_bullish and cur_bearish and op[i] >= cl[i - 1] and cl[i] <= op[i - 1]:
            direction[i] = -1

    df["engulf_dir"] = direction
    return df


def run_block(ny: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny[(ny.index >= pd.Timestamp(start, tz=ny.index.tz)) & (ny.index <= pd.Timestamp(end, tz=ny.index.tz))]
    marked = build_signal(block)
    events = marked[marked["engulf_dir"] != 0].copy()
    print(f"  n engulfing events: {len(events):,} ({(events['engulf_dir']==1).sum():,} bullish, {(events['engulf_dir']==-1).sum():,} bearish)")

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["engulf_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the classical body-based Engulfing Candle pattern on XAU/USD (already NULL on MNQ,")
    print("v22.85) -- built independently.")


if __name__ == "__main__":
    main()
