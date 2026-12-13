"""Follow-up conditioning of the XAU/USD Three White Soldiers/Black Crows
candidate (v22.121, MARGINAL with 6/6-year sign consistency, then v22.122
REJECTED on realistic cost -- the gross 1-2bp edge was too small to
survive the real spread). Directly motivated by the same lever that
rescued the MNQ multi-day extreme-move candidate (v22.133: conditioning
on the activity-clustering-ratio classifier selects for a larger,
more cost-resistant subset of a candidate's own occurrences) --
independently applied here to a different already-tested candidate, not
because of any existing portfolio candidate's own monthly P&L.

XAU/USD's own version of this classifier was JUST independently
validated as a genuine forward-realized-volatility predictor (v22.148,
clean two-gate pass, 6/6-year replication) -- this screen asks whether
conditioning the already-cost-rejected pattern candidate on that same
classifier's own HIGH tercile (predicting larger forward moves)
recovers enough magnitude to survive the real spread, where the
pooled/unconditioned version could not.

Construction: reuses `find_patterns` from the MNQ screen verbatim
(genuinely causal, strong-close 3-bar streaks); events split into
within-block clustering-ratio terciles (the same classifier just
validated in v22.148); net-of-real-spread fade-direction return
(the pattern's own edge is reversal-leaning, per v22.121) compared
across terciles at the 10-minute horizon (closest to pooled
significance in the original screen).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from mnq_three_soldiers_crows_evidence_gathering import find_patterns
from xauusd_activity_clustering_magnitude_evidence_gathering import build_signal as build_clustering_signal
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

HORIZON = 10
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = ny_full[(ny_full.index >= pd.Timestamp(start, tz=ny_full.index.tz)) &
                     (ny_full.index <= pd.Timestamp(end, tz=ny_full.index.tz))]
    marked = find_patterns(block)
    marked = build_clustering_signal(marked)
    events = marked[marked["pattern_dir"] != 0].dropna(subset=["clustering_ratio"])

    lo, hi = events["clustering_ratio"].quantile(1 / 3), events["clustering_ratio"].quantile(2 / 3)
    close, spread = block["close"], block["spread"]
    idx_pos = {ts: i for i, ts in enumerate(block.index)}
    n = len(block)

    for name, mask in [("LOW clustering", events["clustering_ratio"] <= lo),
                        ("MID clustering", (events["clustering_ratio"] > lo) & (events["clustering_ratio"] < hi)),
                        ("HIGH clustering", events["clustering_ratio"] >= hi)]:
        sub = events.loc[mask]
        net = []
        for ts, row in sub.iterrows():
            pos = idx_pos.get(ts)
            if pos is None or pos + HORIZON >= n:
                continue
            entry_price, entry_spread = close.iloc[pos], spread.iloc[pos]
            fade_dir = -row["pattern_dir"]
            exit_price = close.iloc[pos + HORIZON]
            net.append((exit_price - entry_price) * fade_dir - entry_spread)
        if len(net) < 20:
            print(f"  {name}: n={len(net)} (too few, skipped)")
            continue
        arr = np.array(net)
        res = block_bootstrap_mean(arr.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {name}: n={len(arr):,}, net_mean={arr.mean():+.4f}, p={res.p_value:.4f} [{sig}], "
              f"win_rate={(arr>0).mean():.1%}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests whether the just-validated clustering-ratio classifier (v22.148) rescues the already-")
    print("cost-rejected Three Soldiers/Crows candidate (v22.121-122) by selecting a larger-magnitude subset.")


if __name__ == "__main__":
    main()
