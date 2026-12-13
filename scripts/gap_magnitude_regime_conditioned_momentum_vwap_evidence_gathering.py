"""Multi-timeframe research design, completing the gap-magnitude regime
grid: gap-magnitude (validated as this session's most robust, year-stable
regime signal, `GAP_MAGNITUDE_RANGE_EVIDENCE_GATHERING.md`) already failed
to rescue 30min ORB (`GAP_MAGNITUDE_REGIME_CONDITIONED_ORB_EVIDENCE_
GATHERING.md`). This tests the two remaining intraday mechanisms already
built this session: half-hour first/last-N momentum, and VWAP-deviation
reversion (Hyp L). Completes a full 3x3 grid (ADX, VIX, gap-magnitude) x
(ORB, momentum, VWAP-reversion) = 9 regime-conditioning combinations this
session, of which 7 are already closed nulls.

Data: MNQ 1-minute OHLCV, 2020-2023 development block. Not a pre-
registered hypothesis test. Block-bootstrap significance throughout. No
decision rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.session_vwap import session_cumulative_vwap, session_id
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_difference, block_bootstrap_mean

CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)
MOMENTUM_MINUTES = 30
ATR_MULTIPLE = 0.5
ATR_WINDOW = 20
WARMUP_MINUTES = 30
VWAP_HORIZON = 30
N_BOOTSTRAP = 5000


def build_ny_frame(df: pd.DataFrame) -> pd.DataFrame:
    ny_index = df.index.tz_convert("America/New_York")
    out = df.copy()
    out["ny_time"] = ny_index.time
    out["ny_date"] = ny_index.date
    return out


def compute_gaps(frame: pd.DataFrame) -> dict:
    """date -> abs(open - prior_close), cash session."""
    gaps = {}
    prev_close = None
    for ny_date, day_df in frame.groupby("ny_date"):
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) == 0:
            continue
        open_px = session["close"].iloc[0]
        if prev_close is not None:
            gaps[ny_date] = abs(open_px - prev_close)
        prev_close = session["close"].iloc[-1]
    return gaps


def part1_momentum(frame: pd.DataFrame, gaps: dict):
    print(f"\n{'='*70}\nPART 1: gap-magnitude regime gating half-hour first/last momentum\n{'='*70}")
    rows = []
    dates = sorted(frame["ny_date"].unique())
    prev_close_px = None
    for ny_date in dates:
        day_df = frame[frame["ny_date"] == ny_date]
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) < 2 * MOMENTUM_MINUTES:
            prev_close_px = session["close"].iloc[-1] if len(session) else prev_close_px
            continue
        p_first_end = session["close"].iloc[MOMENTUM_MINUTES - 1]
        p_last_start = session["close"].iloc[-(MOMENTUM_MINUTES + 1)]
        close_px = session["close"].iloc[-1]
        if prev_close_px is not None and ny_date in gaps:
            rows.append({"date": ny_date, "r_first": p_first_end - prev_close_px,
                         "r_last": close_px - p_last_start, "gap_abs": gaps[ny_date]})
        prev_close_px = close_px
    pairs = pd.DataFrame(rows)
    median_gap = pairs["gap_abs"].median()
    print(f"  n={len(pairs)}, median gap={median_gap:.2f}pt")

    res_all = block_bootstrap_correlation(pairs["r_first"].tolist(), pairs["r_last"].tolist(), block_size=1,
                                           n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Unconditional: r={res_all.point_estimate:+.4f}, p={res_all.p_value:.4f}")

    large = pairs[pairs["gap_abs"] >= median_gap]
    small = pairs[pairs["gap_abs"] < median_gap]
    res_large = block_bootstrap_correlation(large["r_first"].tolist(), large["r_last"].tolist(), block_size=1,
                                             n_bootstrap=N_BOOTSTRAP, seed=0)
    res_small = block_bootstrap_correlation(small["r_first"].tolist(), small["r_last"].tolist(), block_size=1,
                                             n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Large-gap half: n={len(large)}, r={res_large.point_estimate:+.4f}, p={res_large.p_value:.4f}")
    print(f"  Small-gap half: n={len(small)}, r={res_small.point_estimate:+.4f}, p={res_small.p_value:.4f}")

    large2 = large.copy()
    large2["year"] = pd.to_datetime(large2["date"]).dt.year
    print("  Large-gap-half regime breakdown by year:")
    for yr, sub in large2.groupby("year"):
        if len(sub) < 15:
            continue
        r, p = stats.pearsonr(sub["r_first"], sub["r_last"])
        print(f"    {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f}")


def part2_vwap(df: pd.DataFrame, frame: pd.DataFrame, gaps: dict):
    print(f"\n{'='*70}\nPART 2: gap-magnitude regime gating VWAP-deviation reversion (Hyp L)\n{'='*70}")
    close = df["close"]
    sid = session_id(close.index)
    vwap = session_cumulative_vwap(df["high"], df["low"], df["close"], df["volume"])
    deviation = close - vwap

    g = df.groupby(sid)
    daily = pd.DataFrame({"open": g["open"].first(), "high": g["high"].max(),
                          "low": g["low"].min(), "close": g["close"].last()})
    prev_close = daily["close"].shift(1)
    true_range = pd.concat([daily["high"] - daily["low"], (daily["high"] - prev_close).abs(),
                            (daily["low"] - prev_close).abs()], axis=1).max(axis=1)
    atr20 = true_range.rolling(ATR_WINDOW).mean().shift(1)
    threshold = sid.map((ATR_MULTIPLE * atr20).to_dict())

    session_start_ts = close.index.to_series().groupby(sid).transform("first")
    elapsed = close.index.to_series() - session_start_ts
    warmup_ok = elapsed >= pd.Timedelta(minutes=WARMUP_MINUTES)
    extended = deviation.abs() > threshold
    was_inside = (~extended).shift(1).fillna(False)
    fresh_cross = extended & was_inside & warmup_ok & threshold.notna()
    signal_idx = close.index[fresh_cross.to_numpy()]
    side = pd.Series(np.where(deviation.loc[signal_idx] > 0, -1, 1), index=signal_idx)
    signal_sid = sid.loc[signal_idx]

    close_arr = close.to_numpy()
    idx_pos = {ts: i for i, ts in enumerate(close.index)}
    pnls, gap_vals, dates = [], [], []
    for ts, s in side.items():
        i = idx_pos[ts]
        if i + VWAP_HORIZON >= len(close_arr):
            continue
        entry_px, exit_px = close_arr[i], close_arr[i + VWAP_HORIZON]
        sess_date = signal_sid.loc[ts]
        if sess_date not in gaps:
            continue
        pnls.append(s * (exit_px - entry_px))
        gap_vals.append(gaps[sess_date])
        dates.append(sess_date)

    trades = pd.DataFrame({"pnl": pnls, "gap_abs": gap_vals, "date": dates})
    median_gap = trades["gap_abs"].median()
    print(f"  n={len(trades)}, median gap={median_gap:.2f}pt")

    res_all = block_bootstrap_mean(trades["pnl"].tolist(), block_size=30, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Unconditional: mean={res_all.point_estimate:+.3f}pt, p={res_all.p_value:.4f}")

    large = trades[trades["gap_abs"] >= median_gap]
    small = trades[trades["gap_abs"] < median_gap]
    res_large = block_bootstrap_mean(large["pnl"].tolist(), block_size=30, n_bootstrap=N_BOOTSTRAP, seed=0)
    res_small = block_bootstrap_mean(small["pnl"].tolist(), block_size=30, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Large-gap half: n={len(large)}, mean={res_large.point_estimate:+.3f}pt, p={res_large.p_value:.4f}")
    print(f"  Small-gap half: n={len(small)}, mean={res_small.point_estimate:+.3f}pt, p={res_small.p_value:.4f}")

    res_diff = block_bootstrap_difference(large["pnl"].tolist(), small["pnl"].tolist(), block_size_a=30,
                                           block_size_b=30, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Difference (large-small): {res_diff.point_estimate:+.3f}pt, p={res_diff.p_value:.4f}")

    large2 = large.copy()
    large2["year"] = pd.to_datetime(large2["date"]).dt.year
    print("  Large-gap-half regime breakdown by year:")
    for yr, sub in large2.groupby("year"):
        if len(sub) < 15:
            continue
        t, p = stats.ttest_1samp(sub["pnl"], 0)
        print(f"    {yr}: n={len(sub)}, naive mean={sub['pnl'].mean():+.3f}, naive p={p:.4f}")


def main():
    print("Loading MNQ 1-minute continuous front-month series, 2020-2023...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    frame = build_ny_frame(df)
    gaps = compute_gaps(frame)

    part1_momentum(frame, gaps)
    part2_vwap(df, frame, gaps)

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
