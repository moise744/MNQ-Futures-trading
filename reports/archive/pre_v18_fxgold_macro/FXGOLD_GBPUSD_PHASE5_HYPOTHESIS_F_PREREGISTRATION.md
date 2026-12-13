# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis F Pre-Registration: FOMC Meeting-Tier Volatility Impact, Confirmation on the Track's Own Standard 2022-2024 Validation Window

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 6 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate — the third and final leg of the standard-window confirmation replication

Mirrors USD/JPY Hypothesis J (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_J_RESULTS.md`, NOT CONFIRMED —
wrong-signed) and EUR/USD Hypothesis F (`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_F_RESULTS.md`, NOT CONFIRMED
— correctly signed but underpowered, a materially different failure mode from USD/JPY's own) exactly, applied
to GBP/USD's own already-tested Hypothesis E construction (`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_E_RESULTS.md`,
NOT SUPPORTED overall but the **strongest** development-block result of the three-pair family, p=0.0116).

**Why this is a new hypothesis, not a re-specification of GBP/USD-E** (RESEARCH_RULES.md 0.19): identical reasoning to
the prior two hypotheses in this specific family — the entire pre-2021 period was already examined by
GBP/USD-E; only 2022-2024 is genuinely unseen, made accessible this session by
`scripts/extend_fomc_calendar_2021_2025.py`.

**Explicitly pre-registered before seeing this pair's own result**: the two already-completed legs of this
specific replication point in different directions (USD/JPY reversed outright; EUR/USD stayed correctly
signed but lost power) — no consistent prior is drawn from them for GBP/USD's own outcome (RESEARCH_RULES.md 0.12's
non-transfer principle applies exactly as strictly across this replication's own legs as across any other
cross-pair comparison in this track). Completing this three-pair picture is valuable regardless of which way
this specific result goes.

## 2. Mechanism, named participant, and sign — identical to GBP/USD-E, magnitude-only

Identical to GBP/USD-E's own §2 (itself cross-referencing USD/JPY-I) — not restated. Magnitude comparison, no
directional sign.

## 3. Why a single-gate design — identical reasoning to USD/JPY-J's and EUR/USD-F's own §2/§3

Not restated in full. The entire pre-2021 period (2008-2020) is already-examined data for this pair's own
Hypothesis E; only 2022-2024 is genuinely unseen. 2025-present remains this track's own reserved, untouched
holdout.

## 4. Construction — frozen, identical template to the prior two hypotheses in this family except the pair

SEP months = {3,6,9,12}; `reaction_ret = ln(GBPUSD_close[meeting+1]) − ln(GBPUSD_close[meeting−1])`;
`|reaction_ret|` compared via `block_bootstrap_difference(SEP_reactions, intermeeting_reactions,
block_size_a=1, block_size_b=1)`.

## 5. Sample period — 2022-01-01 to 2024-12-31 only

**Gate (single, decisive)**: 2022-01-01 → 2024-12-31 (24 meetings expected). α=0.05, one-tailed positive (SEP
mean > intermeeting mean).

- Gate fails → NOT CONFIRMED (as a confirmation of GBP/USD-E's own dev-block finding on this specific window).
- Gate passes → the mechanism is CONFIRMED on this track's own standard validation window for this pair —
  and, combined with GBP/USD-E's own already-strongest development-block result, would make GBP/USD the
  single most consistent pair for this mechanism across all three windows.

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_F_fomc_meeting_tier_standard_window_confirmation"`, phase 5, trial 6 of the
declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing, no
directional prediction. This result, whichever way it goes, does NOT retroactively change GBP/USD-E's own
frozen NOT SUPPORTED disposition (RESEARCH_RULES.md 0.7). The 2025-present reserved holdout remains untouched.
