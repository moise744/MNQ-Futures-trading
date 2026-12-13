# Phase 5 — Hypothesis OOOOO Results: University of Michigan Consumer Sentiment — Growth/Risk-Appetite
Channel on MNQ

**Result: NOT SUPPORTED — wrong-signed, weak, a clean uninformative null.** Executed exactly as pre-registered
in `reports/PHASE5_HYPOTHESIS_OOOOO_PREREGISTRATION.md`; no definition or threshold was changed after seeing
output. Full script: `scripts/phase5_hypothesis_ooooo_umcsent_growth_channel.py`.

## 1. What was tested

Month-over-month UMCSENT (University of Michigan Consumer Sentiment) change against MNQ's own forward monthly
log return, predicting a **positive** relationship via a consumption/risk-appetite channel — a single,
non-conflicting predicted direction (unlike CFNAI's own disclosed dual-channel ambiguity, Hypothesis MMMMM,
this same round).

## 2. Result

| Gate | n | r | p (one-tailed, positive) | vs. predicted sign |
|---|---|---|---|---|
| **Dev (2020-2023)** | 48 | **−0.1557** | **0.8546** | Wrong-signed |

Gate 1 failed on both the sign and significance legs; validation was correctly never touched. The effect is
weak (r=−0.1557, two-tailed equivalent ≈0.29) — genuinely uninformative rather than a decisive wrong-signed
rejection (contrast with Hypothesis NNNNN, this same round, whose own wrong sign was accompanied by a
near-significant magnitude).

## 3. Interpretation

**No detectable relationship between consumer sentiment changes and MNQ's own forward monthly return at this
sample size.** Unlike CFNAI (a broad hard-data composite), UMCSENT is a forward-looking survey — its own
month-over-month change carries substantial idiosyncratic survey noise, plausibly diluting any genuine
underlying signal at this small (n=48) monthly sample. This trial's own honest conclusion is a null result,
not evidence the growth/risk-appetite channel is false — the sample is simply too small and the predictor too
noisy at this resolution to draw a confident conclusion either way.

## 4. Disposition and next steps

**H_OOOOO is closed** at this specification. No further threshold or lag adjustment is warranted in response
to this weak, uninformative result (RESEARCH_RULES.md 0.7/0.21) — a genuinely different construction (e.g., UMCSENT's
own raw level rather than its month-over-month change, or a longer sample once more MNQ history becomes
available) would be a distinct, separately-motivated future candidate, not pursued here.

## 5. Variant budget

1 trial logged (`H_OOOOO_umcsent_growth_risk_channel_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 144/155.**
