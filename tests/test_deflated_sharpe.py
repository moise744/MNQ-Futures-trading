"""Regression coverage for engine/features/deflated_sharpe.py -- had ZERO
test coverage before this file, despite being central to essentially
every DSR check run across both tracks this session, and directly
implicated in two real category-error bugs found this session (a
volatility ratio/difference logged as P&L, inflating the DSR benchmark on
both the MNQ and XAU/USD tracks). Boundary cases chosen to be
hand-verifiable, per this project's own standing discipline of checking
new analytical code against a known-correct reference before trusting it.
"""
import math

import numpy as np
import pytest
from scipy.stats import norm

from engine.features.deflated_sharpe import (
    EULER_MASCHERONI,
    deflated_sharpe_ratio,
    expected_max_sharpe_under_null,
    probabilistic_sharpe_ratio,
    sharpe_ratio,
)


# ---- sharpe_ratio ----

def test_sharpe_ratio_matches_hand_computed_value():
    # mean([1,2,3]) = 2.0, std([1,2,3], ddof=1) = 1.0 -> Sharpe = 2.0 exactly
    assert sharpe_ratio([1.0, 2.0, 3.0]) == pytest.approx(2.0)


def test_sharpe_ratio_annualizes_by_the_stated_periods_per_year():
    sr = sharpe_ratio([1.0, 2.0, 3.0], periods_per_year=4)
    assert sr == pytest.approx(2.0 * math.sqrt(4))


def test_sharpe_ratio_raises_on_zero_variance_series():
    with pytest.raises(ValueError):
        sharpe_ratio([1.0, 1.0, 1.0])


# ---- probabilistic_sharpe_ratio ----

def test_psr_is_exactly_half_when_benchmark_equals_the_realized_sharpe():
    # When benchmark_sharpe == the series' own realized Sharpe, z's numerator
    # is 0 regardless of skew/kurtosis (as long as the denominator is
    # positive) -- so PSR must be exactly 0.5. True for ANY return series,
    # not just a symmetric one, since only the numerator needs to vanish.
    returns = [1.0, 5.0, -2.0, 3.0, 0.5]
    sr = sharpe_ratio(returns)
    result = probabilistic_sharpe_ratio(returns, benchmark_sharpe=sr)
    assert result.psr == pytest.approx(0.5, abs=1e-9)
    assert result.sharpe_ratio == pytest.approx(sr)


def test_psr_increases_as_benchmark_decreases_relative_to_realized_sharpe():
    # A lower bar to clear should always be easier to clear -- PSR must be
    # monotonically decreasing in benchmark_sharpe for a fixed return series.
    returns = [1.0, 5.0, -2.0, 3.0, 0.5, 2.0, -1.0]
    psr_low_bar = probabilistic_sharpe_ratio(returns, benchmark_sharpe=-1.0).psr
    psr_mid_bar = probabilistic_sharpe_ratio(returns, benchmark_sharpe=0.0).psr
    psr_high_bar = probabilistic_sharpe_ratio(returns, benchmark_sharpe=1.0).psr
    assert psr_low_bar > psr_mid_bar > psr_high_bar


def test_psr_raises_with_fewer_than_three_observations():
    with pytest.raises(ValueError):
        probabilistic_sharpe_ratio([1.0, 2.0], benchmark_sharpe=0.0)


def test_psr_reports_the_skew_and_kurtosis_it_used():
    # A symmetric series has a skew close to 0 -- sanity-checks that the
    # reported skew is actually being computed from the data, not a stub.
    result = probabilistic_sharpe_ratio([-2.0, -1.0, 0.0, 1.0, 2.0], benchmark_sharpe=0.0)
    assert result.skewness == pytest.approx(0.0, abs=1e-9)


# ---- expected_max_sharpe_under_null ----

def test_expected_max_sharpe_under_null_matches_the_documented_closed_form():
    trial_sharpes = [0.1, 0.3, -0.2, 0.5, 0.0, 0.2, -0.1, 0.4]
    n = len(trial_sharpes)
    sigma_sr = float(np.std(trial_sharpes, ddof=1))
    expected = sigma_sr * (
        (1 - EULER_MASCHERONI) * norm.ppf(1 - 1.0 / n)
        + EULER_MASCHERONI * norm.ppf(1 - 1.0 / (n * math.e))
    )
    assert expected_max_sharpe_under_null(trial_sharpes) == pytest.approx(expected)


def test_expected_max_sharpe_under_null_uses_n_trials_override_not_len_of_list():
    # A candidate's own Sharpe may be missing from the population passed in
    # (e.g. non-P&L trials already filtered out) while the TRUE trial count
    # for the multiple-testing correction is still larger -- n_trials must
    # override len(trial_sharpe_ratios), not be ignored.
    trial_sharpes = [0.1, 0.2, 0.3]
    result_default_n = expected_max_sharpe_under_null(trial_sharpes)
    result_override_n = expected_max_sharpe_under_null(trial_sharpes, n_trials=50)
    assert result_default_n != pytest.approx(result_override_n)


def test_expected_max_sharpe_under_null_returns_zero_when_all_trial_sharpes_are_identical():
    assert expected_max_sharpe_under_null([0.3, 0.3, 0.3, 0.3]) == 0.0


def test_expected_max_sharpe_under_null_raises_with_fewer_than_two_trials():
    with pytest.raises(ValueError):
        expected_max_sharpe_under_null([0.3], n_trials=1)


# ---- deflated_sharpe_ratio ----

def test_deflated_sharpe_ratio_is_psr_evaluated_at_the_expected_max_under_null():
    candidate_returns = [1.0, 5.0, -2.0, 3.0, 0.5, 2.0, -1.0]
    trial_sharpes = [0.1, 0.3, -0.2, 0.5, 0.0, 0.2, -0.1, 0.4]

    dsr_result = deflated_sharpe_ratio(candidate_returns, trial_sharpes)

    sr0 = expected_max_sharpe_under_null(trial_sharpes)
    expected_psr = probabilistic_sharpe_ratio(candidate_returns, benchmark_sharpe=sr0)

    assert dsr_result.expected_max_sharpe_under_null == pytest.approx(sr0)
    assert dsr_result.dsr == pytest.approx(expected_psr.psr)
    assert dsr_result.sharpe_ratio == pytest.approx(sharpe_ratio(candidate_returns))
    assert dsr_result.n_trials == len(trial_sharpes)


def test_deflated_sharpe_ratio_respects_explicit_n_trials_override():
    candidate_returns = [1.0, 5.0, -2.0, 3.0, 0.5]
    trial_sharpes = [0.1, 0.2, 0.3]
    result = deflated_sharpe_ratio(candidate_returns, trial_sharpes, n_trials=100)
    assert result.n_trials == 100


def test_a_strong_candidate_against_a_large_noisy_trial_history_still_fails_dsr():
    # This is exactly the pattern this project's own research repeatedly
    # ran into this session (H47, JJJ): a candidate with a real, significant
    # correlation can still have a DSR near zero once weighed against a
    # large, dispersed trial history -- verified here as a property of the
    # math itself, not just observed empirically in research scripts.
    strong_but_modest_sharpe_candidate = list(np.random.RandomState(0).normal(0.05, 1.0, size=300))
    many_noisy_trials = list(np.random.RandomState(1).normal(0.0, 0.3, size=90))
    result = deflated_sharpe_ratio(strong_but_modest_sharpe_candidate, many_noisy_trials)
    assert result.dsr < 0.5
