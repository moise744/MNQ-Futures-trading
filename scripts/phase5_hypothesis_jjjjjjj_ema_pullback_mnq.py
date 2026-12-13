"""Phase 5 -- Hypothesis JJJJJJJ: 1-minute EMA pullback trend continuation
for MNQ (5-EMA stack 9/15/30/65/200, pullback-and-resume entry to the
9/15 EMA, mid-stack (30 EMA) structural exit). Implements EXACTLY the
frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_JJJJJJJ_PREREGISTRATION.md`. RTH-only,
same-day holding enforced, genuinely sequential from the start. Nothing
here may be adjusted based on the result (RESEARCH_RULES.md 0.20). Reuses
`build_trades` unchanged from the already-self-tested Discovery-phase
script (`scripts/ema_pullback_trend_continuation_evidence_gathering.py`)
-- the identical construction, not re-derived.
"""
from __future__ import annotations

from datetime import date

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.ema_pullback_trend_continuation_evidence_gathering import EMA_SPANS, build_trades
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 0.5


def test_block(trades, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  Qualifying (sequential) trades: n={len(trades)}")
    if len(trades) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None, []

    returns = trades["pnl"].tolist()
    gate = block_bootstrap_mean(returns, block_size=1, n_bootstrap=5000, seed=0)
    print(f"  Gate (mean, predicted POSITIVE): mean={gate.point_estimate:+.4f}  p={gate.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate.point_estimate > MATERIALITY_FLOOR else 'short'}")
    print(f"  Win rate: {(trades['pnl'] > 0).mean():.1%}")
    print(f"  Exit reasons: {trades['exit_reason'].value_counts().to_dict()}")
    return gate, returns


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading RTH-only 1-minute bars...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    print("Building trades...")
    dev_trades = build_trades(dev_rth)

    dev_gate, dev_returns = test_block(dev_trades, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_gate is not None and dev_gate.significant_at_05 and dev_gate.point_estimate > 0
    gate2_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean, predicted POSITIVE, p<0.05): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_returns = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block)")
        valid_rth = build_rth_bars(VALID_START, VALID_END)
        valid_trades = build_trades(valid_rth)
        valid_gate, valid_returns = test_block(valid_trades, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_gate is not None and valid_gate.significant_at_05 and valid_gate.point_estimate > 0
        gate3_floor = valid_gate is not None and valid_gate.point_estimate > MATERIALITY_FLOOR
        print(f"\nGate 3 (validation mean, predicted POSITIVE, p<0.05): {'PASS' if gate3_pass else 'FAIL'}")
        print(f"Gate 3b (validation cost floor): {'PASS' if gate3_floor else 'FAIL'}")
        gate3_pass = gate3_pass and gate3_floor
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_returns if valid_returns is not None else dev_returns
    trial = log_trial(
        hypothesis_id="JJJJJJJ_ema_pullback_trend_continuation_mnq",
        description="1-minute EMA-stack (9/15/30/65/200) pullback-and-resume trend continuation for MNQ, "
                    "mid-stack (30 EMA) structural exit, pullback-bar-derived stop -- predicted POSITIVE "
                    "(continuation), RTH-only, genuinely sequential from the start. Sourced from "
                    "video_transcripts/ catalog entry 1. Independently pre-registered, distinct from "
                    "Hypothesis A/D (daily breakout) and N (long-lookback sign-based continuation).",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "ema_spans": EMA_SPANS, "structural_exit_ema": 30,
                    "materiality_floor": MATERIALITY_FLOOR},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_returns) if valid_returns is None else len(dev_returns) + len(valid_returns),
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="per_trade_pnl_points",
    )
    print(f"\nLogged trial_id={trial.trial_id}. See reports/variant_budget_log.jsonl for the full record.")


if __name__ == "__main__":
    main()
