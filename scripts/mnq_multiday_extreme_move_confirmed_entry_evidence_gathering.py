"""Follow-up SIGNAL/ENTRY refinement of the multi-day extreme-move
reversal candidate (v22.128-129): the raw MECHANISM showed a real,
significant development-block effect (Part II Sec II.2's own EDGE/
MECHANISM layer) but was not practically tradable as originally
specified because entering immediately at the extreme event's own day
exposed the trade to the full, still-ongoing adverse continuation
before any reversal began (MAE nearly as large as MFE, essentially
parity in validation).

This tests a genuinely distinct ENTRY refinement on the SAME underlying
mechanism (Part II Sec II.2's three-layer separation: the edge itself
is not re-tested or modified here, only WHEN to act on it): instead of
entering on the extreme move's own day, wait for CONFIRMATION -- the
first subsequent day whose own close moves in the OPPOSITE direction
from the extreme move (i.e., the reversal has visibly begun) -- before
entering. This should mechanically reduce adverse excursion (not
trying to pick the exact turning point) at the cost of missing some of
the eventual move and trading less often (not every extreme event gets
a confirmation day within a reasonable window).

Construction: reuses the identical extreme-event population from
v22.128 (verified matching); for each event, look forward up to 5
trading days for the first day whose own close-to-close return opposes
the extreme move's own direction; if found, that day's own close is the
entry; forward return and MAE/MFE measured from there through 5 trading
days after entry (not after the original event).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_mae_mfe import build_daily_hilo
from mnq_multiday_extreme_move_reversal_evidence_gathering import EXTREME_DECILE, build_daily_closes, build_signal

CONFIRMATION_WINDOW_DAYS = 5
HOLD_DAYS = 5
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(signal: pd.DataFrame, daily_hilo: pd.DataFrame, daily_close: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block_mask = (signal.index >= pd.Timestamp(start)) & (signal.index <= pd.Timestamp(end))
    valid = signal.loc[block_mask].dropna(subset=["z"])
    lo = valid["z"].quantile(EXTREME_DECILE)
    hi = valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    print(f"  n original extreme events: {len(events):,}")

    idx_pos = {ts: i for i, ts in enumerate(daily_close.index)}
    n = len(daily_close)
    daily_ret = daily_close.pct_change()

    confirmed_pnl, confirmed_mae, confirmed_mfe = [], [], []
    n_confirmed = 0
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None:
            continue
        fade_dir = -row["direction"]
        entry_pos = None
        for lookahead in range(1, CONFIRMATION_WINDOW_DAYS + 1):
            cand_pos = pos + lookahead
            if cand_pos >= n:
                break
            day_ret = daily_ret.iloc[cand_pos]
            if np.sign(day_ret) == fade_dir:
                entry_pos = cand_pos
                break
        if entry_pos is None or entry_pos + HOLD_DAYS >= len(daily_hilo):
            continue
        n_confirmed += 1
        entry_price = daily_hilo["close"].iloc[entry_pos]
        window = daily_hilo.iloc[entry_pos + 1:entry_pos + 1 + HOLD_DAYS]
        if len(window) == 0:
            continue
        if fade_dir == 1:
            mfe = window["high"].max() - entry_price
            mae = entry_price - window["low"].min()
        else:
            mfe = entry_price - window["low"].min()
            mae = window["high"].max() - entry_price
        exit_price = window["close"].iloc[-1]
        net_pnl = (exit_price - entry_price) * fade_dir
        confirmed_pnl.append(net_pnl)
        confirmed_mae.append(max(mae, 0.0))
        confirmed_mfe.append(max(mfe, 0.0))

    pnl_arr, mae_arr, mfe_arr = np.array(confirmed_pnl), np.array(confirmed_mae), np.array(confirmed_mfe)
    print(f"  n with a confirmation day found within {CONFIRMATION_WINDOW_DAYS}d: {n_confirmed:,} "
          f"({100*n_confirmed/len(events):.1f}% of original events)")
    if len(pnl_arr) < 10:
        print("  too few confirmed trades, skipping stats")
        return
    ratio = mfe_arr.mean() / mae_arr.mean() if mae_arr.mean() > 0 else float("nan")
    res = block_bootstrap_mean(pnl_arr.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
    win_rate = (pnl_arr > 0).mean()
    print(f"  mean MAE={mae_arr.mean():.1f}pt, mean MFE={mfe_arr.mean():.1f}pt, MFE/MAE ratio={ratio:.3f}")
    print(f"  mean net P&L={pnl_arr.mean():+.1f}pt (p={res.p_value:.4f}), win_rate={win_rate:.1%}, "
          f"max MAE={mae_arr.max():.1f}pt")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    daily_hilo = build_daily_hilo(rth)
    signal = build_signal(daily_close)

    run_block(signal, daily_hilo, daily_close, DEV_START, DEV_END, "DEVELOPMENT")
    run_block(signal, daily_hilo, daily_close, VAL_START, VAL_END, "VALIDATION")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests a CONFIRMATION-based entry refinement of the multi-day extreme-move reversal mechanism")
    print("-- same edge, later/safer entry, per Part II Sec II.2's own EDGE vs SIGNAL/ENTRY separation.")


if __name__ == "__main__":
    main()
