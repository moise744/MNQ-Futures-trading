"""XAU/USD track -- Deflated Sharpe Ratio (DSR) analysis across all 21
logged Phase 5/6 trials, per RESEARCH_RULES.md 0.5's own required standard
("Report PSR first, then DSR... where multiple variants are compared").
This had NOT been done anywhere in the XAU/USD track before this script --
every prior hypothesis report cited its own block-bootstrap p-value only,
which does not correct for the fact that 21 trials were run this session.

A real logging gap, disclosed rather than silently worked around: most
trials logged their raw underlying return series (e.g. H5's raw monthly
gold return), not the SIGNED strategy return their own decision rule would
have produced -- only H1, H4, H14, H17, H18 logged an already-signed
series. Handled honestly here, not glossed over:
  - For the "trial population" used to estimate the expected-max-Sharpe-
    under-the-null (the DSR benchmark), each trial's OWN logged series is
    used as-is -- defensible because for a hypothesis that never reached
    a credible Gate 1 pass, an unsigned return series is still a fair
    sample of "what this look could produce by chance," which is exactly
    what the null-benchmark calculation needs.
  - For the SPECIFIC CANDIDATE being evaluated (H2, this track's one real
    directional finding), the properly SIGNED strategy return is
    RE-DERIVED here from the original construction (trade_side *
    london_return), not taken from the as-logged raw series -- the
    candidate's own PSR/DSR must reflect what a trader would actually have
    realized, not the raw underlying asset return.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import (
    deflated_sharpe_ratio,
    probabilistic_sharpe_ratio,
    sharpe_ratio,
)
from engine.features.xauusd_sessions import session_label
from engine.xauusd_corpus import load_range
from engine.xauusd_variant_budget import load_all_trials
from scripts.xauusd_phase5_h2_session_relationship import contiguous_blocks


def rebuild_h2_signed_returns() -> list[float]:
    """Re-derive H2's own properly-SIGNED strategy return series:
    trade_side = -sign(asian_return) (the sign H2's own Gate 1 established),
    applied to london_return -- exactly Gate 2's own construction, not the
    raw london_return alone that was logged."""
    df = load_range("2008-01-01", "2018-12-31")
    df["session"] = session_label(df["timestamp"])
    tokyo_blocks = contiguous_blocks(df, "session", "tokyo")
    london_blocks = contiguous_blocks(df, "session", "london")
    london_starts = pd.DatetimeIndex(london_blocks["start_ts"])
    pairs = []
    for _, tb in tokyo_blocks.iterrows():
        idx = london_starts.searchsorted(tb["end_ts"], side="right")
        if idx >= len(london_blocks):
            continue
        lb = london_blocks.iloc[idx]
        gap_hours = (lb["start_ts"] - tb["end_ts"]).total_seconds() / 3600
        if 0 <= gap_hours <= 20:
            pairs.append({"asian_return": tb["ret"], "london_return": lb["ret"]})
    pairs_df = pd.DataFrame(pairs)
    trade_side = -np.sign(pairs_df["asian_return"])
    signed_return = trade_side * pairs_df["london_return"]
    return signed_return.tolist()


def main():
    trials = load_all_trials()
    print(f"Loaded {len(trials)} trials.\n")

    print("=" * 78)
    print("PART A -- per-trial Sharpe ratio, using each trial's OWN LOGGED return series")
    print("(disclosed: raw/unsigned for most trials -- see module docstring)")
    print("=" * 78)
    trial_sharpes = []
    for t in trials:
        series = t.return_series
        if not series or len(series) < 3 or np.std(series) == 0:
            print(f"  {t.trial_id:3d} {t.hypothesis_id:48s} SKIPPED (degenerate series)")
            continue
        sr = sharpe_ratio(series)
        trial_sharpes.append(sr)
        print(f"  {t.trial_id:3d} {t.hypothesis_id:48s} n={len(series):>9,}  SR={sr:+.5f}")

    n_trials = len(trials)
    print(f"\nTrial Sharpe ratios collected: {len(trial_sharpes)} (of {n_trials} total logged trials)")

    print("\n" + "=" * 78)
    print("PART B -- H2's PROPERLY SIGNED strategy return, PSR and DSR")
    print("=" * 78)
    h2_signed = rebuild_h2_signed_returns()
    h2_psr = probabilistic_sharpe_ratio(h2_signed, benchmark_sharpe=0.0)
    print(f"  H2 signed-strategy Sharpe = {h2_psr.sharpe_ratio:+.5f}  (n={h2_psr.n_observations}, "
          f"skew={h2_psr.skewness:+.3f}, excess kurtosis={h2_psr.kurtosis:+.3f})")
    print(f"  PSR (vs benchmark SR=0)   = {h2_psr.psr:.4f}")

    h2_dsr = deflated_sharpe_ratio(h2_signed, trial_sharpes, n_trials=n_trials)
    print(f"\n  Expected max Sharpe achievable by chance across {n_trials} trials = "
          f"{h2_dsr.expected_max_sharpe_under_null:+.5f}")
    print(f"  DSR (H2's Sharpe vs that benchmark) = {h2_dsr.dsr:.4f}")
    print(f"  DSR clears the project's 0.95 bar (RESEARCH_RULES.md 0.5, per prior MNQ-track precedent)? {h2_dsr.dsr >= 0.95}")


if __name__ == "__main__":
    main()
