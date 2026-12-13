"""Year-by-year replication check on the XAU/USD conviction-bar screen --
justified by development clearing significance at all 3 horizons and
validation clearing significance at 5m with the same sign (a genuine
partial two-gate pass), matching the established precedent for checking
a close/partial pass before drawing conclusions."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_conviction_bar_evidence_gathering import build_signal, RANGE_DECILE, CLOSE_LOCATION_THRESHOLD

BLOCK_SIZE = 30
HORIZON_MIN = 5


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny, close_from_high, close_from_low = build_signal(ny)

    print(f"\n{'=' * 90}\nYear-by-year replication, {HORIZON_MIN}-minute horizon (REVERSAL direction)\n{'=' * 90}")
    log_close = np.log(ny["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close
    for year in range(2020, 2026):
        block = ny[ny.index.year == year].dropna(subset=["range_ratio"])
        if len(block) < 1000:
            print(f"  {year}: too few bars, skipping")
            continue
        thresh = block["range_ratio"].quantile(RANGE_DECILE)
        large_range = block[block["range_ratio"] >= thresh]
        cfh = close_from_high.reindex(large_range.index)
        cfl = close_from_low.reindex(large_range.index)
        bullish = large_range[cfh <= CLOSE_LOCATION_THRESHOLD]
        bearish = large_range[cfl <= CLOSE_LOCATION_THRESHOLD]
        events = pd.concat([pd.Series(1, index=bullish.index), pd.Series(-1, index=bearish.index)]).sort_index()
        events = events[~events.index.duplicated(keep="first")]
        if len(events) < 30:
            print(f"  {year}: too few events, skipping")
            continue
        fwd_events = fwd.reindex(events.index)
        signed = (fwd_events * events * -1).dropna().tolist()  # REVERSAL direction
        if len(signed) < 20:
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        lean = "REVERSAL" if res.point_estimate > 0 else "CONTINUATION"
        print(f"  {year}: n={len(signed):>5} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
