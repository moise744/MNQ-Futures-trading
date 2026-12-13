"""Phase 5 -- Hypothesis GGGGG: VIX-conditioned opening-range breakout
(MNQ). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_GGGGG_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 0.5
REF_MINUTES = 15
HOLD_MINUTES = 30
ATR_WINDOW = 20
ATR_MULT = 1.5
LAST_ENTRY_ET = time(15, 30)

VIX_PATH = "data/external_macro/fred_vixcls.csv"
VIX_MEAN = 22.836188605108052
VIX_STD = 8.463388502702527
COEF_CONST = 225.12745579567766
COEF_VIX_Z = 48.62378765959594
PREDICTED_RANGE_MEDIAN = 216.64646957398065


def predicted_range(vix_close: float) -> float:
    vix_z = (vix_close - VIX_MEAN) / VIX_STD
    return COEF_CONST + COEF_VIX_Z * vix_z


def build_qualifying_dates(rth: pd.DataFrame) -> set:
    """Day t qualifies if the most recent VIX close strictly before day t's
    own RTH open predicts an above-dev-median forward range -- reuses
    Hypothesis XXXX's own frozen regression exactly, no re-fitting."""
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    trading_dates = sorted(rth["trading_date"].unique())
    vix_by_date = dict(zip(pd.to_datetime(vix["observation_date"]).dt.date, vix["VIXCLS"]))
    vix_dates_sorted = sorted(vix_by_date.keys())

    qualifying = set()
    for d in trading_dates:
        # most recent VIX date strictly before d
        prior_vix_dates = [vd for vd in vix_dates_sorted if vd < d]
        if not prior_vix_dates:
            continue
        last_vix_date = prior_vix_dates[-1]
        pr = predicted_range(vix_by_date[last_vix_date])
        if pr > PREDICTED_RANGE_MEDIAN:
            qualifying.add(d)
    return qualifying


