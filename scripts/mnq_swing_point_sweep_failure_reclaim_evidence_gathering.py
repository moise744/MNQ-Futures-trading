"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.12) --
the swing-point-based sweep-failure-reclaim variant, the LAST remaining
untested item from the original (pre-book) ACTIVE list (Part I Sec 25).

Genuinely distinct from both prior sweep-failure-reclaim screens: v21.3
used the prior RTH day's own high/low (NULL); v21.6 used the overnight
session's own high/low (MARGINAL). This screen instead uses a
FRACTAL-CONFIRMED LOCAL SWING POINT (reusing the K=3 swing-detection
logic verbatim from the Phase B screen 1 candidate, v19.6/v19.7/v19.8,
`scripts/mnq_phaseB_swing_structure_break_evidence_gathering.py`, Part
II Sec II.8 reuse discipline) as the reference level -- a locally
adaptive, re-arming level that updates whenever a new swing confirms,
rather than a fixed once-per-day level.

Also genuinely distinct from v19.6/v19.7/v19.8 itself: that screen
tested a CLOSE-based structural break (does the close move beyond the
confirmed swing level) and its own forward-return-only reaction; this
screen tests an INTRABAR SWEEP (does the high/low penetrate beyond the
level, matching v21.3/v21.6's own sweep convention) followed by a
RECLAIM within a short window, with a fade entry and real point-value
MAE/MFE built in from the start (Sec 15) -- v19.6's own already-reported
result (MARGINAL after its own year-by-year downgrade) is unaffected and
not re-tested here.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP ->
SCALP -> EXIT: MARKET STATE = a fractal-confirmed local swing high/low
exists (K=3, confirmed with the same no-lookahead lag as v19.6). EVENT =
price SWEEPS beyond the confirmed swing level intrabar. MICROSTRUCTURE
REACTION = does the sweep FAIL (a reclaim within 15 minutes) or hold?
ENTRY = at the reclaim confirmation bar's own close, fading back toward
the swing level's own origin side. STOP = beyond the sweep's own
extreme. SCALP = real point-value MAE/MFE.

Mechanism, named loser (Part II Sec II.6): a fractal-confirmed local
swing point is a level algorithmic and discretionary traders alike
commonly reference for stop placement (just beyond the most recent swing
high/low) -- a sweep beyond it plausibly triggers a cluster of
stop-loss/breakout-chasing orders providing the liquidity for a reversal
once the initial push exhausts, the same stop-hunt-reversal story as
v21.3/v21.6, now applied to a more locally-relevant, faster-updating
level than either fixed daily/overnight boundary.

Budget-free Discovery-phase screen (Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger:
1/60 used by the already-logged MNQ_CAA1 trial; this screen adds none).
Split-sample discipline (Part I Sec 10): dev 2020-2022, validation
2023-2025. Data scope: pure OHLC (Part I Sec 3), RTH only.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_phaseB_swing_structure_break_evidence_gathering import SWING_K, to_rth

RECLAIM_WINDOW_MIN = 15
FORWARD_HORIZONS_MIN = [5, 10, 15]
MAE_MFE_HORIZON_MIN = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_swing_levels(df: pd.DataFrame, swing_k: int = SWING_K) -> pd.DataFrame:
    """Verbatim reuse of the fractal swing-confirmation logic from
    mnq_phaseB_swing_structure_break_evidence_gathering.build_signal, stopping short of that
    script's own close-based break_dir (this screen instead detects an intrabar SWEEP, below)."""
    df = df.copy()
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    n = len(df)

    is_swing_high = np.zeros(n, dtype=bool)
    is_swing_low = np.zeros(n, dtype=bool)
    for i in range(swing_k, n - swing_k):
        window_h = highs[i - swing_k:i + swing_k + 1]
        if highs[i] == window_h.max() and (highs[i] > highs[i - swing_k:i]).all() and (highs[i] > highs[i + 1:i + swing_k + 1]).all():
            is_swing_high[i] = True
        window_l = lows[i - swing_k:i + swing_k + 1]
        if lows[i] == window_l.min() and (lows[i] < lows[i - swing_k:i]).all() and (lows[i] < lows[i + 1:i + swing_k + 1]).all():
            is_swing_low[i] = True

    last_confirmed_swing_high = np.full(n, np.nan)
    last_confirmed_swing_low = np.full(n, np.nan)
    cur_high, cur_low = np.nan, np.nan
    for i in range(n):
        confirm_idx = i - swing_k
        if confirm_idx >= 0:
            if is_swing_high[confirm_idx]:
                cur_high = highs[confirm_idx]
            if is_swing_low[confirm_idx]:
                cur_low = lows[confirm_idx]
        last_confirmed_swing_high[i] = cur_high
        last_confirmed_swing_low[i] = cur_low

    df["swing_high"] = last_confirmed_swing_high
    df["swing_low"] = last_confirmed_swing_low
    return df


def find_sweeps_and_reclaims(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    closes = df["close"].to_numpy()
    sh = df["swing_high"].to_numpy()
    sl = df["swing_low"].to_numpy()
    n = len(df)

    # A sweep re-arms whenever the tracked confirmed swing level itself changes (mirrors v19.6's
    # own group-based re-arming logic), so the same level cannot generate a second sweep event
    # while still current.
    group_high = (df["swing_high"] != df["swing_high"].shift(1)).cumsum().to_numpy()
    group_low = (df["swing_low"] != df["swing_low"].shift(1)).cumsum().to_numpy()

    is_sweep_up = np.zeros(n, dtype=bool)
    is_sweep_down = np.zeros(n, dtype=bool)
    swept_groups_high, swept_groups_low = set(), set()
    for i in range(n):
        if not np.isnan(sh[i]) and highs[i] > sh[i] and group_high[i] not in swept_groups_high:
            is_sweep_up[i] = True
            swept_groups_high.add(group_high[i])
        if not np.isnan(sl[i]) and lows[i] < sl[i] and group_low[i] not in swept_groups_low:
            is_sweep_down[i] = True
            swept_groups_low.add(group_low[i])

    reclaim_dir = np.zeros(n, dtype=int)  # +1 = reclaim of an up-sweep (fade SHORT), -1 = down-sweep (fade LONG)
    for i in np.where(is_sweep_up)[0]:
        end = min(i + RECLAIM_WINDOW_MIN, n - 1)
        for j in range(i + 1, end + 1):
            if closes[j] < sh[i]:
                reclaim_dir[j] = 1
                break
    for i in np.where(is_sweep_down)[0]:
        end = min(i + RECLAIM_WINDOW_MIN, n - 1)
        for j in range(i + 1, end + 1):
            if closes[j] > sl[i]:
                reclaim_dir[j] = -1
                break

    df["is_sweep_up"] = is_sweep_up
    df["is_sweep_down"] = is_sweep_down
    df["reclaim_dir"] = reclaim_dir
    return df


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
    print(f"\n  MAE/MFE ({MAE_MFE_HORIZON_MIN}min, n={len(events_mae_mfe):,}): "
          f"MFE mean={mfe_mean:.3f}, MAE mean={mae_mean:.3f}, ratio={ratio:.3f}")
    favorable = ((events_mae_mfe["mfe_points"] >= 2.0) & (events_mae_mfe["mae_points"] < 1.0)).mean()
    print(f"    Illustrative check: MFE>=2pts AND MAE<1pt within {MAE_MFE_HORIZON_MIN}min: {favorable:.1%}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    rth = build_swing_levels(rth)
    rth = find_sweeps_and_reclaims(rth)
    n_sweep_up, n_sweep_down = rth["is_sweep_up"].sum(), rth["is_sweep_down"].sum()
    n_reclaim = (rth["reclaim_dir"] != 0).sum()
    print(f"Sweep-up: {n_sweep_up:,}  Sweep-down: {n_sweep_down:,}  "
          f"Reclaims: {n_reclaim:,} ({n_reclaim / max(n_sweep_up + n_sweep_down, 1) * 100:.1f}% of sweeps)")

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Last untested item from the original pre-book ACTIVE list (Sec 25) -- swing-point-based")
    print("sweep-failure-reclaim, genuinely distinct reference level from v21.3 (prior-day, NULL) and")
    print("v21.6 (overnight, MARGINAL). Split-sample discipline (Part I Sec 10) applies.")


if __name__ == "__main__":
    main()
