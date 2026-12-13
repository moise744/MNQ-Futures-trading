"""Phase 3 infrastructure validation — NOT a hypothesis test.

Exercises the full Phase 5 chain (engine.corpus -> engine.features.
bar_markout -> engine.features.significance) using RANDOM entry signals,
per the random-entry-control methodology already logged as a reusable
Phase 5/7 validation technique (PHASE1_KNOWLEDGE_MAP.md candidate #129,
Cheat Codes Ch.9-10): a correctly-built, unbiased pipeline should find
random entries' forward markouts statistically indistinguishable from
zero, AT THE EXPECTED BASE RATE -- roughly 5% of individual tests should
still come back "significant at 5%" purely by chance; that is what a
correctly-calibrated test is supposed to do, not a defect.

**Design note, corrected after an initial single-seed version of this
script wrongly treated one chance false positive as a failure**: checking
a single seed's outcome against a strict "must never reject" bar is the
wrong test for a stochastic pipeline -- it will "fail" on an unlucky seed
even when everything is working correctly. The actual validation criterion
is the FALSE-POSITIVE RATE ACROSS MANY SEEDS matching the expected ~5%,
checked here via a generous tolerance band, not "zero rejections ever."
A single seed=0 diagnostic run happened to show one such expected false
positive (5m horizon, p=0.024) during initial testing; a 20-seed follow-up
found 1/20 (5%) significant at that horizon -- exactly the expected rate,
confirming the pipeline is correctly calibrated, not buggy.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.bar_markout import compute_bar_markouts
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon

HORIZONS_BARS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
N_SEEDS = 20


def main():
    print("Loading a bounded window (2023, one dev-split year) via engine.corpus...")
    df = load_continuous_front_month(start=date(2023, 1, 1), end=date(2023, 12, 31))
    close = df["close"]
    print(f"  {len(close):,} bars loaded, {close.index.min()} to {close.index.max()}")

    rejections = {label: 0 for label in HORIZONS_BARS}
    for seed in range(N_SEEDS):
        rng = np.random.default_rng(seed)
        n_signals = 2000
        signal_idx = pd.DatetimeIndex(
            rng.choice(close.index.to_numpy(), size=n_signals, replace=False)
        ).sort_values()
        side = pd.Series(rng.choice([1, -1], size=n_signals), index=signal_idx)
        pool = compute_bar_markouts(signal_idx, side, close, HORIZONS_BARS)
        for label, h in HORIZONS_BARS.items():
            values = ordered_values_for_horizon(pool, label)
            result = block_bootstrap_mean(values, block_size=max(1, h // 2), n_bootstrap=1000, seed=0)
            if result.significant_at_05:
                rejections[label] += 1
        print(f"  seed={seed} done")

    print(f"\nFalse-positive rate per horizon across {N_SEEDS} random-entry seeds "
          f"(expected ~5% under a correctly-calibrated test):")
    all_ok = True
    for label in HORIZONS_BARS:
        rate = rejections[label] / N_SEEDS
        # Generous tolerance for a 20-seed sample: flag only a rate far outside
        # a plausible range for a true ~5% process, not a single lucky/unlucky draw.
        ok = rate <= 0.25
        all_ok = all_ok and ok
        print(f"  {label}: {rejections[label]}/{N_SEEDS} ({rate:.0%}) -> {'OK' if ok else 'SUSPECT'}")

    print(f"\n{'PASS' if all_ok else 'FAIL'}: false-positive rates are "
          f"{'consistent with' if all_ok else 'NOT consistent with'} a correctly-calibrated pipeline. "
          f"Infrastructure is {'validated' if all_ok else 'SUSPECT -- investigate before any real hypothesis test'}.")


if __name__ == "__main__":
    main()
