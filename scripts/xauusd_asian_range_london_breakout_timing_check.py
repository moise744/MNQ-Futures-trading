"""Follow-up robustness/timing check to xauusd_asian_range_london_breakout
_evidence_gathering.py (RESEARCH_RULES.md v22.67+). The parent screen finds the
first breakout ANYWHERE within the full 8-hour London session window;
this asks whether the effect concentrates specifically at the classic
"London open" timing (the first 2 hours) -- the timing the "Judas swing"
heuristic actually describes -- or holds evenly across the full session.
Informative either way, not a rescue (the full-session version already
passed cleanly on its own terms).

Reuses the identical frozen breakout-detection and MAE/MFE logic
verbatim; only the eligible-breakout TIME WINDOW within the London
session changes.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range, to_session_time
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

HORIZON_MIN = 60
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_london_local_hour(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    ts = full.index.to_series().rename("timestamp").reset_index(drop=True)
    london_local = to_session_time(pd.DataFrame({"timestamp": ts}), "Europe/London")
    full["london_local_hour"] = london_local.dt.hour.to_numpy()
    return full


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    marked = find_breakouts(block)
    events_all = marked[marked["break_dir"] != 0].copy()

    log_close = np.log(block["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close

    for name, mask_fn in [
        ("London OPEN only (local hour 08-09)", lambda e: e["london_local_hour"].isin([8, 9])),
        ("London MID-session (local hour 10-13)", lambda e: e["london_local_hour"].between(10, 13)),
        ("London LATE-session (local hour 14-16)", lambda e: e["london_local_hour"].between(14, 16)),
    ]:
        events = events_all[mask_fn(events_all)]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["break_dir"]).tolist()
        if len(signed) < 20:
            print(f"  {name}: too few events ({len(signed)}), skipping")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        lean = "FADE" if res.point_estimate < 0 else "CONTINUATION"
        print(f"  {name}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)
    labeled = add_london_local_hour(labeled)

    run_block(labeled, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(labeled, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")


if __name__ == "__main__":
    main()
