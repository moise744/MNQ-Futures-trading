"""Parameter-robustness / threshold-artifact-risk check (Part I Sec 11,
Part II Sec II.7) for xauusd_asian_range_london_breakout_evidence
_gathering.py (RESEARCH_RULES.md v22.67-68) -- the program's strongest XAU/USD
directional finding so far. The parent screen's own Asian-session window
(Tokyo local hour 0-8) is a stated, reasonable convention (per
engine/features/xauusd_sessions.py's own docstring), not independently
re-derived -- this asks whether the finding depends on that EXACT
boundary or holds under reasonable perturbation. Does NOT modify the
shared `session_label` infrastructure (which other, already-reported
screens depend on) -- computes alternate Asian-session windows locally,
standalone, using the identical breakout/MAE-MFE logic otherwise.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range, to_session_time

HORIZON_MIN = 60
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"

# (tokyo_hour_start, tokyo_hour_end_inclusive, london_hour_start, london_hour_end_inclusive)
GRID = [
    (0, 8, 8, 16),   # original (parent screen)
    (0, 6, 8, 16),   # narrower Asian window
    (1, 8, 8, 16),   # shifted-later Asian window
    (0, 8, 8, 12),   # narrower London window (open-heavy, matches v22.68's own timing finding)
]


def add_local_hours(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    tokyo_local = to_session_time(full, "Asia/Tokyo")
    london_local = to_session_time(full, "Europe/London")
    full["tokyo_hour"] = tokyo_local.dt.hour.to_numpy()
    full["london_hour"] = london_local.dt.hour.to_numpy()
    full["utc_date"] = full["timestamp"].dt.date
    full = full.set_index("timestamp")
    return full


def find_breakouts_variant(full: pd.DataFrame, t_lo: int, t_hi: int, l_lo: int, l_hi: int) -> pd.DataFrame:
    tokyo = full[full["tokyo_hour"].between(t_lo, t_hi)]
    asian_hi = tokyo.groupby("utc_date")["high"].max()
    asian_lo = tokyo.groupby("utc_date")["low"].min()

    london = full[full["london_hour"].between(l_lo, l_hi)].copy()
    london["asian_hi"] = london["utc_date"].map(asian_hi)
    london["asian_lo"] = london["utc_date"].map(asian_lo)

    closes = london["close"].to_numpy()
    ahi, alo = london["asian_hi"].to_numpy(), london["asian_lo"].to_numpy()
    dates = london["utc_date"].to_numpy()

    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(london), dtype=int)
    for i in range(len(london)):
        if np.isnan(ahi[i]):
            continue
        d = dates[i]
        if closes[i] > ahi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        if closes[i] < alo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    london["break_dir"] = direction
    return london


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    log_close = np.log(block["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close

    for t_lo, t_hi, l_lo, l_hi in GRID:
        marked = find_breakouts_variant(block, t_lo, t_hi, l_lo, l_hi)
        events = marked[marked["break_dir"] != 0]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["break_dir"]).tolist()
        name = f"Asia[{t_lo:02d}-{t_hi:02d}h] London[{l_lo:02d}-{l_hi:02d}h]"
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
    full = add_local_hours(full)

    run_block(full, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(full, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nThreshold-artifact-risk check (Part I Sec 11 / Part II Sec II.7)")
    print("=" * 78)
    print("Tests whether the finding depends on the exact Asian/London window boundary choice, or holds")
    print("under reasonable perturbation -- a stable region across the grid supports the mechanism, not an")
    print("isolated parameter artifact.")


if __name__ == "__main__":
    main()
