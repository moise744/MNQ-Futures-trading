"""Logs MNQ_MDEHV1 (multi-day extreme-move reversal, HIGH-volume-
conditioned) as Trial #3 against the MNQ-OHLC variant-budget ledger
(`engine/mnq_ohlc_variant_budget.py`), per the formal pre-registration at
`reports/MNQ_MDEHV1_FORMAL_PREREGISTRATION_AND_GATE_RESULTS.md`.

The logged return_series is the VALIDATION block's own net-of-cost,
point-value return series (2023-2025, the genuine out-of-sample test
population) -- matching the exact convention already established for
Trial #1 (MNQ_CAA1) and Trial #2 (MNQ_SMBR1). Run once; append-only.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.corpus import load_continuous_front_month
from engine.mnq_ohlc_variant_budget import log_trial
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_mdehv1_formal_psr import ASSUMED_ROUNDTURN_COST_POINTS, HOLD_DAYS, point_returns_for_block
from mnq_multiday_extreme_move_mae_mfe import build_daily_hilo
from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes, build_signal
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import (
    build_daily_volume, build_volume_zscore,
)

VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    daily_volume = build_daily_volume(rth)
    daily_hilo = build_daily_hilo(rth)
    signal = build_signal(daily_close)
    vol_z = build_volume_zscore(daily_volume)

    pts_gross = point_returns_for_block(signal, vol_z, daily_hilo, VAL_START, VAL_END)
    pts_net = (pts_gross - ASSUMED_ROUNDTURN_COST_POINTS).tolist()
    mean_net = sum(pts_net) / len(pts_net)
    var_net = sum((x - mean_net) ** 2 for x in pts_net) / (len(pts_net) - 1)
    net_sharpe = mean_net / (var_net ** 0.5)

    trial = log_trial(
        hypothesis_id="MNQ_MDEHV1",
        description=(
            "Multi-day extreme-move reversal, HIGH-volume-conditioned: trailing 3-day cumulative "
            "return z-scored against a trailing 60-day rolling std, top/bottom decile defines an "
            "extreme-move event; events additionally filtered to the top tercile of accompanying "
            "3-day volume (computed within each evaluation block separately); entry at the event "
            "day's own close, FADE direction; 3-trading-day fixed holding period. Formal Gate1/"
            "Gate2 pre-registration per reports/MNQ_MDEHV1_FORMAL_PREREGISTRATION_AND_GATE_RESULTS.md. "
            "Construction frozen from Discovery-phase work v22.128-v22.135/v22.153-154, unmodified. "
            "Classified PROMISING/EXPLORATORY, NOT SUPPORTED -- Gate 1 (development) passes decisively "
            "(p=0.0000); Gate 2 (validation) does NOT independently clear conventional significance on "
            "the block-bootstrap standard (p=0.211, n=52, a genuine power limitation), though same sign "
            "and magnitude as development and corroborated by CPCV (10/10 signed), threshold robustness "
            "(5/5 signed), a real and stable net-of-cost point estimate, favorable MAE/MFE (1.51/1.48), "
            "and 5/6-year replication. PSR reads strong in both blocks individually (0.9987 dev, 0.9534 "
            "validation) but disagrees with the block-bootstrap on validation's own individual "
            "significance -- both reported honestly. PBO (as-if) elevated at 0.65, tempered by the "
            "actual cutoff being tied for most-frequent in-sample-best. DSR not computed (trial "
            "population too thin at n=2 priors, and not on a comparable per-bet time-scale to this "
            "candidate's own 3-day-hold bets)."
        ),
        parameters={
            "window_days": 3,
            "zscore_trailing_days": 60,
            "extreme_decile": 0.10,
            "volume_conditioning_tercile": "top third (computed per-block)",
            "hold_days": HOLD_DAYS,
            "assumed_roundturn_cost_points": ASSUMED_ROUNDTURN_COST_POINTS,
            "development_period": "2020-01-01/2022-12-31",
            "validation_period": f"{VAL_START}/{VAL_END}",
            "direction": "fade (reversal, opposite the extreme move's own direction)",
        },
        fold_or_split="validation (2023-2025), out-of-sample vs. dev-derived frozen construction",
        phase="formal_gate1_gate2",
        n_bets=len(pts_net),
        sharpe_ratio=float(net_sharpe),
        return_series=pts_net,
        return_series_horizon="3-trading-day hold, net of 1.5pt assumed round-turn cost, points per bet",
    )
    print(f"Logged trial_id={trial.trial_id}, hypothesis_id={trial.hypothesis_id}, "
          f"n_bets={trial.n_bets}, sharpe_ratio={trial.sharpe_ratio:.4f}")


if __name__ == "__main__":
    main()
