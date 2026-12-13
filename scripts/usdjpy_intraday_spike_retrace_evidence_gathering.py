"""FX & XAU/USD track, USD/JPY -- Discovery-phase evidence-gathering
(RESEARCH_RULES.md 0.15/0.20, budget-free, not a pre-registered hypothesis):
the genuine INTRADAY component of Kathy Lien seed #69's currency-
intervention detection playbook -- magnitude+speed-based spike detection,
followed by a quantified ~20-30-minute retrace window -- distinct from the
already-closed Hypothesis L, which explicitly GENERALIZED this same seed
into a daily-resolution proxy (its own pre-registration states this
directly: "generalized from Kathy Lien seed #69... first hypothesis in
this track using price action itself as the predictor"), never testing
the actual intraday spike-then-retrace structure the seed itself
describes.

Mechanism (0.6): a genuine abnormal intraday move (distinguishing it from
ordinary round-number order-filling noise per the seed's own framing) is
disproportionately likely to be driven by a forced, non-fundamental flow
(stop-cascade, thin-liquidity air-pocket, or an actual intervention-style
event) rather than genuine new information -- such moves are expected to
partially retrace over the following ~20-30 minutes as the forced flow
exhausts and price reverts toward its pre-spike level. Named loser:
momentum chasers who buy/sell immediately into the spike's own direction,
assuming it reflects genuine new information.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range

SYMBOL = "usdjpy"
DEV_START, DEV_END = "2008-01-01", "2021-12-31"
LOOKBACK_MINUTES = 5
FORWARD_MINUTES = 25  # midpoint of the seed's own stated ~20-30-minute window
PCTILE_THRESHOLD = 99.5


def build_spike_panel(df: pd.DataFrame, lookback: int, forward: int, threshold_pctile: float | None,
                       frozen_threshold: float | None = None) -> pd.DataFrame:
    """One row per qualifying, genuinely sequential spike: a lookback-minute
    net move whose |magnitude| exceeds the (frozen or freshly-computed)
    extreme threshold, paired with the forward return over the following
    `forward` minutes. Non-overlapping: once a spike is flagged, the
    detector does not re-arm until `forward` minutes later."""
    close = df["close"].to_numpy()
    n = len(close)
    move = np.full(n, np.nan)
    move[lookback:] = close[lookback:] - close[:-lookback]

    if frozen_threshold is not None:
        threshold = frozen_threshold
    else:
        valid = move[~np.isnan(move)]
        threshold = np.percentile(np.abs(valid), threshold_pctile)

    rows = []
    i = lookback
    while i < n - forward:
        if not np.isnan(move[i]) and abs(move[i]) >= threshold:
            fwd_ret = close[i + forward] - close[i]
            rows.append({"idx": i, "move": move[i], "fwd_ret": fwd_ret})
            i += forward  # non-overlapping: skip past the forward window
        else:
            i += 1

    return pd.DataFrame(rows), threshold


def main():
    print(f"Loading USD/JPY 1-minute bars, dev block {DEV_START} -> {DEV_END}...")
    df = load_range(SYMBOL, DEV_START, DEV_END)
    print(f"  {len(df)} 1-minute bars loaded")

    panel, threshold = build_spike_panel(df, LOOKBACK_MINUTES, FORWARD_MINUTES, PCTILE_THRESHOLD)
    print(f"\nFrozen threshold ({PCTILE_THRESHOLD}th pctile of |{LOOKBACK_MINUTES}-min move|): {threshold:.5f}")
    print(f"n = {len(panel)} qualifying, non-overlapping spikes")

    signed = -np.sign(panel["move"]) * panel["fwd_ret"]  # predicted retrace direction
    t, p = stats.ttest_1samp(signed, 0)
    print(f"\nUnconditioned retrace test (predicted POSITIVE): mean={signed.mean():+.6f} p={p:.4f} "
          f"win={100*(signed > 0).mean():.1f}%")

    # Year-by-year, checked up front per this session's established discipline
    panel["timestamp"] = df["timestamp"].iloc[panel["idx"]].reset_index(drop=True)
    panel["signed"] = signed.reset_index(drop=True) if hasattr(signed, "reset_index") else signed
    panel["year"] = pd.to_datetime(panel["timestamp"]).dt.year
    print("\nYear-by-year breakdown:")
    for yr, grp in panel.groupby("year"):
        if len(grp) < 10:
            print(f"  {yr}: n={len(grp)} -- too few")
            continue
        ty, py = stats.ttest_1samp(grp["signed"], 0)
        print(f"  {yr}: n={len(grp):4d}  mean={grp['signed'].mean():+.6f}  p={py:.4f}")

    # A tighter threshold check (more extreme = more likely genuinely forced flow)
    print("\nTighter threshold sensitivity check (99.8th percentile):")
    panel2, threshold2 = build_spike_panel(df, LOOKBACK_MINUTES, FORWARD_MINUTES, 99.8)
    signed2 = -np.sign(panel2["move"]) * panel2["fwd_ret"]
    t2, p2 = stats.ttest_1samp(signed2, 0)
    print(f"  threshold={threshold2:.5f}  n={len(panel2)}  mean={signed2.mean():+.6f}  p={p2:.4f}")


if __name__ == "__main__":
    main()
