"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.403+)
-- Track B, a genuinely fresh Phase F-style combination of two already-
independently-validated pieces never paired before: the already-
established prior-close-vs-VWAP next-day REVERSION candidate (v22.358,
MARGINAL -- development significant REVERSION, p=0.0107; validation
fades to non-significance but stays correctly signed) conditioned on
the newly-validated Roll-spread DAILY illiquidity classifier (v22.399,
PROMISING/EXPLORATORY, decisive 6/6-year replicated illiquidity-
clustering finding).

Mechanism, both tested with equal seriousness: HIGH-illiquidity
(mechanical dislocation account -- a close-vs-VWAP premium/discount
that formed under a genuinely illiquid trading day is more likely to
reflect a temporary, forced mispricing that snaps back harder once
liquidity normalizes) vs. LOW-illiquidity (efficient-information
account -- a premium/discount that formed under a liquid, well-
functioning market is more likely to reflect genuine, still-settling
information, and should revert less, not more).

Construction: reuses `build_daily()` from
mnq_prior_close_vs_vwap_next_day_evidence_gathering.py verbatim (the
already-verified causal within-day VWAP and prior-day close-vs-VWAP
sign); combines with yesterday's own daily-aggregate Roll-implied
illiquidity RATIO (reusing `build_panel()`+`build_daily()` from
mnq_roll_spread_daily_persistence_evidence_gathering.py verbatim --
NOTE: the already-validated day-to-day PERSISTENCE ratio itself, not
merely the raw level, so this measures "how illiquid was yesterday
RELATIVE to its own recent history," matching the conditioning
variable's own already-established causal convention exactly).
HIGH/LOW illiquidity terciled within each block separately (this
program's own established convention). Standard dev 2020-2022/
validation 2023-2025 split.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Does NOT alter v22.358's own pooled MARGINAL classification
regardless of outcome. MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/XAUUSD_ARLB1
entirely untouched.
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
from mnq_prior_close_vs_vwap_next_day_evidence_gathering import build_daily as build_vwap_daily
from mnq_roll_spread_daily_persistence_evidence_gathering import build_panel as build_roll_panel
from mnq_roll_spread_daily_persistence_evidence_gathering import build_daily as build_roll_daily

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def merge_panels(rth: pd.DataFrame) -> pd.DataFrame:
    vwap_daily = build_vwap_daily(rth)
    roll_panel = build_roll_panel(rth)
    roll_daily = build_roll_daily(roll_panel)
    merged = vwap_daily.join(roll_daily[["spread_ratio"]], how="inner")
    return merged.dropna(subset=["prior_sign", "session_ret", "spread_ratio"])


def run_group(sub: pd.DataFrame, label: str):
    n = len(sub)
    if n < 30:
        print(f"    {label}: too few observations ({n}), skipping")
        return None
    signed = (sub["session_ret"] * sub["prior_sign"] * -1).to_numpy()  # REVERSION direction, matching v22.358's own primary finding
    res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"    {label}: n={n:,}, mean_reversion_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")
    return res


def run_block(merged: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = merged[(merged.index >= pd.Timestamp(start)) & (merged.index <= pd.Timestamp(end))]
    block = block[block["prior_sign"] != 0]
    lo = block["spread_ratio"].quantile(1 / 3)
    hi = block["spread_ratio"].quantile(2 / 3)
    low_g = block[block["spread_ratio"] <= lo]
    high_g = block[block["spread_ratio"] > hi]
    print(f"  n total: {len(block):,}")
    print("  LOW-illiquidity (efficient) days:")
    run_group(low_g, "low")
    print("  HIGH-illiquidity (mechanical dislocation) days:")
    run_group(high_g, "high")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building merged VWAP x Roll-spread-illiquidity panel...")
    merged = merge_panels(rth)
    print(f"Total usable days: {len(merged):,}")

    run_block(merged, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(merged, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Roll-spread-illiquidity conditioning of the prior-close-vs-VWAP reversion candidate (v22.358,")
    print("MARGINAL) -- does illiquidity discriminate a stronger mean-reversion tendency?")


if __name__ == "__main__":
    main()
