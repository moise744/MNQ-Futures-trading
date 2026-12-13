"""XAU/USD track (RESEARCH_RULES.md v22.120+) -- the "Three White Soldiers"/
"Three Black Crows" strong-close-streak construction just tested on MNQ
(v22.120, MARGINAL), applied fresh to XAU/USD, built independently per
Part I Sec 2/22's own cross-asset-independence requirement -- NOT
assumed to transfer.

Same construction: 3 consecutive bars, each bullish/bearish AND each
closing in the outer quartile of its own high-low range; event fires at
the 3rd (final) bar, genuinely causal (uses only already-observed
bars). Same CONTINUATION vs. EXHAUSTION/CLIMAX mechanisms tested
equally, same staleness-gate expectation disclosed up front.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis. Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from mnq_three_soldiers_crows_evidence_gathering import find_patterns, FORWARD_HORIZONS_MIN, BLOCK_SIZE
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = ny_full[(ny_full.index >= pd.Timestamp(start, tz=ny_full.index.tz)) &
                     (ny_full.index <= pd.Timestamp(end, tz=ny_full.index.tz))]
    marked = find_patterns(block)
    events = marked[marked["pattern_dir"] != 0]
    print(f"  n patterns: {len(events):,} (white soldiers: {(events['pattern_dir']==1).sum():,}, "
          f"black crows: {(events['pattern_dir']==-1).sum():,})")

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["pattern_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/EXHAUSTION"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests the classical 'Three White Soldiers/Black Crows' pattern on XAU/USD -- built fresh,")
    print("not assumed to transfer from MNQ's own MARGINAL result.")


if __name__ == "__main__":
    main()
