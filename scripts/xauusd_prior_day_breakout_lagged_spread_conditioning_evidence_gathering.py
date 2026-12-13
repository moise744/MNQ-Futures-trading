"""XAU/USD track (RESEARCH_RULES.md v22.196+) -- a direct fix attempt for the
structural cost problem just found in the wide-spread breakout lead
(v22.192-193/196, REJECTED as tradable): that screen conditioned on the
spread AT the breakout bar itself, which is mechanically why the entry
cost was tied to the very condition that defined the signal. This
screen instead conditions on the spread-z measured 5 BARS BEFORE the
breakout (a genuinely causal, pre-entry read of "elevated market-maker
uncertainty" that does NOT mechanically force an elevated cost at the
actual entry bar, since spreads can and do narrow again within a few
minutes -- verified empirically below, not assumed).

Not a rescue of the underlying mechanism (Part I Sec 12) -- the
GROSS statistical lead (v22.192-193) is unaffected and unchanged; this
tests a genuinely different, independently-motivated operationalization
of "elevated dealer uncertainty ahead of a breakout" that was always the
more literal reading of the WIDE-SPREAD/GENUINE-MOVE mechanism's own
predictive framing (a LEADING indicator, not a contemporaneous one).

Mechanism: identical WIDE-SPREAD/GENUINE-MOVE vs. NARROW-SPREAD/THIN
-BREAKOUT framing as v22.192, now explicitly built as a genuinely
leading (pre-entry) signal rather than a contemporaneous one.

Construction: reuses the identical prior-day-level breakout event
definition (v22.54) and causal spread z-score (v22.156) verbatim.
Conditioning variable = spread_z 5 bars before the breakout bar (a
pre-entry read); cost = the corpus's own real spread AT the actual
entry bar (unconditioned by the lagged predictor, so no longer
definitionally elevated).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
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

LAG_BARS = 5
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(ny: pd.DataFrame, spread_at_entry: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = ny[(ny["trade_date"] >= pd.Timestamp(start).date()) & (ny["trade_date"] <= pd.Timestamp(end).date())]
    marked = find_breakouts(block)
    events = marked[(marked["break_dir"] != 0) & np.isfinite(marked["spread_z_lag"])].copy()

    threshold_hi = events["spread_z_lag"].quantile(2 / 3)
    wide = events[events["spread_z_lag"] >= threshold_hi]
    print(f"  n wide-lagged-spread breakout events: {len(wide):,}")
    if len(wide) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(ny["close"])
    fwd5 = log_close.shift(-5) - log_close
    sub_fwd = fwd5.reindex(wide.index).dropna()
    e = wide.loc[sub_fwd.index]

    entry_price = ny.loc[sub_fwd.index, "close"]
    gross_points = sub_fwd * entry_price * e["break_dir"]
    cost = spread_at_entry.reindex(sub_fwd.index)
    net_points = gross_points - cost

    print(f"  mean gross={gross_points.mean():+.4f} pts, mean spread-at-entry={cost.mean():.4f} pts "
          f"(NOT the conditioning variable -- verify not systematically elevated), mean net={net_points.mean():+.4f} pts")
    res_gross = block_bootstrap_mean(gross_points.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    res_net = block_bootstrap_mean(net_points.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    print(f"  gross: p={res_gross.p_value:.4f} [{'SIG' if res_gross.p_value < 0.05 else 'ns'}]")
    print(f"  net-of-real-spread: p={res_net.p_value:.4f} [{'SIG' if res_net.p_value < 0.05 else 'ns'}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_prior_day_levels(ny)

    spread_signal = build_spread_signal(full)
    spread_z_full = spread_signal["spread_z"].reindex(ny.index)
    ny["spread_z_lag"] = spread_z_full.shift(LAG_BARS)  # a genuinely PRIOR read, causal
    spread_at_entry = full.set_index("timestamp")["spread"].reindex(ny.index)

    print(f"\nSanity check -- overall mean spread-at-entry (unconditioned): {spread_at_entry.mean():.4f} pts")

    run_block(ny, spread_at_entry, DEV_START, DEV_END, f"DEVELOPMENT ({DEV_START}..{DEV_END})")
    run_block(ny, spread_at_entry, VAL_START, VAL_END, f"VALIDATION ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A genuinely leading (pre-entry) spread-conditioning fix for the endogenous-cost problem")
    print("found in v22.196 -- the SAME gross statistical mechanism, reformulated causally.")


if __name__ == "__main__":
    main()
