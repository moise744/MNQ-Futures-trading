"""Trade-level MAE/MFE analysis on the MNQ expanding-wedge breakout
candidate (v22.179 MARGINAL; v22.181 6/6-year sign-consistent; v22.182
18/18-cell parameter-robust) -- per Part I Sec 15's own standing
discipline, a candidate's own trade-level excursion shape at its
CONDITIONAL occurrences is often more decisive for a scalp candidate's
own worth than its unconditional forward-return magnitude alone.
Mirrors the diligence path already applied to MNQ_CAA1 (v21.1's own
MAE/MFE reconsideration, later v22.7-10's full battery) before any
formal-registration decision.

Uses the original, frozen K=3 construction (the strongest-in-development
parameter choice, per v22.182's own robustness grid) at the 15-minute
horizon (the strongest development-block horizon). Entry = the breakout
bar's own close, in the FADE direction (against the breakout, per the
EXHAUSTION/REVERSAL account the pooled/yearly/parameter evidence all
consistently favor) -- MAE/MFE computed over the following 15 one-minute
bars using real MNQ point values.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_expanding_wedge_breakout_evidence_gathering import build_signal
from mnq_phaseB_swing_structure_break_evidence_gathering import to_rth

HOLD_BARS = 15
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
COST_POINTS = 1.5  # disclosed round-turn cost assumption, matching this program's own standard


def compute_mae_mfe(rth: pd.DataFrame, events: pd.DataFrame) -> pd.DataFrame:
    """Fade direction = NEGATIVE of the breakout's own direction (the exhaustion/reversal
    account this candidate's own evidence consistently favors). Real point-value MAE/MFE
    over the following HOLD_BARS 1-minute bars, no lookahead beyond the entry bar's own close."""
    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    closes = rth["close"].to_numpy()
    idx_pos = {ts: i for i, ts in enumerate(rth.index)}
    n = len(rth)

    rows = []
    for ts, row in events.iterrows():
        pos = idx_pos[ts]
        if pos + HOLD_BARS >= n:
            continue
        fade_dir = -row["breakout_dir"]
        entry_price = closes[pos]
        window_h = highs[pos + 1: pos + 1 + HOLD_BARS]
        window_l = lows[pos + 1: pos + 1 + HOLD_BARS]
        exit_price = closes[pos + HOLD_BARS]
        if fade_dir > 0:
            mfe = window_h.max() - entry_price
            mae = entry_price - window_l.min()
        else:
            mfe = entry_price - window_l.min()
            mae = window_h.max() - entry_price
        net_ret = (exit_price - entry_price) * fade_dir
        rows.append({"mfe": max(mfe, 0.0), "mae": max(mae, 0.0), "net_ret_gross": net_ret,
                     "net_ret_cost": net_ret - COST_POINTS})
    return pd.DataFrame(rows)


def run_block(trades: pd.DataFrame, label: str):
    print(f"\n  {label}: n={len(trades):,}")
    if len(trades) < 30:
        print("    too few trades, skipping")
        return
    mfe_mfe_ratio = trades["mfe"].mean() / trades["mae"].mean() if trades["mae"].mean() > 0 else float("nan")
    win_rate = (trades["net_ret_gross"] > 0).mean()
    print(f"    mean MFE={trades['mfe'].mean():.2f}pt  mean MAE={trades['mae'].mean():.2f}pt  "
          f"MFE/MAE={mfe_mfe_ratio:.3f}  win_rate={win_rate:.1%}")
    print(f"    mean net P&L: gross={trades['net_ret_gross'].mean():+.2f}pt  "
          f"net-of-{COST_POINTS}pt-cost={trades['net_ret_cost'].mean():+.2f}pt")
    res_gross = block_bootstrap_mean(trades["net_ret_gross"].tolist(), block_size=30, n_bootstrap=3000, seed=0)
    res_net = block_bootstrap_mean(trades["net_ret_cost"].tolist(), block_size=30, n_bootstrap=3000, seed=0)
    print(f"    gross significance: p={res_gross.p_value:.4f} [{'SIG' if res_gross.p_value < 0.05 else 'ns'}]")
    print(f"    net-of-cost significance: p={res_net.p_value:.4f} [{'SIG' if res_net.p_value < 0.05 else 'ns'}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Detecting expanding-wedge breakout events (K=3, frozen construction)...")
    signal = build_signal(rth)
    events = signal[signal["breakout_dir"] != 0]

    print(f"\n{'=' * 78}\nFADE-DIRECTION trade-level MAE/MFE, {HOLD_BARS}-minute hold, K=3\n{'=' * 78}")
    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION")]:
        block_events = events[(events.index.date >= pd.Timestamp(start).date()) & (events.index.date <= pd.Timestamp(end).date())]
        trades = compute_mae_mfe(rth, block_events)
        run_block(trades, f"{label} ({start}..{end})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)


if __name__ == "__main__":
    main()
