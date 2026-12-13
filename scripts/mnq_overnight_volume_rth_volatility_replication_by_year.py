"""Year-by-year replication check on mnq_overnight_volume_rth_volatility
_evidence_gathering.py (RESEARCH_RULES.md v22.101+), following this program's
own established diligence pattern for a two-gate-passing magnitude
candidate. Reuses the identical frozen construction verbatim.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_volume_rth_volatility_evidence_gathering import (
    ADR_WINDOW,
    BLOCK_SIZE,
    build_daily_panel,
    build_rth_realized_vol,
)


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    daily_ovol = build_daily_panel(full, rth)
    daily_ovol["ovol_avg20"] = daily_ovol["overnight_volume"].shift(1).rolling(ADR_WINDOW).mean()
    daily_ovol["ovol_ratio"] = daily_ovol["overnight_volume"] / daily_ovol["ovol_avg20"]
    rth_rv = build_rth_realized_vol(rth)
    panel = daily_ovol.join(rth_rv.rename("rth_rv"), how="inner")

    print(f"\n{'=' * 78}\nPer-year replication check\n{'=' * 78}")
    for year in range(2020, 2026):
        block = panel[panel.index.year == year].dropna()
        if len(block) < 30:
            print(f"  {year}: too few days, skipping")
            continue
        lo_t, hi_t = block["ovol_ratio"].quantile(1 / 3), block["ovol_ratio"].quantile(2 / 3)
        low, high = block[block["ovol_ratio"] <= lo_t], block[block["ovol_ratio"] >= hi_t]
        diff = block_bootstrap_difference(high["rth_rv"].tolist(), low["rth_rv"].tolist(),
                                           block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIG" if diff.p_value < 0.05 else "n.s."
        print(f"  {year}: n={len(block):,}, diff(high-low)={diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}]")


if __name__ == "__main__":
    main()
