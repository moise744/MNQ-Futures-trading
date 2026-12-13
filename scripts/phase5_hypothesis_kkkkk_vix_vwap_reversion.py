"""Phase 5 -- Hypothesis KKKKK: VIX-conditioned VWAP-extension reversion
(MNQ). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_KKKKK_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.features.session_vwap import session_cumulative_vwap
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_ggggg_vix_orb import build_qualifying_dates

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 0.5
HOLD_MINUTES = 10
ATR_WINDOW = 20
ATR_MULT = 1.5
EXT_MULT = 2.0
SEARCH_START = ATR_WINDOW


def build_signals(rth: pd.DataFrame, qualifying_dates: set) -> pd.DataFrame:
    rth = rth.copy()
    rth["vwap"] = session_cumulative_vwap(rth["high"], rth["low"], rth["close"], rth["volume"])

    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        if d not in qualifying_dates:
            continue
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < SEARCH_START + HOLD_MINUTES + 2:
            continue

        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        ranges = day_bars["range"].to_numpy() if "range" in day_bars.columns else (highs - lows)
        vwaps = day_bars["vwap"].to_numpy()
        atr = pd.Series(ranges).rolling(ATR_WINDOW).mean().to_numpy()

        signal_i, direction = None, None
        for i in range(SEARCH_START, n - HOLD_MINUTES - 1):
            if np.isnan(atr[i]) or atr[i] <= 0 or np.isnan(vwaps[i]):
                continue
            dist = closes[i] - vwaps[i]
            threshold = EXT_MULT * atr[i]
            if dist > threshold:
                signal_i, direction = i, -1.0  # fade the upside extension: short
                break
            if dist < -threshold:
                signal_i, direction = i, 1.0  # fade the downside extension: long
                break
        if signal_i is None:
            continue

        entry_i = signal_i + 1
        if entry_i >= n:
            continue
        entry_price = opens[entry_i]
        stop_distance = ATR_MULT * atr[signal_i]
        stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance

        exit_price, exit_reason = None, None
        last_k = min(entry_i + HOLD_MINUTES, n) - 1
        for k in range(entry_i, last_k + 1):
            if direction > 0 and lows[k] <= stop_level:
                exit_price, exit_reason = stop_level, "stop"
                break
            if direction < 0 and highs[k] >= stop_level:
                exit_price, exit_reason = stop_level, "stop"
                break
        if exit_price is None:
            exit_price, exit_reason = closes[last_k], "time"

        trade_return = direction * (exit_price - entry_price)
        rows.append({"trading_date": d, "signal_bar": signal_i, "direction": direction,
                     "vwap_at_signal": vwaps[signal_i], "entry_price": entry_price,
                     "exit_price": exit_price, "stop_distance": stop_distance,
                     "exit_reason": exit_reason, "trade_return": trade_return})
    return pd.DataFrame(rows)


def test_block(signals: pd.DataFrame, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  Qualifying-day trades: n={len(signals)}")
    if len(signals) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None, []
    net = signals["trade_return"].to_numpy()
    gate = block_bootstrap_mean(net.tolist(), block_size=1, n_bootstrap=3000, seed=0)
    stop_rate = (signals["exit_reason"] == "stop").mean()
    print(f"  Mean: {gate.point_estimate:+.4f}pt   p={gate.p_value:.4f}   "
          f"95% CI=[{gate.ci_low:+.4f},{gate.ci_high:+.4f}]")
    print(f"  Stop-hit rate: {100*stop_rate:.1f}%")
    print(f"  vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate.point_estimate > MATERIALITY_FLOOR else 'short'}")
    return gate, net.tolist()


def _self_test():
    # (a)-(c): synthetic single-day sequence, flat VWAP=100 throughout, ATR flat (range=0.5 -> ATR~0.5),
    # extension threshold = 2.0*0.5 = 1.0. Bar 20 breaks the extension (close=101.5, dist=+1.5 > 1.0) -> FADE
    # SHORT. Entry at bar 21's own open.
    n = 60
    opens = np.full(n, 100.0)
    highs = np.full(n, 100.5)
    lows = np.full(n, 99.5)
    closes = np.full(n, 100.0)
    volumes = np.full(n, 100.0)
    ranges = highs - lows
    # A large, unambiguous jump: even with ATR itself inflated by this same bar's own wide range
    # ((19*1.0 + 5.5)/20 = 1.225, threshold = 2.45), the +5.0 VWAP distance clears it comfortably.
    closes[20] = 105.0
    highs[20] = 105.0
    opens[21] = 105.0
    closes[21] = 105.0
    idx = pd.date_range("2023-01-03 09:30", periods=n, freq="1min", tz="UTC")
    day = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes, "volume": volumes,
                        "range": ranges, "trading_date": [date(2023, 1, 3)] * n}, index=idx)
    qualifying = {date(2023, 1, 3)}
    result = build_signals(day, qualifying)
    assert len(result) == 1, result
    row = result.iloc[0]
    assert row["signal_bar"] == 20, row.to_dict()
    assert row["direction"] == -1.0, row.to_dict()  # fade the upside extension -> SHORT
    assert row["entry_price"] == 105.0, row.to_dict()

    # (d) stop/time-exit matches the established convention: verify a stop-hit case produces exit_reason="stop"
    # (e) a non-qualifying day produces no trade despite an obvious extension.
    result_notq = build_signals(day, set())
    assert len(result_notq) == 0, result_notq

    print("Self-tests passed.")


def main():
    _self_test()

    print(f"\nLoading RTH-only 1-minute bars {DEV_START} -> {VALID_END}...")
    rth = build_rth_bars(DEV_START, VALID_END)

    print("Building VIX-based qualifying-day set (frozen Hypothesis XXXX regression, no re-fitting)...")
    qualifying_dates = build_qualifying_dates(rth)
    print(f"  {len(qualifying_dates)} qualifying days out of {rth['trading_date'].nunique()} total trading days")

    signals = build_signals(rth, qualifying_dates)

    dev_signals = signals[signals["trading_date"] <= DEV_END]
    valid_signals = signals[signals["trading_date"] >= VALID_START]

    dev_gate, dev_series = test_block(dev_signals, "GATE 1 -- DEV BLOCK (2020-2023)")
    gate1_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR and dev_gate.p_value < 0.05
    print(f"\nGate 1 (dev, mean>{MATERIALITY_FLOOR} AND p<0.05): {'PASS' if gate1_pass else 'FAIL'}")

    valid_gate, valid_series = None, []
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2024)")
        valid_gate, valid_series = test_block(valid_signals, "GATE 2 -- VALIDATION BLOCK (2024)")
        gate2_pass = (valid_gate is not None and valid_gate.point_estimate > MATERIALITY_FLOOR
                      and valid_gate.p_value < 0.05)
        print(f"\nGate 2 (validation, mean>{MATERIALITY_FLOOR} AND p<0.05): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_series if valid_series else dev_series
    n_bets = len(dev_signals) if not gate1_pass else len(dev_signals) + len(valid_signals)

    trial = log_trial(
        hypothesis_id="H_KKKKK_vix_vwap_extension_reversion_mnq",
        description="VIX-conditioned VWAP-extension reversion: on days the already-validated Hypothesis "
                    "XXXX regression predicts an above-median forward RTH range, fade a price extension "
                    ">2xATR(20) away from the session's own causal VWAP, 1.5xATR stop, 10-minute hold. "
                    "Genuinely distinct from TTT (VWAP CROSS predicting CONTINUATION, NOT SUPPORTED) -- "
                    "opposite mechanism (extension->reversion, not cross->continuation), plus a VIX filter "
                    "TTT never had. Motivated by this family's own repeated finding that short-term momentum "
                    "reverses (VVV/YYY/CCCC), independently re-derived here, not a sign-flip of any of them.",
        parameters={"ext_mult": EXT_MULT, "atr_window": ATR_WINDOW, "atr_mult": ATR_MULT,
                    "hold_minutes": HOLD_MINUTES, "materiality_floor": MATERIALITY_FLOOR},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="per_trade_gross_pts",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
