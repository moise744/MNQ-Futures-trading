# Phase 5 — Hypothesis MMMMM Results: Chicago Fed National Activity Index (CFNAI) — Growth/Earnings Channel
on MNQ

**Result: NOT SUPPORTED — a clean, decisive null, wrong-signed and essentially exactly zero.** Executed
exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_MMMMM_PREREGISTRATION.md`; no definition or threshold
was changed after seeing output. Full script: `scripts/phase5_hypothesis_mmmmm_cfnai_growth_channel.py`.

## 1. What was tested

CFNAI's raw monthly level (month m) against MNQ's own forward monthly log return (month m+1), predicting a
**positive** relationship via the growth/earnings channel — explicitly distinguished in advance from the
already-tested-and-closed discount-rate channel (FFF/GGG/HHH/OOO/PPP family, all NOT SUPPORTED), and from the
FX & XAU/USD track's own CFNAI trials (which tested the discount-rate channel against FX pairs, not the
growth/earnings channel against an equity index).

## 2. Result

| Gate | n | r | p (one-tailed, positive) | vs. predicted sign |
|---|---|---|---|---|
| **Dev (2020-2023)** | 48 | **−0.0525** | **0.6384** | Wrong-signed |

**A clean, decisive null, not a near-miss.** The correlation is small in magnitude and points opposite the
predicted growth/earnings-channel direction, though far too weak to be read as evidence *for* the alternative
discount-rate channel either — this is best read as essentially no detectable relationship at this monthly
resolution and sample size, not a confidently-signed effect either way. Gate 1 failed on both the sign and
significance legs; validation was correctly never touched.

## 3. Interpretation

**MNQ shows no forward-predictive relationship to CFNAI under either the growth/earnings framing tested here
or the discount-rate framing already tested via DGS10/DFII10/DGS2 in the closed rates-channel family.** This
is a genuinely different outcome from the FX & XAU/USD track's own CFNAI finding (a strong dev-null/validation-
significant pooled pattern across all three FX pairs, later confirmed robust via jackknife) — but the FX
track's own CFNAI relationship was itself concentrated in a macro-anomalous 2022-2024 window and never passed
its own development-block gate either; this MNQ trial's dev-block result (n=48, spanning 2020-2023) is broadly
comparable in scope. The n=48 monthly sample is honestly modest by this project's own daily/weekly-resolution
standards, but the effect size itself (r=−0.05) gives no indication that a larger sample would meaningfully
change the conclusion — this is not read as a power-limited near-miss.

## 4. Disposition and next steps

**H_MMMMM is closed** at this specification. Per RESEARCH_RULES.md 0.7, this result does not license re-testing CFNAI
against MNQ under the opposite (discount-rate) sign in this same round — that channel is already substantially
covered by the closed FFF/GGG/HHH/OOO/PPP family. A genuinely different construction (e.g., CFNAI's own
month-over-month *change* rather than level, or a shorter/faster-cadence proxy for broad economic activity)
would be a distinct, separately-motivated future candidate, not pursued here.

## 5. Variant budget

1 trial logged (`H_MMMMM_cfnai_growth_channel_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 142/155.**
