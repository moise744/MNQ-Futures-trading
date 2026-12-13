"""Logs MNQ_SMBR1 (streak monotonic-body reversal) as Trial #2 against the
MNQ-OHLC variant-budget ledger (`engine/mnq_ohlc_variant_budget.py`), per
the formal pre-registration at
`reports/MNQ_SMBR1_FORMAL_PREREGISTRATION_AND_GATE_RESULTS.md`.

The logged return_series is the VALIDATION block's own net-of-cost,
point-value return series (2023-2025, the genuine out-of-sample test
population) -- matching the exact convention already established for
Trial #1 (MNQ_CAA1, v22.11). Run once; append-only.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.corpus import load_continuous_front_month
from engine.mnq_ohlc_variant_budget import log_trial
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_smbr1_formal_psr import ASSUMED_ROUNDTURN_COST_POINTS, HORIZON, get_events, point_returns

VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    val_events = get_events(rth, VAL_START, VAL_END)
    pts_gross = point_returns(rth, val_events)
    pts_net = (pts_gross - ASSUMED_ROUNDTURN_COST_POINTS).tolist()
    net_sharpe = (sum(pts_net) / len(pts_net)) / (sum((x - sum(pts_net) / len(pts_net)) ** 2 for x in pts_net) / (len(pts_net) - 1)) ** 0.5

    trial = log_trial(
        hypothesis_id="MNQ_SMBR1",
        description=(
            "Streak monotonic-body reversal: 3+-bar same-direction 1-minute-close streaks with a "
            "monotonic (accelerating OR decelerating) candle-body-size progression; entry at the streak's "
            "own final bar close, FADE direction (opposite the streak); 15-minute fixed time exit. "
            "Formal Gate1/Gate2 pre-registration per "
            "reports/MNQ_SMBR1_FORMAL_PREREGISTRATION_AND_GATE_RESULTS.md. Construction frozen from "
            "Discovery-phase work v22.76-v22.82 (RESEARCH_RULES.md), unmodified. Classified PROMISING/EXPLORATORY. "
            "Discovery-phase record: 2-gate pass (12/12 cells p=0.0000), 6/6-year replication (zero "
            "dissent), favorable MAE/MFE (1.55 dev/1.46 val), net-of-cost significance INDIVIDUALLY in "
            "both blocks, bets-reframing (1.15-1.16x reduction, significance holds), streak-length "
            "robustness (5/6 cells), timing-concentration check (holds evenly across the RTH session), "
            "CPCV (28/28 combinatorial paths correctly signed AND significant), and generalizes across "
            "MNQ RTH, MNQ overnight, and XAU/USD (though the XAU/USD side is not independently tradable "
            "net of its own real spread cost)."
        ),
        parameters={
            "min_streak_bars": 3,
            "body_shape": "monotonic (accelerating or decelerating, pooled)",
            "horizon_minutes": HORIZON,
            "assumed_roundturn_cost_points": ASSUMED_ROUNDTURN_COST_POINTS,
            "development_period": "2020-01-01/2022-12-31",
            "validation_period": f"{VAL_START}/{VAL_END}",
            "direction": "fade (reversal, opposite the streak's own direction)",
        },
        fold_or_split="validation (2023-2025), out-of-sample vs. dev-derived frozen construction",
        phase="formal_gate1_gate2",
        n_bets=len(pts_net),
        sharpe_ratio=float(net_sharpe),
        return_series=pts_net,
        return_series_horizon="15-minute, net of 1.5pt assumed round-turn cost, points per bet",
    )
    print(f"Logged trial_id={trial.trial_id}, hypothesis_id={trial.hypothesis_id}, "
          f"n_bets={trial.n_bets}, sharpe_ratio={trial.sharpe_ratio:.4f}")


if __name__ == "__main__":
    main()
