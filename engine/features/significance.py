"""Significance testing for markout-shaped results.

RESEARCH_RULES.md 9.4: *"Trades are not independent observations. Block-aware or
clustering-aware evaluation; raw trade count is not effective sample
size."* Every hypothesis test run so far this cycle (idea #18, idea
#14/H22 -- `reports/PHASE5_H18_FLOW_PERSISTENCE_RESULTS.md`,
`reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`) reported bare point
estimates with no measure of whether an observed gap is distinguishable
from noise. This module closes that gap.

**Why a block bootstrap, not a naive one.** Markout-shaped observations
are not independent draws: a single sweep or flow burst can produce
several nearby fills/promotions whose forward outcomes are correlated
with each other (the same underlying market move drives all of them).
Resampling individual observations independently (an ordinary bootstrap)
would treat those correlated observations as if they were independent
evidence, understating the true uncertainty. The **moving block
bootstrap** resamples contiguous runs of observations, in their original
time order, instead of single points -- preserving short-range
autocorrelation structure without requiring a parametric model of it.

This is deliberately general-purpose over any time-ordered sequence of
floats -- usable for markout results, R(h), eta, VR, Kyle's lambda, or
any future feature's point estimates, not markout-specific.

`block_size` is never given a silent default: the caller must choose and
justify it (e.g. from a mechanism's own typical episode duration) --
there is no universally correct choice, and picking one without thinking
about it would defeat the purpose of this module.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class BootstrapResult:
    point_estimate: float
    ci_low: float
    ci_high: float
    p_value: float  # two-sided, H0: true value equals the tested null (0 unless stated otherwise)
    n_observations: int
    block_size: int
    n_bootstrap: int

    @property
    def significant_at_05(self) -> bool:
        return self.p_value < 0.05


def _block_bootstrap_means(arr: np.ndarray, block_size: int, n_bootstrap: int, rng: np.random.Generator) -> np.ndarray:
    n = len(arr)
    bs = min(block_size, n)
    n_blocks_needed = -(-n // bs)  # ceil division
    max_start = n - bs
    out = np.empty(n_bootstrap, dtype=float)
    for i in range(n_bootstrap):
        starts = rng.integers(0, max_start + 1, size=n_blocks_needed)
        resample = np.concatenate([arr[s : s + bs] for s in starts])[:n]
        out[i] = resample.mean()
    return out


def block_bootstrap_mean(
    values: list[float],
    block_size: int,
    n_bootstrap: int = 2000,
    confidence: float = 0.95,
    null_value: float = 0.0,
    seed: int = 0,
) -> BootstrapResult:
    """Moving block bootstrap CI and two-sided p-value for the mean of
    `values`, which must already be in their original time order (e.g.
    sorted by fill timestamp) -- block resampling only preserves
    autocorrelation structure if the input ordering is meaningful.

    `seed` defaults to a fixed value (not random) so that re-running the
    exact same test reproduces the exact same confidence interval and
    p-value, per RESEARCH_RULES.md's reproducibility requirement -- pass an
    explicit seed only if deliberately checking sensitivity to it.
    """
    if block_size < 1:
        raise ValueError("block_size must be >= 1")
    n = len(values)
    if n == 0:
        raise ValueError("no observations to bootstrap")
    arr = np.asarray(values, dtype=float)
    point_estimate = float(arr.mean())
    effective_block_size = min(block_size, n)

    rng = np.random.default_rng(seed)
    boot_means = _block_bootstrap_means(arr, effective_block_size, n_bootstrap, rng)

    alpha = 1 - confidence
    ci_low, ci_high = np.percentile(boot_means, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    p_value = min(
        1.0,
        2 * min(float(np.mean(boot_means <= null_value)), float(np.mean(boot_means >= null_value))),
    )

    return BootstrapResult(
        point_estimate=point_estimate,
        ci_low=float(ci_low),
        ci_high=float(ci_high),
        p_value=p_value,
        n_observations=n,
        block_size=effective_block_size,
        n_bootstrap=n_bootstrap,
    )


def block_bootstrap_difference(
    values_a: list[float],
    values_b: list[float],
    block_size_a: int,
    block_size_b: int,
    n_bootstrap: int = 2000,
    confidence: float = 0.95,
    seed: int = 0,
) -> BootstrapResult:
    """Same idea, for the DIFFERENCE of two independent samples' means
    (mean(a) - mean(b)) -- e.g. sticky vs. pulled response, or
    conditional vs. unconditional. Each sample is block-bootstrapped
    independently (they are different, unpaired observations, e.g. two
    disjoint classification cohorts on the same day), and the i-th
    bootstrap draw's difference pairs the i-th draw from each sample.
    """
    if block_size_a < 1 or block_size_b < 1:
        raise ValueError("block sizes must be >= 1")
    if len(values_a) == 0 or len(values_b) == 0:
        raise ValueError("both samples must be non-empty")
    arr_a = np.asarray(values_a, dtype=float)
    arr_b = np.asarray(values_b, dtype=float)
    point_estimate = float(arr_a.mean() - arr_b.mean())

    rng = np.random.default_rng(seed)
    boot_a = _block_bootstrap_means(arr_a, min(block_size_a, len(arr_a)), n_bootstrap, rng)
    boot_b = _block_bootstrap_means(arr_b, min(block_size_b, len(arr_b)), n_bootstrap, rng)
    boot_diff = boot_a - boot_b

    alpha = 1 - confidence
    ci_low, ci_high = np.percentile(boot_diff, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    p_value = min(1.0, 2 * min(float(np.mean(boot_diff <= 0)), float(np.mean(boot_diff >= 0))))

    return BootstrapResult(
        point_estimate=point_estimate,
        ci_low=float(ci_low),
        ci_high=float(ci_high),
        p_value=p_value,
        n_observations=len(values_a) + len(values_b),
        block_size=max(min(block_size_a, len(arr_a)), min(block_size_b, len(arr_b))),
        n_bootstrap=n_bootstrap,
    )


def block_bootstrap_correlation(
    xs: list[float],
    ys: list[float],
    block_size: int,
    n_bootstrap: int = 2000,
    confidence: float = 0.95,
    seed: int = 0,
) -> BootstrapResult:
    """Block bootstrap CI and two-sided p-value (H0: correlation = 0) for
    the Pearson correlation between two PAIRED, equal-length, already-
    time-ordered series -- e.g. a fast estimator's reading at time t
    paired with a slow estimator's reading at time t + horizon
    (reports/PHASE4_Q23_ESTIMATION_LAG_PREREGISTRATION.md).

    Unlike `block_bootstrap_difference` (which resamples two
    *independent* samples, each with its own block starts), this
    resamples matched blocks of (x, y) pairs *together* -- the same
    randomly-drawn start indices are applied to both series on every
    bootstrap draw, preserving whatever lead-lag relationship exists
    between them. Correlation is a property of the joint relationship,
    not of either marginal alone; resampling the two series
    independently would destroy the very pairing being tested and
    silently bias the estimate toward zero.
    """
    if len(xs) != len(ys):
        raise ValueError("xs and ys must be the same length (paired observations)")
    n = len(xs)
    if n < 2:
        raise ValueError("need at least 2 paired observations")
    if block_size < 1:
        raise ValueError("block_size must be >= 1")
    x_arr = np.asarray(xs, dtype=float)
    y_arr = np.asarray(ys, dtype=float)
    if np.std(x_arr) == 0 or np.std(y_arr) == 0:
        raise ValueError("correlation is undefined when one series is constant")
    point_estimate = float(np.corrcoef(x_arr, y_arr)[0, 1])
    bs = min(block_size, n)

    rng = np.random.default_rng(seed)
    n_blocks_needed = -(-n // bs)  # ceil division
    max_start = n - bs
    boot_corrs = np.empty(n_bootstrap, dtype=float)
    for i in range(n_bootstrap):
        starts = rng.integers(0, max_start + 1, size=n_blocks_needed)
        x_resample = np.concatenate([x_arr[s : s + bs] for s in starts])[:n]
        y_resample = np.concatenate([y_arr[s : s + bs] for s in starts])[:n]
        if np.std(x_resample) == 0 or np.std(y_resample) == 0:
            boot_corrs[i] = 0.0
        else:
            boot_corrs[i] = np.corrcoef(x_resample, y_resample)[0, 1]

    alpha = 1 - confidence
    ci_low, ci_high = np.percentile(boot_corrs, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    p_value = min(
        1.0,
        2 * min(float(np.mean(boot_corrs <= 0)), float(np.mean(boot_corrs >= 0))),
    )

    return BootstrapResult(
        point_estimate=point_estimate,
        ci_low=float(ci_low),
        ci_high=float(ci_high),
        p_value=p_value,
        n_observations=n,
        block_size=bs,
        n_bootstrap=n_bootstrap,
    )


def ordered_values_for_horizon(pool: list, label: str) -> list[float]:
    """Extract resolved values for one horizon from a pool of completed
    `engine.features.markout.PendingMarkout`-shaped objects (anything
    with `.fill_ts` and `.results`), sorted into fill-time order --
    required for the block bootstrap above to preserve real
    autocorrelation structure rather than an arbitrary iteration order.
    """
    ordered = sorted(pool, key=lambda pm: pm.fill_ts)
    return [pm.results[label] for pm in ordered if pm.results.get(label) is not None]
