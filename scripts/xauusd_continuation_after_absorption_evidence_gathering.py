"""XAU/USD track (RESEARCH_RULES.md v22.37+) -- an independent test, on a
structurally different instrument, of the same general HYPOTHESIS behind
MNQ's own best candidate (`MNQ_CAA1`, continuation-after-absorption at
the prior RTH day's own high/low, PROMISING/EXPLORATORY): does a
heavy-volume test of a widely-referenced objective level, that does NOT
break the level, tend to resolve via CONTINUATION in the direction of
the test rather than a fade?

WHY THIS, NOW: the owner's own explicit strategic goal (2026-09-05) is to
find a genuinely INDEPENDENT edge to eventually combine with MNQ_CAA1
into a diversified portfolio -- true diversification requires an edge
whose RETURNS are not correlated with MNQ_CAA1's own, and a different
underlying market (gold vs. a Nasdaq-100 equity index future) is
structurally far more likely to deliver that than another MNQ-only
signal, regardless of how different the MNQ-only mechanism looks on
paper (both would still share MNQ's own market-wide shock days). This is
NOT an assumption that MNQ_CAA1's own result "transfers" to gold -- it is
a fresh, independently-motivated, independently-parameterized test of the
same general hypothesis, built and evaluated entirely on XAU/USD's own
data, per Part I Sec 2/Sec 22's own explicit cross-asset-independence
requirement (never assume a finding from one instrument applies to
another without testing it fresh; a positive result on both sides would
be valuable cross-market evidence only once each stands independently).

Data scope (Part I Sec 3): XAU/USD 1-minute Dukascopy corpus, BID-close
OHLC, resampled/filtered to the NEW YORK session specifically (the
already-established primary session for this track, per v20.8/v20.16).
Volume is this feed's own broker-specific tick-count proxy (Dukascopy),
explicitly disclosed as such and NOT equivalent to a consolidated-tape
measure (Part I Sec 3's own XAU/USD volume policy) -- used here for
exploratory purposes only, per that section's own explicit permission.

"Prior day" for XAU/USD is defined as the immediately preceding NY-session
trading day (grouped by NY-local calendar date, DST-aware) -- the natural
analogue to MNQ's own prior RTH day, since XAU/USD has no single daily
session close/open the way MNQ's RTH does; the NY session is used as the
stand-in daily reference window, a disclosed, reasonable choice, not
itself validated.

Parameters (tolerance fraction, volume tercile) are chosen fresh here as
independently reasonable defaults -- NOT copied from MNQ_CAA1 by
assumption of transferability, though they happen to start at the same
round numbers MNQ_CAA1 itself started from (10% tolerance, top-tercile
volume) for lack of any XAU/USD-specific reason to prefer a different
starting point; a robustness check across a parameter grid, if this
screen shows a real effect, would be the natural next step exactly as it
was for MNQ_CAA1 (v22.9).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, Part III, 0/60 used). Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025, matching
this track's own established convention.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.features.xauusd_sessions import session_label, to_session_time
from engine.xauusd_corpus import load_range

TOLERANCE_FRACTION = 0.10
HIGH_VOLUME_TERCILE = 2 / 3
VOLUME_AVG_WINDOW_BARS = 20 * 540  # ~20 NY-session trading days (9h/day, 1-min bars), causal
FORWARD_HORIZONS_MIN = [5, 10, 15]
MAE_MFE_HORIZON_MIN = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_ny_session(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["session"] = session_label(df["timestamp"])
    ny = df[df["session"] == "new_york"].copy()
    ny_local = to_session_time(ny, "America/New_York")
    ny["trade_date"] = ny_local.dt.date
    ny = ny.set_index("timestamp")
    return ny


def build_prior_day_levels(ny: pd.DataFrame) -> pd.DataFrame:
    daily_hi = ny.groupby("trade_date")["high"].max()
    daily_lo = ny.groupby("trade_date")["low"].min()
    dates_sorted = sorted(daily_hi.index)
    prior_hi_map = {d: np.nan for d in dates_sorted}
    prior_lo_map = {d: np.nan for d in dates_sorted}
    for i in range(1, len(dates_sorted)):
        prior_hi_map[dates_sorted[i]] = daily_hi[dates_sorted[i - 1]]
        prior_lo_map[dates_sorted[i]] = daily_lo[dates_sorted[i - 1]]
    ny = ny.copy()
    ny["prior_day_high"] = ny["trade_date"].map(prior_hi_map)
    ny["prior_day_low"] = ny["trade_date"].map(prior_lo_map)
    return ny


def compute_vol_ratio(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    vol_avg = ny["volume"].rolling(VOLUME_AVG_WINDOW_BARS, min_periods=540).mean().shift(1)
    ny["vol_ratio"] = ny["volume"] / vol_avg
    return ny


def find_absorption_tests(ny: pd.DataFrame, vol_thresh: float) -> pd.DataFrame:
    ny = ny.copy()
    prior_range = ny["prior_day_high"] - ny["prior_day_low"]
    tol = prior_range * TOLERANCE_FRACTION

    highs, lows = ny["high"].to_numpy(), ny["low"].to_numpy()
    phi, plo = ny["prior_day_high"].to_numpy(), ny["prior_day_low"].to_numpy()
    tol_arr = tol.to_numpy()
    vol_ratio = ny["vol_ratio"].to_numpy()
    dates = ny["trade_date"].to_numpy()

    tested_res_today, tested_sup_today = set(), set()
    test_dir = np.zeros(len(ny), dtype=int)

    for i in range(len(ny)):
        if np.isnan(phi[i]) or np.isnan(tol_arr[i]) or np.isnan(vol_ratio[i]) or tol_arr[i] <= 0:
            continue
        if vol_ratio[i] < vol_thresh:
            continue
        d = dates[i]
        if (phi[i] - tol_arr[i]) <= highs[i] < phi[i] and d not in tested_res_today:
            test_dir[i] = 1
            tested_res_today.add(d)
        if plo[i] < lows[i] <= (plo[i] + tol_arr[i]) and d not in tested_sup_today:
            test_dir[i] = -1
            tested_sup_today.add(d)

    ny["test_dir"] = test_dir
    return ny


def compute_mae_mfe_continuation(ny: pd.DataFrame, events: pd.DataFrame) -> pd.DataFrame:
    highs, lows, closes = ny["high"], ny["low"], ny["close"]
    idx = ny.index
    n = len(idx)
    idx_pos = {ts: i for i, ts in enumerate(idx)}
    mfe_list, mae_list = [], []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + 1 >= n:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        entry_price = closes.iloc[pos]
        end_pos = min(pos + MAE_MFE_HORIZON_MIN, n - 1)
        window_high = highs.iloc[pos + 1:end_pos + 1]
        window_low = lows.iloc[pos + 1:end_pos + 1]
        if len(window_high) == 0:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        cont_dir = row["test_dir"]
        if cont_dir == 1:
            mfe = window_high.max() - entry_price
            mae = entry_price - window_low.min()
        else:
            mfe = entry_price - window_low.min()
            mae = window_high.max() - entry_price
        mfe_list.append(mfe); mae_list.append(mae)
    events = events.copy()
    events["mfe_points"] = mfe_list
    events["mae_points"] = mae_list
    return events


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    raw_block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    marked = find_absorption_tests(raw_block, vol_thresh)
    events = marked[marked["test_dir"] != 0].copy()
    print(f"  n continuation-test events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(ny_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["test_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")

    events_mae_mfe = compute_mae_mfe_continuation(ny_full, events).dropna(subset=["mfe_points", "mae_points"])
    mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"\n  MAE/MFE ({MAE_MFE_HORIZON_MIN}min, n={len(events_mae_mfe):,}): "
          f"MFE mean={mfe_mean:.3f}, MAE mean={mae_mean:.3f}, ratio={ratio:.3f}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_prior_day_levels(ny)
    ny = compute_vol_ratio(ny)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("An independent test, on XAU/USD's own data, of the same general hypothesis behind MNQ_CAA1 --")
    print("built and parameterized fresh, not assumed to transfer. XAU/USD volume is broker-specific")
    print("(Dukascopy tick-count proxy), disclosed per Part I Sec 3, used here for exploratory purposes only.")


if __name__ == "__main__":
    main()
