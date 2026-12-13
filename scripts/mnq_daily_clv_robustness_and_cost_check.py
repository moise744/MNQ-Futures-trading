"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.408+)
-- Phase 1 of the owner-directed research-strategy revision (v22.408):
finish the current CLV lead (v22.407, PROMISING/EXPLORATORY for the
LOW-CLV/REVERSAL directional-probability finding) through the remaining
standard gates -- parameter-robustness (Part I Sec 11's own threshold-
artifact-risk discipline) and realistic costs (Part I Sec 17) -- before
any further base-mechanism invention, per the new standing phase
sequence.

Reuses build_daily() from mnq_daily_clv_persistence_evidence_gathering.py
verbatim; the frozen construction (tercile split, LOW-CLV group,
REVERSAL direction) is unmodified throughout.

(1) Parameter-robustness grid: does the LOW-CLV/REVERSAL finding depend
on the exact tercile (33rd percentile) cutoff, or hold under reasonable
perturbation (quartile 25%, quintile 20%, and a looser 40% cutoff)?
(2) Realistic-cost check: net of the disclosed 1.5-point MNQ round-turn
cost (this program's own standing convention, e.g. v22.10), does the
LOW-CLV subset's own real point-value return survive?

Budget-free Discovery-phase diligence (RESEARCH_RULES.md Part II Sec II.12) --
not a pre-registered hypothesis, no variant budget consumed. Standard
dev 2020-2022/validation 2023-2025 split. MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/
XAUUSD_ARLB1 entirely untouched.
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
from mnq_daily_clv_persistence_evidence_gathering import build_daily

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
ROUND_TURN_COST_POINTS = 1.5  # disclosed standing MNQ cost assumption (e.g. v22.10)


def run_low_clv_cutoff(block: pd.DataFrame, cutoff: float, label: str):
    lo = block["clv"].quantile(cutoff)
    sub = block[block["clv"] <= lo]
    n = len(sub)
    if n < 20:
        print(f"    {label}: too few observations ({n}), skipping")
        return None
    cont_match = (np.sign(sub["next_day_ret"]) == -1).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"    {label} (cutoff={cutoff:.2f}): n={n}, P(continuation=down)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")
    return prob_res.point_estimate, prob_res.p_value


def run_robustness(daily: pd.DataFrame):
    print(f"\n{'=' * 90}\nPARAMETER-ROBUSTNESS GRID (LOW-CLV cutoff sweep)\n{'=' * 90}")
    cutoffs = {"quintile(0.20)": 0.20, "quartile(0.25)": 0.25, "tercile(0.333, original)": 1 / 3, "loose(0.40)": 0.40}
    for block_label, start, end in [("DEV", DEV_START, DEV_END), ("VAL", VAL_START, VAL_END)]:
        print(f"\n  -- {block_label} block --")
        block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
        for name, cutoff in cutoffs.items():
            run_low_clv_cutoff(block, cutoff, name)


def run_cost_check(daily: pd.DataFrame):
    print(f"\n{'=' * 90}\nREALISTIC-COST CHECK (net of {ROUND_TURN_COST_POINTS}pt round-turn, LOW-CLV, REVERSAL entry = fade)\n{'=' * 90}")
    # LOW-CLV -> REVERSAL means we bet on next_day_ret being UP (fade the weak close). Real point value:
    # MNQ index points; if entering long (betting up) after a LOW-CLV day, point P&L = index-point next_day change - cost.
    for block_label, start, end in [("DEV", DEV_START, DEV_END), ("VAL", VAL_START, VAL_END)]:
        block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
        lo = block["clv"].quantile(1 / 3)
        sub = block[block["clv"] <= lo]
        n = len(sub)
        if n < 20:
            print(f"  {block_label}: too few obs, skipping")
            continue
        # next_day_ret is a log return; approximate point move using the day's own open price level
        point_moves = sub["next_day_ret"] * sub["day_close"]  # approx dollar/point move on MNQ's own price level
        gross_res = block_bootstrap_mean(point_moves.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        net_moves = (point_moves - ROUND_TURN_COST_POINTS).tolist()
        net_res = block_bootstrap_mean(net_moves, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        win_rate = (point_moves > ROUND_TURN_COST_POINTS).mean()
        sig_g = "SIG" if gross_res.p_value < 0.05 else "ns"
        sig_n = "SIG" if net_res.p_value < 0.05 else "ns"
        print(f"  {block_label}: n={n}, gross mean={gross_res.point_estimate:+.2f}pt p={gross_res.p_value:.4f} [{sig_g}] "
              f"| net mean={net_res.point_estimate:+.2f}pt p={net_res.p_value:.4f} [{sig_n}] | win_rate(net>0)={win_rate:.3f}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Rebuilding the frozen daily CLV panel (v22.407, unmodified)...")
    daily = build_daily(rth)
    print(f"Total usable trading days: {len(daily)}")

    run_robustness(daily)
    run_cost_check(daily)

    print(f"\n{'=' * 90}\nDiligence conclusion (Phase 1 of the v22.408 research-strategy revision)")
    print("=" * 90)
    print("Robustness and realistic-cost checks on the LOW-CLV/REVERSAL finding from v22.407.")


if __name__ == "__main__":
    main()
