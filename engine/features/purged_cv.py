"""Purged, embargoed walk-forward cross-validation for the OHLCV corpus split.

RESEARCH_RULES.md 0.5 requires purged, embargoed CV for any train/test split using
overlapping-window features or labels -- non-negotiable regardless of
modeling technique (rules, statistical, or ML). RESEARCH_RULES.md 0.8's provisional
corpus split (2020-2023 development, walk-forward; 2024 out-of-sample
validation; 2025 one-shot holdout) is annual-block-shaped, not the k-fold
shape AFML's own `PurgedKFold` examples assume (AFML Ch.7 -- see
`PHASE1_KNOWLEDGE_MAP.md` candidate #19, "design how purge/embargo maps onto
this project's already-provisional walk-forward corpus split ... Ch.7's own
examples are k-fold-shaped, not walk-forward-shaped, so this needs explicit
Phase 2/3 design work, not a direct port"). This module is that design work.

**The purge/embargo mechanics are the same at any chronological split
boundary**, whether it's a walk-forward fold inside 2020-2023, the
2023/2024 development-to-validation boundary, or the 2024/2025
validation-to-holdout boundary -- so `apply_purge_and_embargo` below is used
identically at all three, not just inside the development block.

- **PURGE**: drop training observations whose label determination window
  [t_i, t_i + label_horizon) overlaps the test period's start. A label
  computed partly from information inside the test window has leaked
  information about the test period, even though the observation's own
  timestamp is technically "before" it (AFML Ch.4's concurrency/overlap
  definition, reused directly by AFML Ch.7 for this exact purpose).
- **EMBARGO**: additionally drop a buffer of training observations
  immediately AFTER the test period, to catch feature-side serial
  correlation purging alone misses (AFML Ch.7).

**`label_horizon_days` has no default, deliberately, for the same reason
`engine.features.significance`'s `block_size` never defaults**: it depends
entirely on whichever labeling scheme Phase 5 eventually validates (e.g. a
triple-barrier's max holding period). No labeling scheme exists yet --
supplying a silent default here would misrepresent a Phase 5 research
decision as already made. Callers must pass the value their specific
label's own maximum determination window actually requires, computed at
the time a real labeling scheme exists.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta


@dataclass(frozen=True)
class WalkForwardFold:
    fold_id: int
    train_start: date   # inclusive
    train_end: date     # exclusive
    test_start: date    # inclusive
    test_end: date       # exclusive


def generate_annual_expanding_folds(dev_years: list[int]) -> list[WalkForwardFold]:
    """Expanding-window, annual-block walk-forward folds over the
    development years (RESEARCH_RULES.md 0.8's provisional `["2020","2021","2022",
    "2023"]`). Fold i trains on every year before dev_years[i] and tests on
    dev_years[i] itself -- e.g. for [2020,2021,2022,2023]: (train 2020, test
    2021), (train 2020-2021, test 2022), (train 2020-2022, test 2023).
    `dev_years` must be given in ascending, contiguous order; the first year
    has no fold of its own (nothing precedes it to train on).
    """
    if len(dev_years) < 2:
        raise ValueError("need at least 2 development years to form one walk-forward fold")
    if dev_years != sorted(dev_years) or any(b - a != 1 for a, b in zip(dev_years, dev_years[1:])):
        raise ValueError("dev_years must be ascending and contiguous")
    folds = []
    for i in range(1, len(dev_years)):
        folds.append(WalkForwardFold(
            fold_id=i,
            train_start=date(dev_years[0], 1, 1),
            train_end=date(dev_years[i], 1, 1),
            test_start=date(dev_years[i], 1, 1),
            test_end=date(dev_years[i] + 1, 1, 1),
        ))
    return folds


def purge_zone(test_start: date, label_horizon_days: int) -> tuple[date, date]:
    """[lo, hi) range of training dates to drop because their label window
    would extend into the test period. `label_horizon_days` is the maximum
    number of calendar days a label's own determination window can span
    (e.g. a triple-barrier's max holding period, converted from bars to
    calendar days for whatever bar frequency is in use)."""
    if label_horizon_days < 0:
        raise ValueError("label_horizon_days must be >= 0")
    return (test_start - timedelta(days=label_horizon_days), test_start)


def embargo_zone(test_end: date, embargo_days: int) -> tuple[date, date]:
    """[lo, hi) range of post-test-period training dates to drop, per
    AFML Ch.7's embargo step. `embargo_days` has no default here either --
    AFML's own heuristic (embargo width as a small fraction, e.g. ~1%, of
    the total sample) is a starting point to size it FROM once the actual
    per-fold sample size is known, not a value to hardcode blindly; see
    `reports/PHASE2_SPLIT_DESIGN_AND_VARIANT_BUDGET.md` for the worked
    calculation against this project's actual corpus size."""
    if embargo_days < 0:
        raise ValueError("embargo_days must be >= 0")
    return (test_end, test_end + timedelta(days=embargo_days))


def apply_purge_and_embargo(
    train_dates: list[date],
    test_start: date,
    test_end: date,
    label_horizon_days: int,
    embargo_days: int,
) -> list[date]:
    """The full purge+embargo filter: drop any date inside the test window
    itself (defensive -- a correctly constructed train set shouldn't
    contain test dates, but this must not silently trust that), the purge
    zone before the test window, or the embargo zone after it. Returns the
    surviving training dates, in their original relative order."""
    p_lo, p_hi = purge_zone(test_start, label_horizon_days)
    e_lo, e_hi = embargo_zone(test_end, embargo_days)
    return [
        d for d in train_dates
        if not (p_lo <= d < p_hi)
        and not (e_lo <= d < e_hi)
        and not (test_start <= d < test_end)
    ]


def purge_embargo_diagnostic_k_to_t(
    fold_results: list[float],
    fold_sizes: list[int],
) -> dict:
    """AFML Ch.7's own falsifiable check that purge/embargo actually
    eliminated leakage (candidate #18, `PHASE1_KNOWLEDGE_MAP.md`):
    performance should stop improving as the number of folds k -> T (more,
    smaller folds); if it keeps climbing, that itself is evidence of
    residual leakage. This is a diagnostic to run once real fold-level
    results exist (Phase 5+), not something computable from the split
    design alone -- included here so the check has a home next to the
    splitter it validates, not scattered into per-hypothesis scripts.

    `fold_results` -- one performance statistic (e.g. Sharpe ratio) per
    fold, in order of increasing fold count/decreasing fold size.
    `fold_sizes` -- the corresponding per-fold training sample size.
    Returns the Spearman-style monotonicity check: whether results trend
    upward as fold_sizes shrink (k grows) -- a warning sign, not upward as
    fold_sizes grow, which would be the benign direction.
    """
    if len(fold_results) != len(fold_sizes) or len(fold_results) < 2:
        raise ValueError("need matched, >=2 fold_results/fold_sizes to run this diagnostic")
    pairs = sorted(zip(fold_sizes, fold_results), key=lambda p: -p[0])  # largest folds (smallest k) first
    increasing_as_k_grows = all(b >= a for a, b in zip([r for _, r in pairs], [r for _, r in pairs][1:]))
    return {
        "n_folds": len(fold_results),
        "monotonic_increase_as_k_grows": increasing_as_k_grows,
        "interpretation": (
            "WARNING: performance strictly increases as fold count grows (fold size shrinks) -- "
            "consistent with residual leakage, per AFML Ch.7's diagnostic. Investigate before trusting results."
            if increasing_as_k_grows else
            "No monotonic increase as k grows -- no evidence of residual leakage from this diagnostic alone "
            "(a necessary, not sufficient, check)."
        ),
    }
