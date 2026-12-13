"""Year-by-year replication check on the XAU/USD SPX-drawdown safe-haven
screen (xauusd_spx_drawdown_safehaven_evidence_gathering.py) -- required
per RESEARCH_RULES.md Part I Sec 10's own standing rule: the pooled result hit
the exact dev-insignificant/validation-significant asymmetry flagged as
suspicious (dev not significant and wrong-signed; validation
significant, p=0.0073, at both horizons), checked against a genuine
per-year split BEFORE being reported as encouraging.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_spx_drawdown_safehaven_evidence_gathering import (
    EXTREME_DECILE, build_xau_daily_close, load_spx_zscore,
)

HORIZON = 5
BLOCK_SIZE = 5


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    xau_close = build_xau_daily_close(ny)
    spx_z = load_spx_zscore()
    spx_aligned = spx_z.reindex(xau_close.index, method="ffill")
    log_xau = np.log(xau_close)
    fwd = log_xau.shift(-HORIZON) - log_xau

    print(f"\n{'=' * 78}\nYear-by-year replication, 5-day horizon\n{'=' * 78}")
    for year in range(2020, 2026):
        yr_mask = spx_aligned.index.year == year
        valid = spx_aligned.loc[yr_mask].dropna()
        if len(valid) < 30:
            print(f"  {year}: too few observations, skipped")
            continue
        thresh = valid.quantile(EXTREME_DECILE)
        events = valid[valid <= thresh]
        sub_fwd = fwd.reindex(events.index).dropna()
        if len(sub_fwd) < 10:
            print(f"  {year}: n={len(sub_fwd)} (too few, skipped)")
            continue
        res = block_bootstrap_mean(sub_fwd.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "safe-haven" if res.point_estimate > 0 else "correlated-liquidation"
        print(f"  {year}: n={len(sub_fwd)}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
