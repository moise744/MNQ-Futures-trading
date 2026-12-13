"""XAU/USD track (RESEARCH_RULES.md v22.233+) -- Track B: the sustained CLV
-persistence construction just tested on MNQ (v22.234, MARGINAL), applied
fresh to XAU/USD's own NY session, no assumption of transfer (Part I Sec
2/22). Pure price/range (no volume at all), fully compliant with Track
B's own no-centralized-volume-assumption constraint for this instrument.

Mechanism, named loser, identical framing to the MNQ screen: PERSISTENCE
vs. EXHAUSTION, both tested equally.

Construction: NY-session-only, pure OHLC. CLV(bar) =
((close-low)-(high-close))/(high-low); a run qualifies at bar i if bars
[i-N+1, i] all have CLV >= +0.3 (bullish) or <= -0.3 (bearish), N=5,
causal (fires at the run's own Nth/final observed bar, never requiring
knowledge of what comes next). Forward return at 5/10/15/30 minutes
signed onto the run's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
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

N_BARS = 5
CLV_THRESHOLD = 0.3
FORWARD_HORIZONS_MIN = [5, 10, 15, 30]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    rng = ny["high"] - ny["low"]
    clv = np.where(rng > 0, ((ny["close"] - ny["low"]) - (ny["high"] - ny["close"])) / rng, 0.0)
    ny["clv"] = clv

    is_bull = ny["clv"] >= CLV_THRESHOLD
    is_bear = ny["clv"] <= -CLV_THRESHOLD
    bull_run = is_bull.rolling(N_BARS).sum() == N_BARS
    bear_run = is_bear.rolling(N_BARS).sum() == N_BARS

    ny["direction"] = 0
    ny.loc[bull_run, "direction"] = 1
    ny.loc[bear_run, "direction"] = -1
    return ny


def run_block(ny: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = ny[(ny.index >= pd.Timestamp(start, tz="UTC")) & (ny.index <= pd.Timestamp(end, tz="UTC"))]
    events = block[block["direction"] != 0]
    print(f"  n events: {len(events):,} ({(events['direction']==1).sum():,} bull runs, {(events['direction']==-1).sum():,} bear runs)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "PERSISTENCE" if res.point_estimate > 0 else "EXHAUSTION"
        print(f"    horizon={h:>2}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_signal(ny)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Cross-instrument test of MNQ's own sustained-CLV-persistence finding, built fresh.")


if __name__ == "__main__":
    main()
