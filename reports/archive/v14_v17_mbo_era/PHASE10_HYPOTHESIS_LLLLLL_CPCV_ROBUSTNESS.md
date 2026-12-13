# Phase 10 — Hypothesis LLLLLL (CBOE SKEW change → next-day MNQ direction): CPCV Robustness

**Status: budget-free Stage 2/Phase 10 diagnostic work (RESEARCH_RULES.md 0.14/0.20) on an already-closed hypothesis
(H_LLLLLL, NOT SUPPORTED per its own frozen 3-gate rule). Not a new hypothesis test, not logged against the
MNQ variant budget (167/175 used, 8 remaining, unaffected). Does not reopen or change H_LLLLLL's own frozen
disposition — this characterizes the already-computed pooled series, matching this project's own established
convention for a promising near-miss.**

## Why this exists

H_LLLLLL passed both dev-block gates cleanly (Gate 1: r=+0.0705, p=0.0330; Gate 2: mean=+17.60pt, p=0.0397)
but fell short on validation (r=+0.0613, p=0.3441) — correctly signed, with a point estimate close to the
dev-block figure, but underpowered on the smaller 240-day sample. This is the specific dev/validation shape
this project's own history treats as most likely to reflect a genuine, stable relationship rather than a
spurious or regime-specific one — checked here directly, not merely asserted.

## Method

Reused `load_daily_skew()`/`build_panel()` unchanged. Two independent robustness checks on the pooled
dev+validation panel (n=1,156):

- **Combinatorial path stability (CPCV)**: 8 chronological groups, all C(8,2)=28 possible 2-group
  combinations, each independently tested for correlation sign and significance via `block_bootstrap_
  correlation`.
- **Leave-one-calendar-month-out**: each of the 58 distinct calendar months in the combined sample excluded
  in turn, the remaining ~1,098-observation panel re-tested each time.

## Result — a genuinely strong, stable pattern

**Full pooled sample**: r=+0.0673, p=0.0210 — significant on its own.

**CPCV (28 paths)**: 27 of 28 (96.4%) stay correctly signed; 5 of 28 (17.9%) are both correctly signed AND
independently significant on their own quarter-sized sub-sample (~289 observations each) — a reasonable rate
given the reduced power of each individual path, not a red flag on its own.

**Leave-one-month-out (58 months)**: **all 58 of 58 (100%) stay both correctly signed AND independently
significant**, with the point estimate barely moving across every single exclusion (r range [+0.0593,
+0.0751] against a full-sample estimate of +0.0673) — no single month's removal comes close to flipping the
sign or breaking significance. This matches or exceeds the "genuinely stable" tier this project has previously
established for its own most robust pooled findings (e.g., the FOMC decision-vs-minutes family's own 100%
leave-one-out result).

## Interpretation

This materially strengthens, without reopening, the reading already offered in `PHASE5_HYPOTHESIS_LLLLLL_
RESULTS.md`: H_LLLLLL's own validation-block shortfall is best explained by genuine statistical power
limitation on a smaller sample, not by an unstable, fragile, or spuriously-pooled relationship. The underlying
SKEW-change-to-next-day-MNQ-direction relationship is broadly and consistently present across the full
combined 2020-2024 sample, at a level of internal stability comparable to this project's own strongest
findings — even though it did not, on its own, clear the pre-registered validation-block significance bar
required for a formal SUPPORTED disposition.

## What does not change

H_LLLLLL's own frozen NOT SUPPORTED disposition is unaffected (RESEARCH_RULES.md 0.7/0.20 — a robustness
characterization, not a re-test). Not logged against the MNQ variant budget. A genuinely well-motivated future
candidate — a fresh, independently pre-registered test of this same relationship once a longer MNQ validation
sample exists, or a cross-instrument replication on data this project already owns (XAU/USD) — is named as a
legitimate next step, not pursued here.