def build_signals(rth: pd.DataFrame, qualifying_dates: set) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        if d not in qualifying_dates:
            continue
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < REF_MINUTES + HOLD_MINUTES + 2:
            continue

        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        ranges = day_bars["range"].to_numpy()
        atr = pd.Series(ranges).rolling(ATR_WINDOW).mean().to_numpy()

        ref_high = highs[:REF_MINUTES].max()
        ref_low = lows[:REF_MINUTES].min()

        # Last entry bar allowed: 15:30 ET -- convert to an index via time-of-day, matching build_rth_bars's
        # own ny_time column if present, else fall back to a bar-count proxy (RTH 09:30-16:00 = 390 bars;
        # 15:30 is bar index 360 from the open, i.e. index 359 zero-based signal bar allows one more entry bar).
        if "ny_time" in day_bars.columns:
            last_entry_mask = day_bars["ny_time"] <= LAST_ENTRY_ET
            last_signal_idx = int(np.where(last_entry_mask)[0][-1]) if last_entry_mask.any() else n - 2
        else:
            last_signal_idx = min(359, n - 2)

        signal_i = None
        direction = None
        # Signal search starts once BOTH the 15-minute reference range AND ATR(20) are available -- a
        # breakout detected before bar 20 (0-indexed) would have no valid ATR-derived stop distance yet.
        search_start = max(REF_MINUTES, ATR_WINDOW)
        for i in range(search_start, min(last_signal_idx + 1, n - 1)):
            if closes[i] > ref_high:
                signal_i, direction = i, 1.0
                break
            if closes[i] < ref_low:
                signal_i, direction = i, -1.0
                break
        if signal_i is None:
            continue

        entry_i = signal_i + 1
        if entry_i >= n or np.isnan(atr[signal_i]) or atr[signal_i] <= 0:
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
            exit_price, exit_reason = closes[last_k], "time_or_rth_close"

        trade_return = direction * (exit_price - entry_price)
        rows.append({"trading_date": d, "signal_bar": signal_i, "direction": direction,
                     "ref_high": ref_high, "ref_low": ref_low, "entry_price": entry_price,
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
    """Boundary-case verification before trusting any real-data result."""
    # (a) predicted_range correctly classifies a high/low VIX day.
    assert predicted_range(VIX_MEAN + VIX_STD) > PREDICTED_RANGE_MEDIAN  # +1 std VIX -> qualifies
    assert predicted_range(VIX_MEAN - VIX_STD) < PREDICTED_RANGE_MEDIAN  # -1 std VIX -> does not

    # (b)-(e): synthetic single-day bar sequence, ref range from first 15 bars, breakout detected at bar 20
    # (0-indexed) -- the earliest point ATR(20) is available, per the search_start=max(REF_MINUTES,ATR_WINDOW)
    # fix this self-test itself caught -- entry at bar 21's open, stop 1.5*ATR(20) away, 30-min hold.
    n = 70
    opens = np.full(n, 100.0)
    highs = np.full(n, 100.5)
    lows = np.full(n, 99.5)
    closes = np.full(n, 100.0)
    ranges = highs - lows
    # First 20 bars: normal range 99.5-100.5 (both the 15-bar reference window and the 20-bar ATR window sit
    # inside this flat stretch). Bar 20 (21st bar): breaks above the reference high (close=101.0).
    closes[20] = 101.0
    highs[20] = 101.0
    opens[21] = 101.0
    closes[21] = 101.0
    day = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes, "range": ranges,
                        "trading_date": [date(2023, 1, 3)] * n})
    qualifying = {date(2023, 1, 3)}
    result = build_signals(day, qualifying)
    assert len(result) == 1, result
    row = result.iloc[0]
    assert row["signal_bar"] == 20, row.to_dict()
    assert row["direction"] == 1.0, row.to_dict()
    assert row["entry_price"] == 101.0, row.to_dict()  # bar 21's own open

    # (e) a day with no breakout produces no trade.
    day_flat = pd.DataFrame({"open": np.full(n, 100.0), "high": np.full(n, 100.3), "low": np.full(n, 99.7),
                             "close": np.full(n, 100.0), "range": np.full(n, 0.6),
                             "trading_date": [date(2023, 1, 4)] * n})
    result_flat = build_signals(day_flat, {date(2023, 1, 4)})
    assert len(result_flat) == 0, result_flat

    # A non-qualifying day (not in qualifying_dates) produces no trade even with an obvious breakout.
    result_notq = build_signals(day, set())
    assert len(result_notq) == 0, result_notq

    print("Self-tests passed.")


def main():
    _self_test()

    print(f"\nLoading RTH-only 1-minute bars {DEV_START} -> {VALID_END}...")
    rth = build_rth_bars(DEV_START, VALID_END)

    print("Building VIX-based qualifying-day set (frozen Hypothesis XXXX regression, no re-fitting)...")
    qualifying_dates = build_qualifying_dates(rth)
    print(f"  {len(qualifying_dates)} qualifying days out of "
          f"{rth['trading_date'].nunique()} total trading days")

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
        hypothesis_id="H_GGGGG_vix_conditioned_orb_mnq",
        description="VIX-conditioned opening-range breakout: on days the already-validated Hypothesis XXXX "
                    "regression predicts an above-median forward RTH range, trade a 15-minute-range breakout "
                    "with a 1.5xATR(20) stop and 30-minute hold. Genuinely distinct from the already-closed "
                    "unconditional Hypothesis C (30-min ORB, no VIX filter) -- tests a conditioning/"
                    "interaction effect, not a repeat. First hypothesis under the newly-raised (135->155) "
                    "MNQ variant budget.",
        parameters={"ref_minutes": REF_MINUTES, "hold_minutes": HOLD_MINUTES, "atr_window": ATR_WINDOW,
                    "atr_mult": ATR_MULT, "materiality_floor": MATERIALITY_FLOOR,
                    "predicted_range_median": PREDICTED_RANGE_MEDIAN},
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
