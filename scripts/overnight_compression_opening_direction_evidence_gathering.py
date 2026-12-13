"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): is the opening 30-minute window's own net
move a MORE RELIABLE predictor of rest-of-day direction when it follows a
COMPRESSED (quiet, low-range) overnight session than when it follows an
overnight session that was already volatile?

Genuinely distinct from every already-closed construction:
- opening_direction_evidence_gathering.py (raw opening_move alone, null,
  r=+0.04 p=0.20) and H_UUUUU (opening_move conditioned on the OPENING
  WINDOW's own relative VOLUME) both condition on something happening
  DURING the opening window itself. This instead conditions on the
  overnight REGIME that preceded it -- a genuinely different clock window
  (16:00 ET prior day through 09:30 ET today, MNQ's own price action, not
  gold's) and a genuinely different kind of predictor (a volatility-regime
  classifier, not a volume or price-position measure).
- H_GGGGG (VIX-conditioned opening-range breakout) used an external
  options-implied volatility gauge as the regime filter; this uses MNQ's
  OWN realized overnight range, a directly comparable but structurally
  distinct signal (an intrinsic breakout-quality read, not a broad-market
  fear gauge).
- H_RRRR/H_SSSS (60-minute-lagged SMA-slope trend CONTEXT, reversion) test
  a much finer, rolling INTRADAY trend measure, not an overnight-session
  compression regime.
- H_HHHHH (gold's own overnight/session lead-lag) uses gold's own price,
  not MNQ's own overnight range.

Mechanism (0.6): a decisive directional move that follows a genuinely quiet
overnight session is a plausible information-driven breakout (the market
had nothing to do overnight, then something happened at/near the US open) --
more likely to reflect real order flow that persists. The identical-looking
move following an ALREADY volatile/wide-ranging overnight session is more
likely to be continued noise from a market that was already choppy, with no
fresh reason to expect the opening move specifically to persist. Named
loser: a participant reacting identically to an opening move regardless of
whether the overnight tape was quiet or already agitated.
"""
from __future__ import annotations

import sys
from datetime import date, time, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_ttttt_rolling_baseline_joint_model import ROLLING_WINDOW, causal_rolling_ratio
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
OPENING_END = time(10, 0)
RTH_OPEN = time(9, 30)
RTH_CLOSE = time(16, 0)
OVERNIGHT_START_LOOKBACK_DAYS = 5  # enough calendar days to always contain the prior trading day's own 16:00 ET


def build_mnq_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        opening = day_bars[day_bars["ny_time"] < OPENING_END]
        rest = day_bars[day_bars["ny_time"] >= OPENING_END]
        if len(opening) < 15 or len(rest) < 60:
            continue
        opening_move = opening["close"].iloc[-1] - opening["open"].iloc[0]
        rest_move = rest["close"].iloc[-1] - rest["open"].iloc[0]
        rows.append({"date": d, "opening_move": opening_move, "rest_move": rest_move})
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def build_overnight_ranges(full_minute: pd.DataFrame, trading_dates: list) -> pd.DataFrame:
    """For each trading day D (except the very first), the overnight range
    is MNQ's own max(high)-min(low) over NY timestamps strictly between the
    PRIOR trading day's own 16:00 ET RTH close instant and D's own 09:30 ET
    RTH open instant -- computed directly from timestamp bounds, not from
    the `trading_date` grouping (which merges Sunday-reopen bars into
    Monday but otherwise leaves a normal weekday's overnight session split
    across two `trading_date` labels -- a timestamp-bound filter sidesteps
    that entirely and is strictly causal/knowable before D's own open)."""
    full_minute = full_minute.sort_index()
    ny_ts = full_minute.index.tz_convert("America/New_York")
    highs = full_minute["high"].to_numpy()
    lows = full_minute["low"].to_numpy()

    rows = []
    for i in range(1, len(trading_dates)):
        prior_d = trading_dates[i - 1]
        today_d = trading_dates[i]
        window_start = pd.Timestamp(prior_d).tz_localize("America/New_York") + pd.Timedelta(hours=16)
        window_end = pd.Timestamp(today_d).tz_localize("America/New_York") + pd.Timedelta(hours=9, minutes=30)
        mask = (ny_ts >= window_start) & (ny_ts < window_end)
        if mask.sum() < 30:
            continue
        rows.append({
            "date": today_d,
            "overnight_range": float(highs[mask].max() - lows[mask].min()),
        })
    return pd.DataFrame(rows)


def _self_test():
    # 40 densely-spaced synthetic bars inside each of two overnight windows
    # (clears the real function's own >=30-bar guard) -- window A (before
    # Jan-3) is tight/compressed, window B (before Jan-4) is wide/volatile.
    idx_a = pd.date_range("2023-01-02 21:00:00", periods=40, freq="5min", tz="UTC")
    idx_b = pd.date_range("2023-01-03 21:00:00", periods=40, freq="5min", tz="UTC")
    idx = idx_a.append(idx_b)

    n = 40
    rng_a_center = 100.5
    highs_a = np.full(n, rng_a_center + 0.5)  # tight range: 100.0-101.0 throughout
    lows_a = np.full(n, rng_a_center - 0.5)
    opens_a = np.full(n, rng_a_center)
    closes_a = np.full(n, rng_a_center)

    highs_b = np.linspace(100.0, 105.0, n)  # wide, trending range: drifts from ~95 to ~105
    lows_b = np.linspace(95.0, 100.0, n)
    opens_b = (highs_b + lows_b) / 2
    closes_b = opens_b

    full = pd.DataFrame({
        "high": np.concatenate([highs_a, highs_b]),
        "low": np.concatenate([lows_a, lows_b]),
        "open": np.concatenate([opens_a, opens_b]),
        "close": np.concatenate([closes_a, closes_b]),
        "volume": np.full(2 * n, 10),
    }, index=idx)

    trading_dates = [date(2023, 1, 2), date(2023, 1, 3), date(2023, 1, 4)]
    overnight = build_overnight_ranges(full, trading_dates)
    assert len(overnight) == 2, overnight
    range_jan3 = overnight[overnight["date"] == date(2023, 1, 3)].iloc[0]["overnight_range"]
    range_jan4 = overnight[overnight["date"] == date(2023, 1, 4)].iloc[0]["overnight_range"]
    # Jan-3's own overnight window (the first 3 bars: high max 101.0, low min 100.0) -> range 1.0
    assert abs(range_jan3 - 1.0) < 1e-9, range_jan3
    # Jan-4's own overnight window (bars 4-5: high max 105.0, low min 95.0) -> range 10.0, much wider
    assert abs(range_jan4 - 10.0) < 1e-9, range_jan4
    assert range_jan4 > range_jan3  # confirms the compression-vs-not distinction is captured correctly

    print("Self-test passed (overnight-window timestamp-bound extraction verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_mnq_daily_panel(rth)
    print(f"  n = {len(daily)} MNQ trading days (opening/rest panel)")

    print("Loading MNQ full continuous series (RTH + overnight) for the same window...")
    full_minute = load_continuous_front_month(start=SAMPLE_START - timedelta(days=10), end=DEV_END)
    full_minute = build_corrected_trading_date(full_minute)

    trading_dates = daily["date"].tolist()
    overnight = build_overnight_ranges(full_minute, trading_dates)
    print(f"  n = {len(overnight)} days with a usable overnight window")

    panel = daily.merge(overnight, on="date", how="inner")
    panel["overnight_range_ratio"] = causal_rolling_ratio(panel["overnight_range"], ROLLING_WINDOW)
    panel = panel.dropna(subset=["overnight_range_ratio"]).reset_index(drop=True)
    print(f"  n = {len(panel)} after rolling-baseline burn-in")

    print(f"\n{'='*90}\nBASELINE (already known): raw opening_move -> rest_move, unconditioned\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["opening_move"], panel["rest_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nCOMPRESSED overnight (below-median overnight_range_ratio) vs NOT\n{'='*90}")
    med = panel["overnight_range_ratio"].median()
    compressed = panel[panel["overnight_range_ratio"] < med]
    active = panel[panel["overnight_range_ratio"] >= med]

    r_c, p_c = stats.pearsonr(compressed["opening_move"], compressed["rest_move"])
    same_sign_c = (np.sign(compressed["opening_move"]) == np.sign(compressed["rest_move"])).mean()
    print(f"  COMPRESSED overnight (n={len(compressed)}): r={r_c:+.4f}  p={p_c:.4f}  "
          f"P(same sign)={100*same_sign_c:.1f}%")

    r_a, p_a = stats.pearsonr(active["opening_move"], active["rest_move"])
    same_sign_a = (np.sign(active["opening_move"]) == np.sign(active["rest_move"])).mean()
    print(f"  ACTIVE overnight     (n={len(active)}): r={r_a:+.4f}  p={p_a:.4f}  "
          f"P(same sign)={100*same_sign_a:.1f}%")

    print(f"\n{'='*90}\nCOMPRESSED overnight AND a large (top-tercile) opening move -- the cleanest breakout subset\n{'='*90}")
    big_move = compressed[compressed["opening_move"].abs() >= compressed["opening_move"].abs().quantile(2 / 3)]
    if len(big_move) >= 10:
        r_b, p_b = stats.pearsonr(big_move["opening_move"], big_move["rest_move"])
        same_sign_b = (np.sign(big_move["opening_move"]) == np.sign(big_move["rest_move"])).mean()
        print(f"  Compressed + big opening move (n={len(big_move)}): r={r_b:+.4f}  p={p_b:.4f}  "
              f"P(same sign)={100*same_sign_b:.1f}%")
    else:
        print(f"  Too few qualifying days (n={len(big_move)}) for a meaningful read.")


if __name__ == "__main__":
    main()
