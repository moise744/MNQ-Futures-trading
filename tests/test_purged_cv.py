from datetime import date, timedelta

import pytest

from engine.features.purged_cv import (
    apply_purge_and_embargo,
    embargo_zone,
    generate_annual_expanding_folds,
    purge_embargo_diagnostic_k_to_t,
    purge_zone,
)


def test_generate_annual_expanding_folds_expands_the_training_window_each_year():
    folds = generate_annual_expanding_folds([2020, 2021, 2022, 2023])
    assert len(folds) == 3  # first year has no fold of its own
    assert folds[0].train_start == date(2020, 1, 1)
    assert folds[0].train_end == date(2021, 1, 1)
    assert folds[0].test_start == date(2021, 1, 1)
    assert folds[0].test_end == date(2022, 1, 1)
    # Fold 2 trains on everything before it, expanding, not a fixed-size rolling window.
    assert folds[1].train_start == date(2020, 1, 1)
    assert folds[1].train_end == date(2022, 1, 1)


def test_generate_annual_expanding_folds_rejects_non_contiguous_years():
    with pytest.raises(ValueError):
        generate_annual_expanding_folds([2020, 2022, 2023])


def test_generate_annual_expanding_folds_requires_at_least_two_years():
    with pytest.raises(ValueError):
        generate_annual_expanding_folds([2020])


def test_purge_zone_drops_the_label_horizon_immediately_before_test_start():
    lo, hi = purge_zone(test_start=date(2022, 1, 1), label_horizon_days=10)
    assert lo == date(2021, 12, 22)
    assert hi == date(2022, 1, 1)


def test_embargo_zone_drops_a_buffer_immediately_after_test_end():
    lo, hi = embargo_zone(test_end=date(2023, 1, 1), embargo_days=5)
    assert lo == date(2023, 1, 1)
    assert hi == date(2023, 1, 6)


def test_apply_purge_and_embargo_drops_purge_embargo_and_test_window_dates():
    train_dates = [date(2021, 1, 1) + timedelta(days=i) for i in range(400)]  # spans the test window
    test_start, test_end = date(2021, 12, 20), date(2022, 1, 10)
    surviving = apply_purge_and_embargo(
        train_dates, test_start, test_end, label_horizon_days=10, embargo_days=5,
    )
    # Nothing surviving may fall inside the test window itself.
    assert all(not (test_start <= d < test_end) for d in surviving)
    # Nothing surviving may fall inside the purge zone (10 days before test_start).
    p_lo, p_hi = purge_zone(test_start, 10)
    assert all(not (p_lo <= d < p_hi) for d in surviving)
    # Nothing surviving may fall inside the embargo zone (5 days after test_end).
    e_lo, e_hi = embargo_zone(test_end, 5)
    assert all(not (e_lo <= d < e_hi) for d in surviving)
    # A date safely before the purge zone must survive.
    assert date(2021, 11, 1) in surviving
    # A date safely after the embargo zone must survive.
    assert date(2022, 2, 1) in surviving


def test_walk_forward_folds_have_no_train_test_overlap_after_purge_embargo():
    """End-to-end mechanics check, mirroring scripts/validate_purged_cv_split.py:
    every fold's surviving training dates must respect both the purge zone
    before the test window and the test window itself."""
    dev_dates = [date(2020, 1, 1) + timedelta(days=i) for i in range(4 * 365)]
    folds = generate_annual_expanding_folds([2020, 2021, 2022, 2023])
    label_horizon_days, embargo_days = 7, 10
    for fold in folds:
        train_dates = [d for d in dev_dates if fold.train_start <= d < fold.train_end]
        surviving = apply_purge_and_embargo(
            train_dates, fold.test_start, fold.test_end, label_horizon_days, embargo_days,
        )
        p_lo, _ = purge_zone(fold.test_start, label_horizon_days)
        assert all(d < p_lo or d >= fold.test_end for d in surviving)


def test_k_to_t_diagnostic_flags_monotonic_improvement_as_a_leakage_warning():
    result = purge_embargo_diagnostic_k_to_t(
        fold_results=[0.1, 0.3, 0.5], fold_sizes=[1000, 500, 250],  # shrinking folds, rising performance
    )
    assert result["monotonic_increase_as_k_grows"] is True


def test_k_to_t_diagnostic_does_not_flag_non_monotonic_results():
    result = purge_embargo_diagnostic_k_to_t(
        fold_results=[0.3, 0.1, 0.5], fold_sizes=[1000, 500, 250],
    )
    assert result["monotonic_increase_as_k_grows"] is False


def test_k_to_t_diagnostic_requires_matched_inputs():
    with pytest.raises(ValueError):
        purge_embargo_diagnostic_k_to_t(fold_results=[0.1, 0.2], fold_sizes=[100])
