# Phase 5 — Hypothesis OOOOO Pre-Registration: University of Michigan Consumer Sentiment — Growth/Risk-
Appetite Channel on MNQ

**Status: FROZEN before any result is seen (RESEARCH_RULES.md 0.20).** Trial 144 of the declared 155 (12 remaining
before this trial).

## 1. Novelty check (RESEARCH_RULES.md 0.22)

`data/external_macro/fred_umcsent.csv` is already owned (built for the FX & XAU/USD track's own Hypothesis
USD/JPY-HH, EUR/USD-DD, GBP/USD-EE — all tested against FX pairs' forward monthly returns via a discount-rate
channel). **A full report search (`grep -rl umcsent reports/PHASE5_HYPOTHESIS_*.md`) confirms UMCSENT has
never been tested against MNQ** — a genuinely new predictor for this instrument. Distinct in mechanism from
every predictor already tested on MNQ: the closed discount-rate-channel family (FFF/GGG/HHH/OOO/PPP) tested
yields/rates directly; CFNAI (Hypothesis MMMMM, this same round, NOT SUPPORTED) tested a broad hard-data
composite via a growth/earnings channel; UMCSENT is a forward-looking **survey** of consumer confidence, a
genuinely different data type (soft/expectational, not hard/realized data), tested here via a
consumption-and-risk-appetite channel.

## 2. Mechanism — growth/risk-appetite channel, single clearly-dominant framing (unlike CFNAI's dual channel)

Rising consumer sentiment signals stronger expected household consumption and, independently, reflects
household-level risk appetite/optimism about the broader economy — both plausibly translate into a stronger
forward outlook for consumer-spending-exposed and broadly risk-sensitive equities, including the Nasdaq-100.
**Unlike CFNAI (Hypothesis MMMMM, this round), where a discount-rate channel and a growth channel point in
opposite directions**, UMCSENT's own two component channels (consumption outlook, risk appetite) both point
the **same** way for an equity index — a cleaner, single-direction prediction, disclosed honestly as such.
**Predicted sign: POSITIVE** — rising sentiment predicts higher forward MNQ returns.

**Explicitly distinguished from the FX & XAU/USD track's own UMCSENT trials**: those tested a discount-rate
channel (rising sentiment → less Fed-cut urgency → stronger dollar) against FX pairs — a different mechanism
than the consumption/risk-appetite channel tested here, even though both predict the same numerical sign
direction for their own respective instruments (a coincidence of sign, not a shared mechanism).

## 3. Construction — frozen, mirroring the FX track's own already-established UMCSENT convention

- Predictor: `umcsent_change[m] = UMCSENT[m] − UMCSENT[m−1]` (month-over-month change, matching the FX track's
  own already-established convention for this exact series — reused per RESEARCH_RULES.md 0.11).
- Outcome: MNQ monthly close resampled via each calendar month's own last RTH trading-day close (reusing
  `build_monthly_closes` from Hypothesis MMMMM's own script, RESEARCH_RULES.md 0.11). `fwd_ret[m] = ln(close[m+1]) −
  ln(close[m])` — the return realized during month `m+1`, following month `m`'s own already-known sentiment
  change (avoiding lookahead).
- Statistical tool: Pearson correlation (`scipy.stats.pearsonr`), one-tailed positive, α=0.05.

## 4. Sample period and split

Dev block: 2020-01 to 2023-12 (48 monthly observations). Validation block: 2024-01 to 2024-12 (12
observations, thin, disclosed in advance as this project's own established limitation for monthly-cadence
MNQ trials). 2025 holdout untouched.

## 5. Decision rule

- Gate 1 (dev, n=48): r>0 AND p<0.05 → proceed to Gate 2. Otherwise NOT SUPPORTED, validation not touched.
- Gate 2 (validation, n=12): reported for transparency regardless of Gate 1's outcome; decisive only if Gate 1
  passes first.
- Both pass → SUPPORTED at the raw-edge level only (RESEARCH_RULES.md 0.2).

## 6. Self-test plan (before any real-data result is seen)

Reuses `build_monthly_closes` (already verified via MMMMM's own self-test) unchanged. A new self-test verifies:
(a) `umcsent_change` is correctly computed as a first difference, not a raw level; (b) the fwd_ret alignment
uses month m's sentiment change against month m+1's realized return, not month m's own contemporaneous return;
(c) a synthetic positively-correlated series is detected as significant.

## 7. Variant-budget logging

`hypothesis_id="H_OOOOO_umcsent_growth_risk_channel_mnq"`, phase 5, `dev_2020_2023_then_validation_2024`.
Trial 144 of 155.
