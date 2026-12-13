"""Time-of-day-controlled follow-up to the spread-level/forward-
volatility screen (v22.188, decisively REJECTED for its own pre
-registered mechanism -- high spread predicted SMALLER forward vol, the
opposite sign, at every gate). The report's own offered explanation was
a time-of-day/thin-liquidity confound: spread widens most during quiet
off-hours, which are naturally followed by lower realized volatility
regardless of spread. This mirrors the already-established level
-controlled robustness pattern used for the clustering-ratio (v22.1) and
VPIN (v22.160) classifiers: demean BOTH the predictor and the target
within hour-of-day buckets before re-testing, isolating the spread's own
information content from the ordinary, mechanical session/liquidity
cycle.

Not a rescue of a failed idea in the sense of re-testing the SAME
mechanism until it works (Part I Sec 12) -- the original mechanism
(spread as a forward-looking volatility signal) remains REJECTED exactly
as reported; this is a distinct, explicitly pre-registered-in-the-
original-report follow-up question: does a genuine, non-confounded
relationship exist ONCE the obvious confound is controlled for, in
EITHER direction, with no assumption about which sign should emerge.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.xauusd_corpus import load_range
from xauusd_spread_spike_direction_evidence_gathering import ZSCORE_WINDOW, build_signal

HORIZON_MIN = 15
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))].copy()
    block["hour"] = block.index.hour

    valid = block.dropna(subset=["spread_z", "fwd_rv"]).copy()
    # A real data-quality issue found via inspection (not assumed): the trailing 500-bar spread
    # std can be exactly zero during stale/frozen-quote stretches, producing +/-inf spread_z --
    # matches the already-established XAU/USD stale-bar precedent (v20.15). Excluded explicitly,
    # disclosed rather than silently dropped via a generic dropna (which does not catch inf).
    n_before = len(valid)
    valid = valid[np.isfinite(valid["spread_z"]) & np.isfinite(valid["fwd_rv"])]
    n_inf = n_before - len(valid)
    print(f"  n bars: {len(valid):,} (excluded {n_inf:,} bars with infinite spread_z from stale-quote stretches)")

    # Raw (uncontrolled) correlation, for direct comparison to v22.188's own tercile-difference result
    r_raw, p_raw = stats.pearsonr(valid["spread_z"], valid["fwd_rv"])
    print(f"  RAW correlation (spread_z vs fwd_rv): r={r_raw:+.4f}, p={p_raw:.4g}")

    # Level-controlled: demean both series within hour-of-day buckets
    valid["spread_z_demeaned"] = valid.groupby("hour")["spread_z"].transform(lambda s: s - s.mean())
    valid["fwd_rv_demeaned"] = valid.groupby("hour")["fwd_rv"].transform(lambda s: s - s.mean())
    r_ctrl, p_ctrl = stats.pearsonr(valid["spread_z_demeaned"], valid["fwd_rv_demeaned"])
    print(f"  HOUR-OF-DAY-CONTROLLED correlation: r={r_ctrl:+.4f}, p={p_ctrl:.4g}")
    sig = "SIGNIFICANT" if p_ctrl < 0.05 else "not significant"
    lean = "spread genuinely predicts HIGHER fwd vol" if r_ctrl > 0 else "spread genuinely predicts LOWER fwd vol"
    print(f"  [{sig}] ({lean}, controlling for time-of-day)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    signal = build_signal(full)
    log_close = np.log(signal["close"])
    fwd_ret = log_close.diff()
    signal["fwd_rv"] = fwd_ret.rolling(HORIZON_MIN).std().shift(-HORIZON_MIN)

    run_block(signal, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(signal, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nConclusion")
    print("=" * 90)
    print("Tests whether the v22.188 relationship survives controlling for time-of-day -- the offered")
    print("confound explanation for that screen's own wrong-signed result.")


if __name__ == "__main__":
    main()
