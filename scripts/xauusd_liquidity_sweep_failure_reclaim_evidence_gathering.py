"""XAU/USD track (RESEARCH_RULES.md v22.52+) -- resuming this track's own
INDEPENDENT research order (Part I Sec 25) from scratch, per the owner's
own explicit choice after MNQ-only ideas were confirmed genuinely
exhausted (the book's own testable content fully closed, v22.40; the
non-book independent-edge search chapter synthesized and thinning,
v22.48-v22.52). This is NOT a replication of any MNQ construction onto
XAU/USD (the one attempt at that, v22.38, failed to transfer) -- this is
a fresh mechanism, built and parameterized entirely on XAU/USD's own
data, following this track's own research order (Part I Sec 25: "failed
breakouts, support/resistance" is the next unexplored family after the
five already-run Phase A/session screens).

MECHANISM, named loser (Part II Sec II.6): a liquidity sweep beyond a
well-known level (the prior NY-session day's own high/low, a natural
reference point many participants would watch) plausibly triggers a
cluster of stop-loss and breakout-chasing orders that provide the very
liquidity for a reversal once the initial aggressive push exhausts --
breakout-chasers entering at or just after the sweep are the
structurally wrong-footed counterparty once price reclaims the level and
continues the other way. This is the same general MARKET STATE -> EVENT
-> MICROSTRUCTURE REACTION structure already used successfully on MNQ
(the "liquidity sweep -> failure -> reclaim" family, Part I Sec 16), but
built here entirely fresh for gold -- MNQ's own version of this exact
mechanism (v21.3, prior-day level) was itself a clean NULL, so no result
is assumed in either direction.

Construction: "prior day" = the immediately preceding NY-session trading
day (reusing the already-verified NY-session infrastructure from
v22.38). A sweep = the first bar per day whose own high/low penetrates
beyond the prior day's own high/low. A reclaim = within a 15-minute
window, the first bar closing back on the origin side of the level.
Entry = fade at the reclaim bar's own close, betting on continued
reversal back into the prior range. Real point-value MAE/MFE computed
from the start (Part I Sec 15), same standard as this program's own MNQ
work.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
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
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

RECLAIM_WINDOW_MIN = 15
MAE_MFE_HORIZON_MIN = 15
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_prior_day_levels(ny: pd.DataFrame) -> pd.DataFrame:
    daily_hi = ny.groupby("trade_date")["high"].max()
    daily_lo = ny.groupby("trade_date")["low"].min()
    dates_sorted = sorted(daily_hi.index)
    prior_hi_map, prior_lo_map = {}, {}
    for i in range(1, len(dates_sorted)):
        prior_hi_map[dates_sorted[i]] = daily_hi[dates_sorted[i - 1]]
        prior_lo_map[dates_sorted[i]] = daily_lo[dates_sorted[i - 1]]
    ny = ny.copy()
    ny["prior_day_high"] = ny["trade_date"].map(prior_hi_map)
    ny["prior_day_low"] = ny["trade_date"].map(prior_lo_map)
    return ny


def find_sweeps_and_reclaims(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    highs, lows, closes = ny["high"].to_numpy(), ny["low"].to_numpy(), ny["close"].to_numpy()
    phi, plo = ny["prior_day_high"].to_numpy(), ny["prior_day_low"].to_numpy()
    dates = ny["trade_date"].to_numpy()
    idx = ny.index

    swept_res_today, swept_sup_today = set(), set()
    pending_res, pending_sup = None, None  # (sweep_idx,)
    direction = np.zeros(len(ny), dtype=int)

    for i in range(len(ny)):
        if np.isnan(phi[i]):
            continue
        d = dates[i]
        # Detect a fresh sweep (only the first per day per side).
        if highs[i] > phi[i] and d not in swept_res_today:
            swept_res_today.add(d)
            pending_res = i
        if lows[i] < plo[i] and d not in swept_sup_today:
            swept_sup_today.add(d)
            pending_sup = i

        # Check for reclaim within the window.
        if pending_res is not None and i > pending_res and (idx[i] - idx[pending_res]).total_seconds() / 60 <= RECLAIM_WINDOW_MIN:
            if closes[i] < phi[pending_res]:
                direction[i] = -1  # faded back down through resistance -> short
                pending_res = None
        elif pending_res is not None and (idx[i] - idx[pending_res]).total_seconds() / 60 > RECLAIM_WINDOW_MIN:
            pending_res = None

        if pending_sup is not None and i > pending_sup and (idx[i] - idx[pending_sup]).total_seconds() / 60 <= RECLAIM_WINDOW_MIN:
            if closes[i] > plo[pending_sup]:
                direction[i] = 1  # reclaimed back up through support -> long
                pending_sup = None
        elif pending_sup is not None and (idx[i] - idx[pending_sup]).total_seconds() / 60 > RECLAIM_WINDOW_MIN:
            pending_sup = None

    ny["reclaim_dir"] = direction
    return ny


def compute_mae_mfe(ny: pd.DataFrame, events: pd.DataFrame) -> pd.DataFrame:
    highs, lows, closes = ny["high"], ny["low"], ny["close"]
    idx_pos = {ts: i for i, ts in enumerate(ny.index)}
    n = len(ny)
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
        if row["reclaim_dir"] == 1:
            mfe_list.append(window_high.max() - entry_price)
            mae_list.append(entry_price - window_low.min())
        else:
            mfe_list.append(entry_price - window_low.min())
            mae_list.append(window_high.max() - entry_price)
    events = events.copy()
    events["mfe_points"] = mfe_list
    events["mae_points"] = mae_list
    return events


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())]
    marked = find_sweeps_and_reclaims(block)
    events = marked[marked["reclaim_dir"] != 0].copy()
    print(f"  n sweep-failure-reclaim events: {len(events):,} "
          f"({(events['reclaim_dir']==1).sum():,} long, {(events['reclaim_dir']==-1).sum():,} short)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(ny_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["reclaim_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")

    events_mae_mfe = compute_mae_mfe(ny_full, events).dropna(subset=["mfe_points", "mae_points"])
    mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"\n  MAE/MFE ({MAE_MFE_HORIZON_MIN}min, n={len(events_mae_mfe):,}): "
          f"MFE mean={mfe_mean:.3f}, MAE mean={mae_mean:.3f}, ratio={ratio:.3f}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_prior_day_levels(ny)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("A genuinely fresh XAU/USD-native construction (liquidity sweep at the prior NY-session day's")
    print("own high/low, failure, reclaim) -- following this track's own independent research order, not")
    print("a replication of any MNQ construction.")


if __name__ == "__main__":
    main()
