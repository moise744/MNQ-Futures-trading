"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.90+) --
the Dollar Index (DTWEXBGS) day-over-day change construction just
tested on XAU/USD (v22.90, NULL), applied to MNQ directly -- completing
the cross-instrument comparison already done for the real-yield
variable (v22.87 MNQ, v22.89 XAU/USD).

Mechanism, named loser (Part II Sec II.6): a NEGATIVE account -- a
stronger dollar pressures large multinational tech companies' own
overseas earnings once translated back to USD (the Nasdaq-100 is
heavily weighted toward multinational technology firms with
substantial non-USD revenue), a real if less direct channel than gold's
own mechanical USD-denomination relationship. A contrarian/already-
priced-in account tested with equal seriousness -- per the staleness
gate, dollar strength is also often a "risk-off"/flight-to-quality
signal correlated with, not causing, equity weakness, so the causal
direction and even the sign are genuinely debated.

Construction: identical to the XAU/USD version -- DTWEXBGS's own
1-day-lagged day-over-day change vs. MNQ's own forward 1/3/5-trading-day
RTH close-to-close return, signed onto the NEGATIVE of the dollar-index
change's own direction (positive result = confirms the negative/pressure
account).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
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
from mnq_real_yield_change_direction_evidence_gathering import build_daily_closes
from xauusd_dollar_index_change_direction_evidence_gathering import load_dollar_change

FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(daily_close: pd.Series, dxy_change: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = daily_close.index
    dc_aligned = dxy_change.reindex(idx, method="ffill")

    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(daily_close.shift(-h)) - np.log(daily_close)
        sub = pd.DataFrame({"dc": dc_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["dc"] != 0]
        signed = (sub["fwd"] * -np.sign(sub["dc"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONFIRMS negative dollar-pressure account" if res.point_estimate > 0 else "CONTRADICTS negative dollar-pressure account"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    dxy_change = load_dollar_change()

    run_block(daily_close, dxy_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, dxy_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Completes the cross-instrument comparison already done for the real-yield variable -- Dollar")
    print("Index change tested directly on MNQ (already NULL on XAU/USD, v22.90).")


if __name__ == "__main__":
    main()
