"""Phase 10 -- Hypothesis EEEE (1-minute fast-move ATR-scaled exhaustion
reversal): budget-free year-by-year breakdown on the already-computed
dev-block signal. NOT a new hypothesis test and NOT logged against the
MNQ variant budget -- checks whether EEEE's own underpowered pooled
result (mean=+0.1475pt, p=0.2980, n=5,121) concentrates in 2022 the
same way WWW/XXX/YYY did, matching the precedent already established
in phase10_hypothesis_xxx_cpcv.py / phase10_hypothesis_yyy_cpcv.py.
"""
from __future__ import annotations

import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_eeee_fast_move_atr_exhaustion import DEV_END, DEV_START, build_signals
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars


def main():
    print(f"Loading dev-block ({DEV_START} -> {DEV_END}) RTH-only 1-minute bars...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    print("Rebuilding EEEE's own already-frozen dev-block signal (unchanged construction)...")
    signals = build_signals(dev_rth)
    signals["year"] = pd.to_datetime(signals["trading_date"]).dt.year
    print(f"n={len(signals)} sequential trades (matches EEEE's own already-reported dev-block count)\n")

    print("=" * 70)
    print("YEAR-BY-YEAR BREAKDOWN (dev block 2020-2023)")
    print("=" * 70)
    for yr, grp in signals.groupby("year"):
        res = block_bootstrap_mean(grp["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(grp):>5}  mean={res.point_estimate:+.4f}pt  p={res.p_value:.4f}")


if __name__ == "__main__":
    main()
