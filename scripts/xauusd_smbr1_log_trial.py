"""Logs XAUUSD_SMBR1 (cross-instrument replication of MNQ's own streak
monotonic-body reversal) as Trial #2 against the XAU/USD-OHLC variant-
budget ledger -- designed specifically to give XAUUSD_ARLB1's own DSR
calculation a genuine second data point, per the owner's own explicit
instruction. XAUUSD_ARLB1's own registration is entirely unmodified by
this trial.

The logged return_series is the VALIDATION block's own net-of-real-
spread-cost, point-value return series (2023-2025) -- matching the
established convention for every other trial in this program. Run
once; append-only.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.xauusd_corpus import load_range
from engine.xauusd_ohlc_variant_budget import log_trial
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_smbr1_formal_psr import HORIZON, point_returns_net

VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    net = point_returns_net(ny, VAL_START, VAL_END)
    net_list = net.tolist()
    mean_net = sum(net_list) / len(net_list)
    var_net = sum((x - mean_net) ** 2 for x in net_list) / (len(net_list) - 1)
    net_sharpe = mean_net / (var_net ** 0.5)

    trial = log_trial(
        hypothesis_id="XAUUSD_SMBR1",
        description=(
            "Cross-instrument replication of MNQ's own streak monotonic-body reversal (MNQ_SMBR1): "
            "3+-bar same-direction 1-minute-close streaks (NY session) with a monotonic (accelerating OR "
            "decelerating) candle-body-size progression; entry at the streak's own final bar close, FADE "
            "direction; 15-minute fixed time exit; net of the corpus's own real bid/ask spread. Designed "
            "specifically as an independent second XAU/USD-OHLC trial to give XAUUSD_ARLB1's own DSR "
            "calculation a genuine second data point, per owner instruction (2026-09-06) -- "
            "XAUUSD_ARLB1's own registration is entirely unmodified by this trial. Construction frozen "
            "from Discovery-phase work v22.78, unmodified. Classified PROMISING/EXPLORATORY for the "
            "gross statistical claim -- the CLEANEST year-by-year replication this program has ever "
            "produced on any candidate (6/6 individual years, EVERY ONE at p=0.0000) -- but net-of-cost "
            "tradability is honestly weaker than XAUUSD_ARLB1's own (development essentially breakeven, "
            "PSR=0.6226; validation clears, PSR=0.9824), disclosed openly, not smoothed over. NOTE: this "
            "same mechanism, on MNQ, was separately found NOT causally executable live (MNQ_SMBR1's own "
            "critical lookahead finding, RESEARCH_RULES.md v22.100) -- that finding concerned MNQ_SMBR1's own "
            "specific event-timing implementation and has NOT been separately re-verified for this "
            "XAU/USD version as of this registration; flagged as an open item, not assumed resolved "
            "either way."
        ),
        parameters={
            "min_streak_bars": 3,
            "body_shape": "monotonic (accelerating or decelerating, pooled)",
            "horizon_minutes": HORIZON,
            "cost_model": "real bar-level bid/ask spread (Dukascopy), one round-turn crossing",
            "development_period": "2020-01-01/2022-12-31",
            "validation_period": f"{VAL_START}/{VAL_END}",
            "direction": "fade (reversal, opposite the streak's own direction)",
            "purpose": "independent second XAU-OHLC trial for DSR, does not modify XAUUSD_ARLB1",
        },
        fold_or_split="validation (2023-2025), out-of-sample vs. dev-derived frozen construction",
        phase="formal_gate1_gate2",
        n_bets=len(net_list),
        sharpe_ratio=float(net_sharpe),
        return_series=net_list,
        return_series_horizon="15-minute, net of real bar-level bid/ask spread, XAU/USD price units per bet",
    )
    print(f"Logged trial_id={trial.trial_id}, hypothesis_id={trial.hypothesis_id}, "
          f"n_bets={trial.n_bets}, sharpe_ratio={trial.sharpe_ratio:.4f}")


if __name__ == "__main__":
    main()
