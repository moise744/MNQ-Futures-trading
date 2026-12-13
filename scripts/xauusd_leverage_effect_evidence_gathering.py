"""XAU/USD track (RESEARCH_RULES.md v22.62+) -- an independent test, on a
structurally different instrument, of the "leverage effect" already
decisively confirmed on MNQ (v22.39: negative returns raise future
volatility more than positive returns of the same size, all 18 test
cells significant and correctly signed). Unlike MNQ_CAA1's own
microstructure-specific mechanism (which failed to transfer to gold,
v22.38), the leverage effect is a general, structural financial-markets
phenomenon documented across equities, indices, and (per some literature)
commodities -- a reasonable prior that it is more likely to replicate
across instruments than an instrument-specific price-level mechanism.
This is NOT an assumption it transfers -- built and tested entirely
fresh on XAU/USD's own data, per Part I Sec 2/22's cross-asset-
independence requirement.

CRITICAL DESIGN POINT, unchanged from the MNQ version: "a large move
precedes higher future volatility" is close to trivially true (ordinary
volatility clustering) and would be an uninformative confirmation on its
own. The genuinely falsifiable claim is the SIGN asymmetry specifically
-- controlling for |past return| magnitude via terciles before comparing
negative- vs positive-signed subsets.

This is a QUESTION A (magnitude) screen only (RESEARCH_RULES.md Sec 6) -- makes
no directional claim.

Construction: NY-session-only (this track's own established primary
session), 1-minute Dukascopy bars. Past return = signed 30-bar (30-
minute) log return, causal. Forward realized volatility = std of the
next 5/10/15 one-minute log returns. Each block's own |past return|
distribution split into terciles; negative- vs positive-signed subsets
compared via block_bootstrap_difference. Standard dev 2020-2022/
validation 2023-2025 split.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

PAST_WINDOW_BARS = 30
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    log_close = np.log(ny["close"])
    ny["past_ret"] = log_close.diff(PAST_WINDOW_BARS)
    one_min_ret = log_close.diff(1)
    for h in FORWARD_HORIZONS_MIN:
        fwd_rets = pd.concat({i: one_min_ret.shift(-i) for i in range(1, h + 1)}, axis=1)
        ny[f"fwd_vol_{h}m"] = fwd_rets.std(axis=1)
    return ny


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())]
    valid = block.dropna(subset=["past_ret"])
    abs_ret = valid["past_ret"].abs()
    terciles = pd.qcut(abs_ret, 3, labels=["small", "medium", "large"])
    print(f"  n valid bars: {len(valid):,}")

    for h in FORWARD_HORIZONS_MIN:
        print(f"\n  --- forward horizon = {h}m ---")
        for tercile in ["small", "medium", "large"]:
            mask = terciles == tercile
            sub = valid.loc[mask, ["past_ret", f"fwd_vol_{h}m"]].dropna()
            neg = sub[sub["past_ret"] < 0][f"fwd_vol_{h}m"]
            pos = sub[sub["past_ret"] > 0][f"fwd_vol_{h}m"]
            if len(neg) < 30 or len(pos) < 30:
                print(f"    |magnitude|={tercile}: too few observations, skipping")
                continue
            res_diff = block_bootstrap_difference(neg.tolist(), pos.tolist(), BLOCK_SIZE, BLOCK_SIZE, n_bootstrap=2000, seed=0)
            sig = "SIGNIFICANT" if res_diff.p_value < 0.05 else "not significant"
            lean = "LEVERAGE-EFFECT-CONSISTENT (neg > pos)" if res_diff.point_estimate > 0 else "OPPOSITE (pos > neg)"
            print(f"    |magnitude|={tercile}: n_neg={len(neg):,}, n_pos={len(pos):,}, "
                  f"diff(neg-pos)={res_diff.point_estimate:+.6f}, p={res_diff.p_value:.4f} [{sig}] [{lean}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_signal(ny)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("QUESTION A (magnitude) ONLY -- an independent test of the leverage effect on XAU/USD, built")
    print("fresh on gold's own data, not assumed to transfer from MNQ (v22.39). Never treated as")
    print("directional evidence.")


if __name__ == "__main__":
    main()
