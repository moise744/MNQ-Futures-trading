"""Logs XAUUSD_ARLB1 (Asian-range/London-breakout fade, "Judas swing") as
Trial #1 against the XAU/USD-OHLC variant-budget ledger
(`engine/xauusd_ohlc_variant_budget.py`) -- the FIRST EVER formal trial
on this ledger (0/60 -> 1/60), per the formal pre-registration at
`reports/XAUUSD_ARLB1_FORMAL_PREREGISTRATION_AND_GATE_RESULTS.md`.

The logged return_series is the VALIDATION block's own net-of-real-
spread-cost, point-value return series (2023-2025, the genuine out-of-
sample test population) -- matching the exact convention already
established for MNQ-OHLC Trial #1 (MNQ_CAA1, v22.11). Run once;
append-only.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.xauusd_corpus import load_range
from engine.xauusd_ohlc_variant_budget import log_trial
from xauusd_arlb1_formal_psr import HORIZON, point_returns_net
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled

VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    net = point_returns_net(labeled, VAL_START, VAL_END)
    net_list = net.tolist()
    mean_net = sum(net_list) / len(net_list)
    var_net = sum((x - mean_net) ** 2 for x in net_list) / (len(net_list) - 1)
    net_sharpe = mean_net / (var_net ** 0.5)

    trial = log_trial(
        hypothesis_id="XAUUSD_ARLB1",
        description=(
            "Asian-range/London-breakout fade ('Judas swing'): fade the London session's own first "
            "close beyond the Asian/Tokyo session's own high/low; entry at the breakout bar's own close, "
            "FADE direction (opposite the breakout); 60-minute fixed time exit. Formal Gate1/Gate2 "
            "pre-registration per reports/XAUUSD_ARLB1_FORMAL_PREREGISTRATION_AND_GATE_RESULTS.md. "
            "Construction frozen from Discovery-phase work v22.67-v22.69 (RESEARCH_RULES.md), unmodified. "
            "Classified PROMISING/EXPLORATORY. Discovery-phase record: 2-gate pass (6/6 cells p<=0.0007), "
            "6/6-year replication (5/6 individually significant), favorable and IMPROVING MAE/MFE "
            "(1.238 dev to 1.314 val), net-of-real-spread-cost significant in validation (p=0.0000), "
            "effect concentrates at the London open (~90% of events, matching the theory), robust across "
            "an 8-cell parameter grid (all significant, same sign), does NOT generalize to the London/NY "
            "session pair (sharpening rather than weakening the finding's own specificity)."
        ),
        parameters={
            "reference_session": "tokyo (Asian)",
            "breakout_session": "london",
            "horizon_minutes": HORIZON,
            "cost_model": "real bar-level bid/ask spread (Dukascopy), one round-turn crossing",
            "development_period": "2020-01-01/2022-12-31",
            "validation_period": f"{VAL_START}/{VAL_END}",
            "direction": "fade (reversal, opposite the breakout's own direction)",
        },
        fold_or_split="validation (2023-2025), out-of-sample vs. dev-derived frozen construction",
        phase="formal_gate1_gate2",
        n_bets=len(net_list),
        sharpe_ratio=float(net_sharpe),
        return_series=net_list,
        return_series_horizon="60-minute, net of real bar-level bid/ask spread, XAU/USD price units per bet",
    )
    print(f"Logged trial_id={trial.trial_id}, hypothesis_id={trial.hypothesis_id}, "
          f"n_bets={trial.n_bets}, sharpe_ratio={trial.sharpe_ratio:.4f}")


if __name__ == "__main__":
    main()
