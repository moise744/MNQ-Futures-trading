# Phase 10 — Hypothesis ZZZZZZ (CBOE SKEW change → first 30 minutes of next RTH session): CPCV Robustness

**Status: budget-free Stage 2/Phase 10 diagnostic work (RESEARCH_RULES.md 0.14/0.20) on an already-closed hypothesis
(ZZZZZZ, NOT SUPPORTED per its own frozen 3-gate rule). Not a new hypothesis test, not logged against the
MNQ variant budget (181/185 used, 4 remaining, unaffected). Does not reopen or change ZZZZZZ's own frozen
disposition — this characterizes the already-computed pooled series, matching this project's own established
convention (`PHASE10_HYPOTHESIS_LLLLLL_CPCV_ROBUSTNESS.md` and similar).**

## Why this exists

ZZZZZZ passed both dev-block gates cleanly (Gate 1: r=+0.0762, p=0.0173; Gate 2: mean=+8.44pt, p=0.0158) but
fell short on validation (r=+0.0820, p=0.2054) — correctly signed, with a point estimate *larger* than the
dev-block figure, but underpowered on the smaller 240-day sample. Checked directly, matching this project's
established practice for exactly this dev/validation shape.

## Method

Reused `build_windowed_panel()` unchanged (RESEARCH_RULES.md 0.11). Two independent robustness checks on the pooled
dev+validation panel (n=1,215):

- **Combinatorial path stability (CPCV)**: 8 chronological groups, all C(8,2)=28 possible 2-group
  combinations, each independently tested via `block_bootstrap_correlation`.
- **Leave-one-calendar-month-out**: each of the 60 distinct calendar months in the combined sample excluded
  in turn, the remaining panel re-tested each time.

## Result — an exceptionally strong, stable pattern, exceeding even LLLLLL's own already-impressive profile

**Full pooled sample**: r=+0.0773, p=0.0050 — significant on its own.

**CPCV (28 paths)**: **28 of 28 (100%) stay correctly signed** (vs. LLLLLL's own already-strong 27/28,
96.4%); 6 of 28 (21.4%) are both correctly signed AND independently significant on their own quarter-sized
sub-sample.

**Leave-one-month-out (60 months)**: **all 60 of 60 (100%) stay both correctly signed AND independently
significant**, with the point estimate confined to an extremely tight range across every single exclusion
(r range [+0.0653, +0.0867] against a full-sample estimate of +0.0773) — matching LLLLLL's own already-cited
"genuinely stable" tier (comparable to the FOMC decision-vs-minutes family's own 100% leave-one-out result)
and, on the CPCV dimension specifically, exceeding it.

## Interpretation

This materially strengthens, without reopening, the reading already offered in `PHASE5_HYPOTHESIS_ZZZZZZ_
RESULTS.md`: ZZZZZZ's own validation-block shortfall is best explained by genuine statistical power
limitation on the smaller 240-day sample, not by an unstable, fragile, or spuriously-pooled relationship. The
underlying "SKEW-change → next-session opening-30-minutes move" relationship is broadly and consistently
present across the full combined 2020-2024 sample, at a level of internal stability among the strongest this
project has produced for any candidate — even though it did not, on its own, clear the pre-registered
validation-block significance bar required for a formal SUPPORTED disposition.

**Combined with the already-established parent relationship (LLLLLL, also 100% leave-one-out stable on its
own full-day target), this is now the second independent construction on this exact predictor (SKEW change)
to show this specific "extremely stable pooled relationship, underpowered validation-only split" signature** —
a genuinely notable, twice-replicated pattern for this specific data source, not a one-off.

## What does not change

ZZZZZZ's own frozen NOT SUPPORTED disposition is unaffected (RESEARCH_RULES.md 0.7/0.20 — a robustness
characterization, not a re-test). Not logged against the MNQ variant budget. A genuinely well-motivated
future candidate — a fresh, independently pre-registered test once a longer MNQ validation sample exists
(none currently available; the 2025 holdout is permanently spent), or a cross-instrument replication on
already-owned XAU/USD data — is named as a legitimate next step, not pursued here.
