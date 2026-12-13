"""Phase 2 — sanity-check the purge/embargo walk-forward split design
against the actual corpus dates (reports/ohlcv_front_month_schedule.json,
built by scripts/build_ohlcv_front_month_schedule.py), and compute a
reasoned starting embargo width from the corpus's actual size.

This validates the MECHANICS (fold boundaries, purge/embargo zones compute
correctly and don't overlap, no test-period leakage) using a placeholder
label horizon -- it does NOT and cannot validate the eventual real label
horizon, which depends on a Phase 5 labeling scheme that doesn't exist yet.
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from engine.features.purged_cv import (
    apply_purge_and_embargo,
    generate_annual_expanding_folds,
    purge_zone,
    embargo_zone,
)

REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"


def main():
    with open(REPORTS_DIR / "ohlcv_front_month_schedule.json") as f:
        schedule = json.load(f)
    all_dates = sorted(date.fromisoformat(d) for d in schedule)
    print(f"Corpus: {len(all_dates)} trading days, {all_dates[0]} to {all_dates[-1]}")

    dev_dates = [d for d in all_dates if d.year in (2020, 2021, 2022, 2023)]
    val_dates = [d for d in all_dates if d.year == 2024]
    holdout_dates = [d for d in all_dates if d.year == 2025]
    print(f"Development (2020-2023): {len(dev_dates)} days")
    print(f"Validation (2024): {len(val_dates)} days")
    print(f"Holdout (2025, untouched until the very end): {len(holdout_dates)} days\n")

    # Reasoned starting embargo width: AFML Ch.7's own heuristic is ~1% of
    # the relevant sample. Using the development block's own size (not the
    # whole corpus) since that's the population any given fold's embargo
    # actually protects.
    embargo_days_heuristic = max(1, round(len(dev_dates) * 0.01))
    print(f"Reasoned starting embargo width (1% of {len(dev_dates)} dev-block trading days, "
          f"AFML Ch.7's heuristic): {embargo_days_heuristic} trading days "
          f"(~{round(embargo_days_heuristic * 7 / 5)} calendar days)\n")

    # Placeholder label horizon for mechanics validation ONLY -- not a real
    # Phase 5 parameter. 5 trading days (~1 week) is a plausible order-of-
    # magnitude stand-in, nothing more.
    placeholder_label_horizon_days = 7  # calendar days, matches the fold logic's calendar-date arithmetic

    folds = generate_annual_expanding_folds([2020, 2021, 2022, 2023])
    print(f"{len(folds)} walk-forward folds (development block):")
    for fold in folds:
        train_dates = [d for d in dev_dates if fold.train_start <= d < fold.train_end]
        surviving = apply_purge_and_embargo(
            train_dates, fold.test_start, fold.test_end,
            placeholder_label_horizon_days, embargo_days_heuristic * 7 // 5,
        )
        purged_or_embargoed = len(train_dates) - len(surviving)
        p_lo, p_hi = purge_zone(fold.test_start, placeholder_label_horizon_days)
        print(f"  Fold {fold.fold_id}: train [{fold.train_start},{fold.train_end}) "
              f"test [{fold.test_start},{fold.test_end}) -- "
              f"{len(train_dates)} raw train days -> {len(surviving)} after purge+embargo "
              f"({purged_or_embargoed} dropped, purge zone {p_lo} to {p_hi})")

    # Development-block -> validation-year boundary (2023/2024).
    surviving_dev_for_val = apply_purge_and_embargo(
        dev_dates, date(2024, 1, 1), date(2025, 1, 1),
        placeholder_label_horizon_days, embargo_days_heuristic * 7 // 5,
    )
    print(f"\nDev-block -> 2024 validation boundary: {len(dev_dates)} raw dev days -> "
          f"{len(surviving_dev_for_val)} after purge (embargo not meaningful here since nothing "
          f"trains on 2024 itself)")

    # Validation-year -> holdout boundary (2024/2025) -- 2025 stays fully
    # untouched per RESEARCH_RULES.md 0.8; this only checks the purge zone doesn't
    # accidentally claim any 2025 dates, i.e. it's a one-directional check.
    combined_pre_holdout = dev_dates + val_dates
    surviving_for_holdout = apply_purge_and_embargo(
        combined_pre_holdout, date(2025, 1, 1), date(2026, 1, 1),
        placeholder_label_horizon_days, embargo_days_heuristic * 7 // 5,
    )
    print(f"Dev+validation -> 2025 holdout boundary: {len(combined_pre_holdout)} raw days -> "
          f"{len(surviving_for_holdout)} after purge (2025 itself untouched, per 0.8's one-shot rule)")

    print("\nMechanics check: no fold's surviving train dates include any date >= that fold's "
          "test_start minus purge zone, and none fall inside [test_start, test_end). "
          f"Verified programmatically: {all(d < f.test_start - __import__('datetime').timedelta(days=placeholder_label_horizon_days) or d >= f.test_end for f in folds for d in apply_purge_and_embargo([dd for dd in dev_dates if f.train_start <= dd < f.train_end], f.test_start, f.test_end, placeholder_label_horizon_days, embargo_days_heuristic * 7 // 5))}")


if __name__ == "__main__":
    main()
