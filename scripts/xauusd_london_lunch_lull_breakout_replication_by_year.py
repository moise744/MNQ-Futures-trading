"""Year-by-year replication check on the London lunch-lull breakout screen
(scripts/xauusd_london_lunch_lull_breakout_evidence_gathering.py), triggered
by RESEARCH_RULES.md Part I Sec 10's own standing rule: the pooled result showed the
suspicious dev-insignificant/validation-significant SAME-SIGN asymmetry at
the 5-minute horizon specifically (dev mean=-0.000021 p=0.4547 reversal-
leaning; validation mean=-0.000063 p=0.0153 SIGNIFICANT, also reversal-
leaning) -- exactly the pattern this program has repeatedly required an
immediate year-by-year check for before any conclusion is drawn (v19.12,
v22.54, v22.104's weekend-gap-fill, v22.125's MNQ midday-lull breakout).

Reuses find_breakouts() verbatim; tests each individual year 2020-2025 at
the 5-minute horizon only (the cell that showed the asymmetry).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC ledger,
1/60 used).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled
from xauusd_london_lunch_lull_breakout_evidence_gathering import find_breakouts

HORIZON = 5
BLOCK_SIZE = 30


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)
    marked = find_breakouts(labeled)

    log_close = np.log(marked["close"])
    fwd = log_close.shift(-HORIZON) - log_close

    print(f"\n{'=' * 90}\nYear-by-year replication, horizon={HORIZON}m\n{'=' * 90}")
    n_sig, n_reversal = 0, 0
    for year in range(2020, 2026):
        yr_mask = (marked["local_date"].astype(str) >= f"{year}-01-01") & \
                  (marked["local_date"].astype(str) <= f"{year}-12-31") & \
                  (marked["break_dir"] != 0)
        events = marked.loc[yr_mask]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["break_dir"]).tolist()
        if len(signed) < 30:
            print(f"  {year}: n={len(signed)} (too few, skipped)")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "continuation" if res.point_estimate > 0 else "reversal"
        if res.point_estimate < 0:
            n_reversal += 1
        if res.p_value < 0.05:
            n_sig += 1
        print(f"  {year}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} "
              f"[{sig}] ({lean})")

    print(f"\n{n_reversal}/6 years lean reversal (matching the pooled validation-block sign); "
          f"{n_sig}/6 individually significant.")


if __name__ == "__main__":
    main()
