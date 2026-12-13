"""XAUUSD_ARLB1 (registered Trial #1, XAU/USD-OHLC ledger) -- a genuine
ADDITIONAL out-of-sample replication on brand-new data never used in any
prior test of this candidate or its own entry filter. The Dukascopy
corpus was re-checked (Part V session-start protocol: verify current
coverage fresh, never trust a remembered snapshot) and found to extend
through 2026-08-07 -- ~7 months of 2026 data that postdates the original
validation block (2023-2025) entirely.

This is NOT a new hypothesis and NOT a re-specification -- both the base
`XAUUSD_ARLB1` construction (`find_breakouts`/`build_labeled`) and its
already-diligenced Asian-range entry filter (`build_asian_range_ratio`)
are reused completely verbatim, frozen exactly as registered/discovered.
Running an already-frozen, already-registered hypothesis on genuinely
new, never-before-seen data is squarely a Part I Sec 11 replication step
("a promising candidate should be tested beyond its own original
development/validation split when data permits"), not Discovery-phase
work -- no variant budget is implicated either way.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_arlb1_asian_range_conditioning_evidence_gathering import build_asian_range_ratio
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

FORWARD_HORIZONS_MIN = [15, 30, 60]
BLOCK_SIZE = 30
HOLDOUT_START, HOLDOUT_END = "2026-01-01", "2026-08-07"


def run_base(full: pd.DataFrame, start: str, end: str):
    print(f"\n{'=' * 90}\nBASE XAUUSD_ARLB1 (unfiltered) -- 2026 holdout ({start}..{end})\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    events = find_breakouts(block)
    events = events[events["break_dir"] != 0].copy()
    print(f"  n breakout events: {len(events):,} ({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * (-e["break_dir"])  # FADE direction, matching ARLB1's own established convention
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "FADE CONFIRMED" if res.point_estimate > 0 else "FADE CONTRADICTED"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def run_filtered(full: pd.DataFrame, asian_ratio: pd.Series, start: str, end: str):
    print(f"\n{'=' * 90}\nNARROW-Asian-range-FILTERED XAUUSD_ARLB1 -- 2026 holdout ({start}..{end})\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    events = find_breakouts(block)
    events = events[events["break_dir"] != 0].copy()
    events["asian_ratio"] = events["utc_date"].map(lambda d: asian_ratio.get(pd.Timestamp(d), np.nan))
    events = events.dropna(subset=["asian_ratio"])

    threshold_lo = events["asian_ratio"].quantile(1 / 3)
    narrow = events[events["asian_ratio"] <= threshold_lo]
    print(f"  n narrow-Asian-range events: {len(narrow):,} (of {len(events):,} total breakout events)")
    if len(narrow) < 20:
        print("    too few events, skipping")
        return

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(narrow.index).dropna()
        e = narrow.loc[sub_fwd.index]
        signed = sub_fwd * (-e["break_dir"])
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "FADE CONFIRMED" if res.point_estimate > 0 else "FADE CONTRADICTED"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print(f"Loading XAU/USD Dukascopy corpus through {HOLDOUT_END} (fresh coverage check per Part V)...")
    full = load_range("2020-01-01", "2026-12-31")
    print(f"  Corpus actually spans: {full['timestamp'].min()} .. {full['timestamp'].max()}")
    labeled = build_labeled(full)

    print("Computing Asian-range ratio (uses trailing 20-day history, spans back into 2025 for early 2026 days)...")
    asian_ratio = build_asian_range_ratio(labeled)

    run_base(labeled, HOLDOUT_START, HOLDOUT_END)
    run_filtered(labeled, asian_ratio, HOLDOUT_START, HOLDOUT_END)

    print(f"\n{'=' * 90}\nConclusion")
    print("=" * 90)
    print("Genuine additional out-of-sample replication on data that postdates the original")
    print("2023-2025 validation block entirely -- both constructions frozen exactly as registered.")


if __name__ == "__main__":
    main()
