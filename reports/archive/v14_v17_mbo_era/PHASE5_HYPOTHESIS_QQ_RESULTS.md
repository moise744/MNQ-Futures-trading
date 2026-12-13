# Phase 5 — Hypothesis QQ Results: Reverse Monday Effect, 2024 Validation Block — NOT SUPPORTED, borderline, directionally replicates

**Result: NOT SUPPORTED**, exactly per the frozen decision rule in `reports/PHASE5_HYPOTHESIS_QQ_PREREGISTRATION.md`.
Full console output and script: `scripts/phase5_hypothesis_qq_reverse_monday_2024.py`.

## 1. What was tested

52 Monday trading days in the 2024 validation block — genuinely untouched by Hypothesis PP's own 2020–2023
observation — mean daily return tested one-sided positive, per the pre-registered decision rule.

## 2. Result

| | n | mean | p (one-sided, positive) |
|---|---|---|---|
| PP (2020–2023 dev, Discovery-phase observation) | 205 | +29.37 pt | 0.0264 |
| **QQ (2024 validation, frozen pre-registered test)** | 52 | **+36.70 pt** | **0.0772** |

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** — p=0.0772 misses the 0.05 threshold. The
0.0264-vs-0.0772 shift is consistent with the ~4x smaller sample (52 vs 205 Mondays), not with a weaker effect —
the point estimate is actually **larger** on the out-of-sample year (+36.70 vs +29.37).

## 3. This is a materially stronger replication than most near-misses this continuation produced

Unlike Hypotheses GG and DD, whose promising in-sample results weakened or reversed sign under honest extension
(`PHASE5_MNQ_HUNT_CONTINUATION_SYNTHESIS_2026-08-13.md`), this pattern:
- **Replicates in direction** on data never used to generate the original observation.
- **Replicates (and exceeds) in magnitude** (+36.70 vs +29.37pt).
- **Stands out from other weekdays in the same independent sample** — 2024 Tue/Wed/Thu/Fri means are all smaller
  and non-significant (+10.97, +14.83, −3.46, +1.92), the same qualitative pattern PP found in 2020–2023.

This is directly comparable to Hypothesis T's own disposition (`PHASE5_HYPOTHESIS_T_RESULTS.md`) — a borderline
miss under its own frozen α=0.05 rule, correctly signed, consistent in magnitude with the Discovery-phase
estimate. Per the same standard applied there, this is closed as **NOT SUPPORTED, borderline** — not a clean
null, not elevated to a finding, an honest middle characterization.

## 4. Interpretation

**Established fact**: under this project's own pre-registered α=0.05 standard, the positive-Monday pattern does
not clear the bar on independent 2024 data. **Statistical evidence, stated with its actual uncertainty**: the
pattern is directionally and magnitude-consistent across two genuinely independent samples (2020–2023 and 2024),
which is meaningfully stronger evidence than a single-sample p=0.03 alone would be, even though neither sample
individually clears significance at the standard this project holds itself to combined here formally (no pooled
test was pre-registered, and pooling post-hoc after seeing both results would itself be a new multiple-testing
risk — not done).

**What is explicitly not being claimed**: this is not "supported," not a Category B/C edge, and the 2025 holdout
is deliberately **not** touched to chase this further — RESEARCH_RULES.md 0.8's one-shot holdout discipline reserves
that block for a final validated candidate, not an exploratory third look at a pattern that has not yet cleared
its own validation-block bar.

## 5. Disposition

**Closed as NOT SUPPORTED, borderline (RESEARCH_RULES.md 0.17 Category A, not Category B — the DSR/multiple-testing
correction this project applies project-wide has not been run on this specific pair of trials, and a single
borderline miss plus one significant-but-post-hoc-direction Discovery observation is not sufficient grounds for
a B classification).** Per RESEARCH_RULES.md 0.21, this is a case where "repeated failure" is not really an apt
description — this is a genuinely close, twice-directionally-consistent result — but the standing decision rule
was applied honestly rather than moved to fit the outcome. Not pursued further this session absent the owner's
own explicit direction, given the one-shot-holdout constraint above and the now very scarce remaining budget.

## 6. Variant budget

Trial logged: `hypothesis_id="H_QQ_reverse_monday_effect_2024_validation"`, trial_id 71, phase 5. Genuine MNQ
trial count now **68 of 75, 7 remaining.**
