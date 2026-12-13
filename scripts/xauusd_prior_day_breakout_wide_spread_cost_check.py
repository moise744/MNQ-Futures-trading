"""Realistic-cost check on the wide-spread prior-day-breakout subgroup
(v22.192-193, MARGINAL) -- net of the corpus's own REAL bid/ask spread
at entry (not a disclosed flat assumption), per Part II Sec II.3's own
XAU/USD cost-realism standard already applied to XAUUSD_ARLB1.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import (
    build_ny_session,
    build_prior_day_levels,
)
from xauusd_prior_day_breakout_evidence_gathering import find_breakouts
from xauusd_spread_spike_direction_evidence_gathering import build_signal as build_spread_signal

HORIZON_MIN = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(ny: pd.DataFrame, spread_at_entry: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny[(ny["trade_date"] >= pd.Timestamp(start).date()) & (ny["trade_date"] <= pd.Timestamp(end).date())]
    marked = find_breakouts(block)
    events = marked[(marked["break_dir"] != 0) & np.isfinite(marked["spread_z"])].copy()
    threshold_hi = events["spread_z"].quantile(2 / 3)
    wide = events[events["spread_z"] >= threshold_hi]

    log_close = np.log(ny["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close
    sub_fwd = fwd.reindex(wide.index).dropna()
    e = wide.loc[sub_fwd.index]

    # Convert log-return to XAU/USD price units using the entry price, then subtract the real
    # spread AT ENTRY (one round-turn crossing) -- matching the ARLB1 cost-realism convention.
    entry_price = ny.loc[sub_fwd.index, "close"]
    gross_points = sub_fwd * entry_price * e["break_dir"]
    cost_points = spread_at_entry.reindex(sub_fwd.index)
    net_points = gross_points - cost_points

    n = len(gross_points)
    print(f"  n={n:,}")
    print(f"  mean gross={gross_points.mean():+.4f}, mean spread cost={cost_points.mean():.4f}, "
          f"mean net={net_points.mean():+.4f}")
    res_gross = block_bootstrap_mean(gross_points.tolist(), block_size=30, n_bootstrap=3000, seed=0)
    res_net = block_bootstrap_mean(net_points.tolist(), block_size=30, n_bootstrap=3000, seed=0)
    print(f"  gross: p={res_gross.p_value:.4f} [{'SIG' if res_gross.p_value < 0.05 else 'ns'}]")
    print(f"  net-of-real-spread: p={res_net.p_value:.4f} [{'SIG' if res_net.p_value < 0.05 else 'ns'}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_prior_day_levels(ny)
    spread_signal = build_spread_signal(full)
    ny["spread_z"] = spread_signal["spread_z"].reindex(ny.index)
    spread_at_entry = ny["spread"] if "spread" in ny.columns else full.set_index("timestamp")["spread"].reindex(ny.index)

    run_block(ny, spread_at_entry, DEV_START, DEV_END, f"DEVELOPMENT ({DEV_START}..{DEV_END})")
    run_block(ny, spread_at_entry, VAL_START, VAL_END, f"VALIDATION ({VAL_START}..{VAL_END})")


if __name__ == "__main__":
    main()
