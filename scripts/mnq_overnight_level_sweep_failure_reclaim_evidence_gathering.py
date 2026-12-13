"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.2+) --
the fourth ACTIVE-list mechanism-inventory candidate under the v21.0
reframing (Part I Sec 25): **failed breakout at overnight high/low** --
the same liquidity-sweep-failure-reclaim construction already tested on
the prior-day RTH high/low (RESEARCH_RULES.md v21.3, NULL), applied to a
genuinely distinct reference level: the OVERNIGHT SESSION's own high/low
(prior RTH close 16:00 ET through today's RTH open 09:30 ET), which
requires the full near-continuous CME Globex session data, not just RTH
bars.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP ->
SCALP -> EXIT (RESEARCH_RULES.md Sec 16): MARKET STATE = today's own overnight
session high/low, known before RTH opens. EVENT = an RTH bar sweeps
beyond that overnight level intrabar. MICROSTRUCTURE REACTION = does the
sweep fail (a reclaim within a short window) or hold/extend? ENTRY = fade
at the reclaim confirmation bar's own close. STOP = beyond the sweep's
own extreme. SCALP = real point-value MAE/MFE, built in from the start
per Sec 15.

Mechanism, named loser (Part II Sec II.6): the overnight session's own
high/low is a level watched specifically by RTH participants assessing
where the "value" established overnight sits relative to the day session
-- a sweep of it during RTH, especially early in the session, plausibly
triggers breakout-chasing and stop-loss orders that (per the same
stop-hunt-reversal story as the prior-day-level version) provide the
liquidity for a reversal once the initial push exhausts.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
0/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. Data scope: pure OHLC (Part I Sec 3), overnight
session used only to DEFINE the level (context, per Part I Sec 19's own
explicit allowance), entries/exits remain RTH-only per Sec 2's own hard
no-overnight-exposure requirement.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
RECLAIM_WINDOW_MIN = 15
FORWARD_HORIZONS_MIN = [5, 10, 15]
MAE_MFE_HORIZON_MIN = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_overnight_levels(full: pd.DataFrame) -> pd.Series:
    """For each RTH trading date, the high/low of the overnight session immediately preceding it
    (prior RTH close 16:00 ET through this RTH day's own open 09:30 ET). Uses the FULL (non-RTH-
    filtered) corpus, which the MNQ OHLCV data already provides (near-continuous CME Globex
    coverage)."""
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full["date"] = full.index.date
    full["time"] = full.index.time

    full = full.sort_index()  # ensure monotonic for efficient .loc slicing
    trading_dates = sorted(set(full.loc[(full["time"] >= pd.Timestamp(RTH_START).time()) & (full["time"] <= pd.Timestamp(RTH_END).time()), "date"]))
    overnight_hi, overnight_lo = {}, {}
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, pd.Timestamp(RTH_END).time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp(RTH_START).time()).tz_localize("America/New_York")
        # Efficient binary-search-based slicing on the sorted DatetimeIndex, not a full-corpus scan.
        window = full.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        if len(window) == 0:
            continue
        overnight_hi[today] = window["high"].max()
        overnight_lo[today] = window["low"].min()
    return overnight_hi, overnight_lo


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def find_sweeps_and_reclaims(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    dates = rth["trade_date"].to_numpy()
    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    closes = rth["close"].to_numpy()
    on_hi = rth["overnight_high"].to_numpy()
    on_lo = rth["overnight_low"].to_numpy()
    n = len(rth)

    is_sweep_up = np.zeros(n, dtype=bool)
    is_sweep_down = np.zeros(n, dtype=bool)
    swept_up_today, swept_down_today = set(), set()
    for i in range(n):
        d = dates[i]
        if np.isnan(on_hi[i]):
            continue
        if highs[i] > on_hi[i] and d not in swept_up_today:
            is_sweep_up[i] = True
            swept_up_today.add(d)
        if lows[i] < on_lo[i] and d not in swept_down_today:
            is_sweep_down[i] = True
            swept_down_today.add(d)

    reclaim_dir = np.zeros(n, dtype=int)
    for i in np.where(is_sweep_up)[0]:
        end = min(i + RECLAIM_WINDOW_MIN, n - 1)
        for j in range(i + 1, end + 1):
            if closes[j] < on_hi[i]:
                reclaim_dir[j] = 1  # reclaim of an up-sweep -> short
                break
    for i in np.where(is_sweep_down)[0]:
        end = min(i + RECLAIM_WINDOW_MIN, n - 1)
        for j in range(i + 1, end + 1):
            if closes[j] > on_lo[i]:
                reclaim_dir[j] = -1  # reclaim of a down-sweep -> long
                break

    rth["is_sweep_up"] = is_sweep_up
    rth["is_sweep_down"] = is_sweep_down
    rth["reclaim_dir"] = reclaim_dir
    return rth


def compute_mae_mfe(rth: pd.DataFrame, events: pd.DataFrame) -> pd.DataFrame:
    highs, lows, closes = rth["high"], rth["low"], rth["close"]
    idx = rth.index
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
        direction = row["reclaim_dir"]
        if direction == -1:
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


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    events = block[block["reclaim_dir"] != 0].copy()
    print(f"  n reclaim events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * (-e["reclaim_dir"])
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")

    events_mae_mfe = compute_mae_mfe(rth_full, events).dropna(subset=["mfe_points", "mae_points"])
    mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"\n  MAE/MFE ({MAE_MFE_HORIZON_MIN}min horizon, n={len(events_mae_mfe):,}):")
    print(f"    MFE: mean={mfe_mean:.3f} median={events_mae_mfe['mfe_points'].median():.3f}")
    print(f"    MAE: mean={mae_mean:.3f} median={events_mae_mfe['mae_points'].median():.3f}")
    print(f"    MFE/MAE ratio (mean/mean): {ratio:.3f}")
    favorable = ((events_mae_mfe["mfe_points"] >= 2.0) & (events_mae_mfe["mae_points"] < 1.0)).mean()
    print(f"    Illustrative check: MFE>=2pts AND MAE<1pt within {MAE_MFE_HORIZON_MIN}min: {favorable:.1%} of trades")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (full session, cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    print(f"Full corpus: {len(full):,} bars, {full.index.min()} .. {full.index.max()}")

    print("Computing overnight-session high/low per RTH day...")
    overnight_hi, overnight_lo = compute_overnight_levels(full)
    print(f"  {len(overnight_hi):,} trading days with a valid overnight range")

    rth = to_rth(full)
    rth["date_key"] = rth.index.date
    rth["overnight_high"] = rth["date_key"].map(overnight_hi)
    rth["overnight_low"] = rth["date_key"].map(overnight_lo)
    print(f"RTH bars: {len(rth):,}")

    rth = find_sweeps_and_reclaims(rth)
    n_sweep_up, n_sweep_down = rth["is_sweep_up"].sum(), rth["is_sweep_down"].sum()
    n_reclaim = (rth["reclaim_dir"] != 0).sum()
    print(f"Sweep-up: {n_sweep_up:,}  Sweep-down: {n_sweep_down:,}  "
          f"Reclaims: {n_reclaim:,} ({n_reclaim / max(n_sweep_up + n_sweep_down, 1) * 100:.1f}% of sweeps)")

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Fourth ACTIVE-list mechanism under v21.2 -- overnight-level sweep/failure/reclaim, genuinely")
    print("distinct reference level from the prior-day-RTH-level version (v21.3, NULL). Split-sample")
    print("discipline (Part I Sec 10) applies.")


if __name__ == "__main__":
    main()
