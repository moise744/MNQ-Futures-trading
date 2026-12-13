"""XAU/USD track (RESEARCH_RULES.md v22.155+) -- continuing the fourth-independent
-edge search with a genuinely fresh DATA CHANNEL, not merely a fresh
price/volume construction: the corpus's own REAL bid/ask spread
(ask_close - bid_close, already used throughout this program for cost
modeling, Part II Sec II.3) used here for the first time as a
PREDICTIVE, quote-level microstructure feature in its own right, not a
cost input. Genuinely distinct from every already-tested construction,
all of which derive from price and/or volume.

Mechanism, named loser (Part II Sec II.6): an abnormal spike in the
quoted spread reflects a liquidity provider widening quotes -- either
in anticipation of informed flow (the provider protects itself ahead of
a genuine, still-unfolding directional move, favoring CONTINUATION of
whatever direction the spike bar itself moved) or simply as a symptom
of transient illiquidity that lets price move further than genuine
supply/demand would otherwise allow, correcting once normal liquidity
returns (favoring REVERSION). Both tested with equal seriousness.

Construction: full corpus (not session-restricted, since spread
dynamics are relevant across all sessions), 1-minute bars. Causal
spread z-score against a trailing 500-bar rolling distribution (shifted
by 1 bar, no lookahead); top-decile z-score defines a "spread-spike"
event; direction = sign of that bar's own (close - open); forward
5/10/15-minute return signed onto that direction (positive =
continuation).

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

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range

ZSCORE_WINDOW = 500
EXTREME_DECILE = 0.90
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(full: pd.DataFrame) -> pd.DataFrame:
    full = full.set_index("timestamp").copy()
    trailing_mean = full["spread"].rolling(ZSCORE_WINDOW, min_periods=ZSCORE_WINDOW).mean().shift(1)
    trailing_std = full["spread"].rolling(ZSCORE_WINDOW, min_periods=ZSCORE_WINDOW).std().shift(1)
    full["spread_z"] = (full["spread"] - trailing_mean) / trailing_std
    full["bar_dir"] = np.sign(full["close"] - full["open"])
    return full


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    valid = block.dropna(subset=["spread_z"])
    threshold = valid["spread_z"].quantile(EXTREME_DECILE)
    events = valid[(valid["spread_z"] >= threshold) & (valid["bar_dir"] != 0)]
    print(f"  n spread-spike events: {len(events):,}")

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
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    full = build_signal(full)

    run_block(full, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(full, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests the corpus's own REAL bid/ask spread as a predictive quote-level microstructure")
    print("feature -- a genuinely fresh data channel, distinct from every price/volume construction.")


if __name__ == "__main__":
    main()
