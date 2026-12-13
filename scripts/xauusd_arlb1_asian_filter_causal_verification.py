"""XAUUSD_ARLB1 + Asian-range entry filter -- a causal-threshold
verification, extending MNQ_CAA1's own analogous catch (v22.227-228) to
this candidate's own filter. `XAUUSD_ARLB1`'s own BASE construction
(`find_breakouts`) was already confirmed genuinely causal at v22.101 (it
uses only the SAME-day, already-complete Asian session's own high/low --
no whole-block statistic involved at all). The Asian-range FILTER,
however, uses the identical whole-block-quantile pattern found and fixed
for MNQ_CAA1's own filter:

```python
threshold_lo = events["asian_ratio"].quantile(1 / 3)
```

-- a single number from the ENTIRE dev or validation block's own event
population at once. `asian_ratio` itself is already causal (Tokyo range
/ trailing 20-day average, shifted); only the tercile cutoff applied to
it was not.

Fix and test: replace the whole-block tercile with a genuinely causal
trailing rolling quantile of the full daily asian_ratio series (60/90/
120-day windows), applied to the NARROW subgroup (the one carrying the
demonstrated edge) at the registered 60-minute horizon.

Not a new hypothesis -- verification work on an already-diligenced Stage
2 entry filter. No variant budget consumed.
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

WINDOW_CHOICES_DAYS = [60, 90, 120]
FORWARD_HORIZONS_MIN = [15, 30, 60]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_group(full: pd.DataFrame, events: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(events):,}")
    if len(events) < 20:
        print("    too few events, skipping")
        return
    log_close = np.log(full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * (-e["break_dir"])  # FADE direction, matching ARLB1's own established convention
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def run_block(full: pd.DataFrame, asian_ratio: pd.Series, causal_thresh_lo: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    events = find_breakouts(block)
    events = events[events["break_dir"] != 0].copy()
    events["asian_ratio"] = events["utc_date"].map(lambda d: asian_ratio.get(pd.Timestamp(d), np.nan))
    events["thresh_lo"] = events["utc_date"].map(lambda d: causal_thresh_lo.get(pd.Timestamp(d), np.nan))
    events = events.dropna(subset=["asian_ratio", "thresh_lo"])

    narrow = events[events["asian_ratio"] <= events["thresh_lo"]]
    run_group(block, narrow, "NARROW Asian range (causal trailing threshold)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    print("Computing Asian-range ratio (already causal, v22.208's own construction)...")
    asian_ratio = build_asian_range_ratio(labeled)

    for window_days in WINDOW_CHOICES_DAYS:
        print(f"\n{'#' * 90}\nCausal trailing-{window_days}-day asian_ratio tercile threshold\n{'#' * 90}")
        causal_thresh_lo = asian_ratio.rolling(window_days, min_periods=window_days).quantile(1 / 3).shift(1)
        run_block(labeled, asian_ratio, causal_thresh_lo, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
        run_block(labeled, asian_ratio, causal_thresh_lo, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nConclusion")
    print("=" * 90)
    print("If the NARROW-Asian-range subgroup's own edge survives across window choices, XAUUSD_ARLB1's")
    print("own filter threshold is confirmed causally implementable (base construction already was, v22.101).")


if __name__ == "__main__":
    main()
