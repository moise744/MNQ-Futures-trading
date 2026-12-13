"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.199+)
-- a genuinely distinct time-horizon test of overnight efficiency
(Kaufman's Efficiency Ratio, |gap|/overnight-range, first used in
v22.187): does HIGH overnight efficiency (a genuine, low-noise
directional overnight move) predict the FULL RTH SESSION's own net
directional continuation (open-to-close), rather than merely the early
-open reaction already tested in v22.187 (5/10/15-minute horizons,
NULL for discrimination)? A genuinely different target horizon, not a
narrower cut of the same test -- v22.187 never examined the full-day
outcome.

Not a rescue of v22.187's own already-closed NULL result (Part I Sec
12) -- a materially different target (full-session return, not the
first 15 minutes) is being tested, independently motivated by the idea
that a genuine, low-noise overnight conviction might take the entire
session to fully express itself rather than resolving in the first few
minutes.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH-EFFICIENCY/FULL-DAY-CONTINUATION account -- genuine,
low-noise overnight conviction should continue to influence RTH
participants' own directional bias for the whole session, not just the
opening minutes. LOW-EFFICIENCY/NO-EDGE account -- a choppy overnight
session carries no real directional information regardless of horizon.

Construction: reuses the identical overnight-gap (v22.26) and overnight
-range (v22.185) infrastructure verbatim; efficiency = |gap|/overnight
-range, terciled. Target = full RTH session return (close-to-open),
signed onto the gap's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_gap_efficiency_conditioning_evidence_gathering import build_panel
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_group(panel: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(panel):,}")
    if len(panel) < 30:
        print("    too few events, skipping")
        return
    fullday_ret = np.log(panel["rth_close"] / panel["rth_open"])
    signed = (fullday_ret * panel["gap_direction"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "FULL-DAY CONTINUATION" if res.point_estimate > 0 else "FULL-DAY REVERSAL"
    print(f"    mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    block = block[block["gap_direction"] != 0]
    threshold_lo = block["efficiency"].quantile(1 / 3)
    threshold_hi = block["efficiency"].quantile(2 / 3)
    high_eff = block[block["efficiency"] >= threshold_hi]
    low_eff = block[block["efficiency"] <= threshold_lo]
    run_group(high_eff, "HIGH efficiency (directional, low-noise overnight)")
    run_group(low_eff, "LOW efficiency (choppy, indecisive overnight)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building overnight-gap + overnight-range panel, computing efficiency ratio...")
    panel = build_panel(full, rth)
    print(f"Total usable gap-days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Full-RTH-session target -- genuinely distinct horizon from v22.187's own 5/10/15-minute test.")


if __name__ == "__main__":
    main()
