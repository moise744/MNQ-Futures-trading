"""Probabilistic Sharpe Ratio (PSR) and Deflated Sharpe Ratio (DSR),
per Bailey & Lopez de Prado -- RESEARCH_RULES.md 0.5's own required standard
("Report PSR first, then DSR... where multiple variants are compared").

This module did not exist anywhere in the shared engine before this
addition (checked via a full-repo grep for existing PSR/DSR code -- none
found) despite being a named, non-negotiable requirement since early in
this project's history; individual reports computed ad hoc versions by
hand rather than through a shared, tested module. Built here as
data-agnostic, reusable across both tracks (RESEARCH_RULES.md 0.11), operating
purely on a return series and a trial-level Sharpe-ratio list -- no
XAU/USD- or MNQ-specific assumptions.

PSR answers: given the estimated Sharpe ratio's own sampling uncertainty
(corrected for skewness/kurtosis, not assuming Normal returns), what is
the probability the TRUE Sharpe ratio exceeds a stated benchmark (usually
0)? DSR extends this by replacing the naive benchmark (0) with the
EXPECTED MAXIMUM Sharpe ratio achievable by chance alone across N
independent trials -- the correct benchmark once "we tried N things and
report the best one" is acknowledged (RESEARCH_RULES.md 0.5's multiple-testing
correction, made concrete).
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from scipy.stats import norm


def sharpe_ratio(returns: list[float], periods_per_year: float | None = None) -> float:
    """Per-period Sharpe ratio (mean / std of the given return series),
    optionally annualized by periods_per_year (e.g. 252 for daily bets,
    12 for monthly). No annualization by default -- callers must state
    the horizon their own returns represent (RESEARCH_RULES.md 0.5's per-hypothesis
    stated-horizon discipline)."""
    arr = np.asarray(returns, dtype=float)
    if arr.std(ddof=1) == 0:
        raise ValueError("Sharpe ratio undefined: zero-variance return series")
    sr = arr.mean() / arr.std(ddof=1)
    if periods_per_year is not None:
        sr *= math.sqrt(periods_per_year)
    return float(sr)


@dataclass(frozen=True)
class PSRResult:
    sharpe_ratio: float
    benchmark_sharpe: float
    n_observations: int
    skewness: float
    kurtosis: float
    psr: float  # probability the TRUE Sharpe exceeds benchmark_sharpe


def probabilistic_sharpe_ratio(returns: list[float], benchmark_sharpe: float = 0.0) -> PSRResult:
    """Bailey & Lopez de Prado's PSR, correcting for non-Normal returns
    (skewness, kurtosis) and finite-sample uncertainty -- never assumes
    Normality, which a naive t-stat on the Sharpe ratio silently does."""
    arr = np.asarray(returns, dtype=float)
    n = len(arr)
    if n < 3:
        raise ValueError("need at least 3 observations for skew/kurtosis-corrected PSR")
    sr = sharpe_ratio(returns)
    skew = float(pd_skew(arr))
    kurt = float(pd_kurtosis(arr))  # excess kurtosis (Normal = 0, matching the PSR formula's own convention)

    denom = math.sqrt(1 - skew * sr + ((kurt) / 4) * sr ** 2)
    if denom <= 0:
        raise ValueError("PSR denominator non-positive -- return series too pathological to evaluate")
    z = (sr - benchmark_sharpe) * math.sqrt(n - 1) / denom
    psr = float(norm.cdf(z))

    return PSRResult(sharpe_ratio=sr, benchmark_sharpe=benchmark_sharpe, n_observations=n,
                      skewness=skew, kurtosis=kurt, psr=psr)


def pd_skew(arr: np.ndarray) -> float:
    n = len(arr)
    m = arr.mean()
    s = arr.std(ddof=1)
    if s == 0:
        return 0.0
    return float((n / ((n - 1) * (n - 2))) * np.sum(((arr - m) / s) ** 3))


def pd_kurtosis(arr: np.ndarray) -> float:
    """Excess kurtosis (Normal = 0), sample-corrected."""
    n = len(arr)
    m = arr.mean()
    s = arr.std(ddof=1)
    if s == 0 or n < 4:
        return 0.0
    g2 = (n * (n + 1) / ((n - 1) * (n - 2) * (n - 3))) * np.sum(((arr - m) / s) ** 4) \
        - (3 * (n - 1) ** 2) / ((n - 2) * (n - 3))
    return float(g2)


@dataclass(frozen=True)
class DSRResult:
    sharpe_ratio: float
    n_trials: int
    expected_max_sharpe_under_null: float
    psr_result: PSRResult
    dsr: float  # PSR evaluated against the expected-max-under-null benchmark


EULER_MASCHERONI = 0.5772156649


def expected_max_sharpe_under_null(trial_sharpe_ratios: list[float], n_trials: int | None = None) -> float:
    """Bailey & Lopez de Prado's closed-form estimate of the expected
    maximum Sharpe ratio achievable by chance alone across N independent
    trials, given the VARIANCE of Sharpe ratios actually observed across
    those trials (a proxy for the trials' own dispersion under the null).
    `n_trials` defaults to len(trial_sharpe_ratios) if not given
    separately (e.g. when some trials lack a usable Sharpe estimate but
    the true trial count is still known)."""
    arr = np.asarray(trial_sharpe_ratios, dtype=float)
    n = n_trials if n_trials is not None else len(arr)
    if n < 2:
        raise ValueError("need at least 2 trials to estimate expected-max-under-null")
    sigma_sr = float(arr.std(ddof=1))
    if sigma_sr == 0:
        return 0.0
    term1 = (1 - EULER_MASCHERONI) * norm.ppf(1 - 1.0 / n)
    term2 = EULER_MASCHERONI * norm.ppf(1 - 1.0 / (n * math.e))
    return sigma_sr * (term1 + term2)


def deflated_sharpe_ratio(candidate_returns: list[float], trial_sharpe_ratios: list[float],
                           n_trials: int | None = None) -> DSRResult:
    """DSR for one candidate's own return series, deflating against the
    expected-maximum-Sharpe-under-the-null computed from the FULL set of
    trial Sharpe ratios actually attempted (including the candidate's own,
    if it is a member of that set -- the standard, conservative
    convention: the candidate does not get to exclude itself from the
    trial population it was selected from)."""
    sr0 = expected_max_sharpe_under_null(trial_sharpe_ratios, n_trials=n_trials)
    psr_result = probabilistic_sharpe_ratio(candidate_returns, benchmark_sharpe=sr0)
    n = n_trials if n_trials is not None else len(trial_sharpe_ratios)
    return DSRResult(sharpe_ratio=psr_result.sharpe_ratio, n_trials=n,
                      expected_max_sharpe_under_null=sr0, psr_result=psr_result, dsr=psr_result.psr)
