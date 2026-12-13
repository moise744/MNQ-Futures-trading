"""Phase 5 -- Hypothesis KKKKKKK: H_WWW's own 1-minute Bollinger reversion
signal, restricted to touches whose own preceding 5-minute price
displacement (a "speed of approach" proxy) falls in the dev-block's own
FROZEN top tercile. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_KKKKKKK_PREREGISTRATION.md`. Nothing here may
be adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.www_speed_of_approach_evidence_gathering import build_signals_with_speed

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 0.5
SPEED_THRESHOLD = 22.0000  # FROZEN from the dev-block-only Discovery screen; never recomputed


def test_block(signals, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    fast = signals[signals["speed"] >= SPEED_THRESHOLD]
    print(f"  Qualifying (sequential, fast-approach) trades: n={len(fast)}")
    if len(fast) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None, []

    gate = block_bootstrap_mean(fast["trade_return"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  Gate (mean, predicted POSITIVE): mean={gate.point_estimate:+.4f}  p={gate.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate.point_estimate > MATERIALITY_FLOOR else 'short'}")
    return gate, fast["trade_return"].tolist()


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    dev_signals = build_signals_with_speed(dev_rth)
    dev_gate, dev_trades = test_block(dev_signals, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_gate is not None and dev_gate.significant_at_05 and dev_gate.point_estimate > 0
    gate2_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean, predicted POSITIVE, p<0.05): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, genuinely blind)")
        valid_rth = build_rth_bars(VALID_START, VALID_END)
        valid_signals = build_signals_with_speed(valid_rth)
        valid_gate, valid_trades = test_block(valid_signals, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_gate is not None and valid_gate.significant_at_05 and valid_gate.point_estimate > 0
        print(f"\nGate 3 (validation mean, predicted POSITIVE, p<0.05): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_KKKKKKK_www_fast_approach_bollinger_mnq",
        description="H_WWW's own 1-minute Bollinger Band (20-period, 2 std dev) touch reversion signal, "
                    "restricted to touches whose own preceding 5-minute net price displacement falls in the "
                    "dev-block's own FROZEN top tercile (speed >= 22.0pt) -- inspired by the video_transcripts/ "
                    "catalog's own 'speed of approach' claim. Independently pre-registered, reusing H_WWW's own "
                    "already-frozen entry/stop/hold logic verbatim (RESEARCH_RULES.md 0.11), not a re-test of WWW, XXX, "
                    "or any GEX/VXN-conditioned variant.",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "speed_threshold": SPEED_THRESHOLD,
                    "materiality_floor": MATERIALITY_FLOOR},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_trades) if valid_trades is None else len(dev_trades) + len(valid_trades),
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="10_minute_sequential",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
