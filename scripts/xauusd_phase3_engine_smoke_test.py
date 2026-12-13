"""XAU/USD Phase 3 -- engine smoke test / boundary-case verification.

Per this project's own "verify via boundary case" discipline (caught real
bugs on the MNQ track this way more than once): before trusting the reused
`bar_markout.py` + `significance.py` pipeline on real XAU/USD data for
actual Phase 5 hypothesis testing, run it against two known boundary
cases:

  1. NULL case -- signal timestamps chosen uniformly at random, side
     chosen by a coin flip, no relationship to future price whatsoever.
     Expect: NOT statistically significant. If this comes back
     "significant," something in the pipeline (indexing, lookahead,
     alignment) is broken.

  2. TAUTOLOGICAL case -- side deliberately set to the sign of the actual
     forward return at the tested horizon (cheating on purpose, using
     future information no real hypothesis would have). Expect: an
     obviously large, unmistakably significant positive result. If this
     does NOT come back significant, the pipeline cannot detect a real
     signal even when one is definitionally present, and nothing it
     reports later can be trusted either.

Also wires the reused `purged_cv.py` fold generator + purge/embargo
primitives to the XAU/USD development-block boundaries (2003-2018),
computing a fresh embargo-days heuristic from this track's own real
trading-day count, exactly as the MNQ track's own Phase 2 did for its
corpus (not copied from MNQ's value).

Read-only diagnostics + a synthetic sanity check. No real hypothesis is
tested, no profitability claim is made (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.bar_markout import compute_bar_markouts
from engine.features.significance import block_bootstrap_mean
from engine.features.purged_cv import (
    apply_purge_and_embargo,
    generate_annual_expanding_folds,
)
from engine.xauusd_corpus import load_range


def main():
    print("=" * 70)
    print("PART A -- boundary-case verification of the reused markout/significance pipeline")
    print("=" * 70)

    print("Loading 2018 (a single dev-block year, sufficient for a smoke test)...")
    df = load_range("2018-01-01", "2018-12-31")
    close = df.set_index("timestamp")["close"]
    print(f"  {len(close):,} bars loaded")

    rng = np.random.default_rng(42)
    n_signals = 3000
    horizon_bars = 60  # 60-minute forward horizon

    # Signal timestamps: random bars, far enough from the end to have a valid horizon
    valid_positions = np.arange(0, len(close) - horizon_bars - 1)
    sig_positions = rng.choice(valid_positions, size=n_signals, replace=False)
    sig_positions.sort()
    signal_index = close.index[sig_positions]

    # --- 1. NULL case: random side, no relationship to the future ---
    random_side = pd.Series(rng.choice([1, -1], size=len(close)), index=close.index)
    null_markouts = compute_bar_markouts(signal_index, random_side, close, {"h60": horizon_bars})
    null_values = [m.results["h60"] for m in null_markouts if m.results["h60"] is not None]
    null_result = block_bootstrap_mean(null_values, block_size=20, n_bootstrap=2000, seed=0)
    print(f"\n  NULL case: n={len(null_values)}  mean={null_result.point_estimate:.4f}  "
          f"CI=[{null_result.ci_low:.4f}, {null_result.ci_high:.4f}]  p={null_result.p_value:.4f}  "
          f"significant_at_05={null_result.significant_at_05}")
    assert not null_result.significant_at_05, "NULL case came back significant -- pipeline bug, investigate before trusting anything else"
    print("  PASS: null (random) signal is correctly NOT significant.")

    # --- 2. TAUTOLOGICAL case: side = sign of the actual forward return (cheating on purpose) ---
    close_arr = close.to_numpy()
    fwd_ret = np.full(len(close_arr), np.nan)
    fwd_ret[: len(close_arr) - horizon_bars] = close_arr[horizon_bars:] - close_arr[: len(close_arr) - horizon_bars]
    cheat_side = pd.Series(np.sign(fwd_ret), index=close.index).replace(0, 1).fillna(1).astype(int)
    cheat_markouts = compute_bar_markouts(signal_index, cheat_side, close, {"h60": horizon_bars})
    cheat_values = [m.results["h60"] for m in cheat_markouts if m.results["h60"] is not None]
    cheat_result = block_bootstrap_mean(cheat_values, block_size=20, n_bootstrap=2000, seed=0)
    print(f"\n  TAUTOLOGICAL case: n={len(cheat_values)}  mean={cheat_result.point_estimate:.4f}  "
          f"CI=[{cheat_result.ci_low:.4f}, {cheat_result.ci_high:.4f}]  p={cheat_result.p_value:.4f}  "
          f"significant_at_05={cheat_result.significant_at_05}")
    assert cheat_result.significant_at_05 and cheat_result.point_estimate > 0, \
        "TAUTOLOGICAL case did NOT come back significant/positive -- pipeline cannot detect a real signal, do not trust it"
    print("  PASS: tautological (future-peeking) signal is correctly, unmistakably significant.")

    print("\n" + "=" * 70)
    print("PART B -- wiring purged/embargoed CV to the XAU/USD development block")
    print("=" * 70)

    dev_years = list(range(2003, 2019))
    folds = generate_annual_expanding_folds(dev_years)
    print(f"  Generated {len(folds)} expanding-window annual folds over dev_years={dev_years[0]}-{dev_years[-1]}")
    print(f"  First fold: train {folds[0].train_start}->{folds[0].train_end}, test {folds[0].test_start}->{folds[0].test_end}")
    print(f"  Last fold:  train {folds[-1].train_start}->{folds[-1].train_end}, test {folds[-1].test_start}->{folds[-1].test_end}")

    # Embargo-days heuristic: AFML's ~1% rule applied to the dev block's OWN real trading-day count,
    # not copied from the MNQ track's 12-day figure (that was sized to a 1,243-trading-day MNQ dev block).
    dev_df = load_range("2003-05-05", "2018-12-31")
    n_trading_days = dev_df["timestamp"].dt.date.nunique()
    embargo_days = max(1, round(n_trading_days * 0.01))
    print(f"\n  XAU/USD dev block trading days (unique calendar dates with data): {n_trading_days:,}")
    print(f"  AFML ~1% embargo heuristic -> embargo_days = {embargo_days}")

    # Sanity call: apply purge+embargo on a synthetic date list around the last fold's test window
    sample_train_dates = [date(2017, 1, 1) + pd.Timedelta(days=i) for i in range(0, 365)]
    surviving = apply_purge_and_embargo(
        sample_train_dates,
        test_start=date(2018, 1, 1),
        test_end=date(2019, 1, 1),
        label_horizon_days=1,  # 60-bar / 1-hour label horizon is well under 1 calendar day
        embargo_days=embargo_days,
    )
    print(f"  Sanity call: {len(sample_train_dates)} candidate training dates -> {len(surviving)} survive purge+embargo "
          f"({len(sample_train_dates) - len(surviving)} dropped)")

    print("\nAll Part A/B checks passed.")


if __name__ == "__main__":
    main()
