# Hypothesis S — 2024 Out-of-Sample Validation Block Replication: Inconclusive, Not Disconfirming

**Not the 2025 one-shot holdout** — that remains untouched, reserved for a frozen, assembled strategy per
RESEARCH_RULES.md §0.8, and H_S is a single Phase 5-7 hypothesis, not an assembled strategy (Phase 9 has not happened).
The 2024 block is explicitly designated for exactly this use ("2024 as an out-of-sample validation block used
for policy/parameter selection") — direct precedent exists in this project's own history (Hypothesis N's
out-of-sample replication, trial 39).

## Method

H_S's exact frozen construction — 5.0-point buckets, 70% Value Area, non-overlapping bet clustering (≥5
trading days apart), same decision rule (significant AND material) — applied unchanged to 2024 data. No
parameter was adjusted after seeing this result; changing anything now would violate the same pre-registration
discipline that governs every other hypothesis in this project.

## Result

| | Development block (2020-2023) | 2024 validation block |
|---|---|---|
| n (effective bets) | 171 | 41 |
| Mean | +84.96 pts | +42.63 pts |
| p | 0.0044 | **0.4504** |
| Significant | Yes | **No** |
| CI | [+26.52, +142.66] | [−71.31, +154.94] |

**Same direction (positive), materially smaller sample (41 vs. 171 — one year of data produces roughly a
quarter as many qualifying events as four years, as expected), and not statistically significant on its own.**
The 2024 confidence interval is wide enough to comfortably contain both zero and the original development-block
point estimate — this result does not distinguish between "the effect is real and this is a smaller, noisier
sample" and "the effect does not hold out of sample." It is genuinely inconclusive, not a clean replication and
not a clean disconfirmation.

## Interpretation

This is reported exactly as it is, without spinning it either direction (RESEARCH_RULES.md §6). It does not strengthen
H_S's case (a true replication would have needed comparable significance, and it does not have that). It does
not kill H_S either (the point estimate's sign and rough magnitude are consistent with the development-block
result, and the sample is simply too small to draw a strong conclusion on its own — the same "genuinely
inconclusive due to sample size, a limitation stated in advance" disposition this project gave Hypothesis F).

## Disposition

Logged as trial 46 (`H_S_2024_validation_replication`), `fold_or_split="2024 validation block"`. Does not
change H_S's own Phase 5 disposition (SUPPORTED on its own pre-registered development-block terms, DSR just
short of the strict bar) — this is additional evidence, held alongside that result, not a replacement for it.
Combined picture: a real, well-corrected development-block result; a ruled-out (not confirmed) explanation for
its one weak year; verified cost-robustness; and now an inconclusive, underpowered out-of-sample check. The
2025 holdout remains the one test that could move this further in either direction, and remains deliberately
untouched.
