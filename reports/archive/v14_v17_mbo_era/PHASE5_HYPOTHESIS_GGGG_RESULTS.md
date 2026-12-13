# MNQ Phase 5 — Hypothesis GGGG Results: NOT SUPPORTED — Dev Gates Passed, Validation Decisively Reversed

**Result: NOT SUPPORTED. Both dev-block gates passed, but the validation block (2024) not only failed to
confirm the effect — it reversed it, significantly, in the wrong direction.** Executed exactly as pre-registered
in `reports/PHASE5_HYPOTHESIS_GGGG_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_gggg_lunch_hour_thrust_bar.py`.

## 1. Result

**Dev block (2020-2023), lunch-hour (12:00–13:00 ET) thrust-bar candidates**:

| Metric | Value |
|---|---|
| Lunch-hour candidates generated | 6,153 |
| Frozen top-decile range-ratio threshold | 1.508 |
| Qualifying (sequential) trades | 616 |
| Gate 1 (correlation, range_ratio vs. trade_return) | **r=+0.0612, p=0.0060** |
| Gate 2 (mean) | **+0.5990pt** — clears the 0.5pt floor |
| Stop-hit rate | 48.2% |

**Gate 1: PASSES.** **Gate 2: PASSES** — a materially different signature from SSS's own full-session
exact-zero null (r=+0.0001, p=0.9970), consistent with the pre-registration's own motivating idea that pooling
across liquidity regimes was diluting a real, localized lunch-hour effect.

**Validation block (2024), same frozen threshold**:

| Metric | Value |
|---|---|
| Lunch-hour candidates generated | 1,547 |
| Qualifying (sequential) trades | 170 |
| Gate 1 (correlation) | **r=−0.1436, p=0.0100** |
| Gate 2 (mean) | **−1.3324pt** — well short of the floor, and negative |
| Stop-hit rate | 51.8% |

**Gate 3: FAILS decisively** — not merely non-significant, but significantly **wrong-signed** on 2024 data:
the correlation flips from a small positive (p=0.006) on dev to a larger negative (p=0.010) on validation. Per
the pre-registered rule, all three gates are required; NOT SUPPORTED.

## 2. Interpretation

**This is a genuine, informative dev-pass/validation-reversal — not the same failure mode as Hypothesis
AAAA's own overfitting near-miss** (which passed dev cleanly then failed validation with a non-significant,
merely-diminished effect). Here the validation-block relationship is itself statistically significant, in the
*opposite* direction from dev — a stronger, more decisive form of non-replication. The pre-registration's own
motivating idea (that thin lunch-hour liquidity should make a genuine thrust bar more informative) is not
supported by this result: whatever produced the dev-block's own small positive correlation did not generalize
to 2024, and if anything the reverse pattern was somewhat present there. Per RESEARCH_RULES.md 0.7, this reversed
validation-block finding is disclosed as-is, not acted upon or repackaged as a new claim.

**A useful negative result for the "reversal-after-momentum" thread this session has been tracking**: unlike
VVV/YYY/CCCC (decisively wrong-signed across the *entire* dev block, at very large samples), GGGG's own
dev-block result was positively signed and passed its own gates — the instability shows up specifically
*between* dev and validation, not within dev alone. This is a different, and arguably more concerning, failure
mode for any future session considering this specific construction further: it suggests the lunch-hour
range-ratio/continuation relationship, if it exists at all, is not stable enough across time periods to trust,
independent of whether the pooled full-session version (SSS) or the lunch-hour-restricted version (GGGG) is
used.

## 3. Disposition

Closed, NOT SUPPORTED. Not chased with a different session window, threshold, or hold time in the same trial.

## 4. Variant budget

MNQ trial, spending 1 of 6 remaining. **MNQ track: 110 of 115 used, 5 remaining.**
