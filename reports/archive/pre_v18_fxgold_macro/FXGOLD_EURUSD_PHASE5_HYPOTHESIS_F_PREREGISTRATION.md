# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis F Pre-Registration: FOMC Meeting-Tier Volatility Impact, Confirmation on the Track's Own Standard 2022-2024 Validation Window

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 6 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to USD/JPY-J and EUR/USD-E

Mirrors USD/JPY Hypothesis J's own design exactly (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_J_PREREGISTRATION.md`
/ `_RESULTS.md`, NOT CONFIRMED — wrong-signed on 2022-2024), applied to EUR/USD's own already-tested Hypothesis
E construction (`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_E_RESULTS.md`, NOT SUPPORTED overall but a genuine
partial replication of USD/JPY-I: development block significant and closely matching USD/JPY-I's own effect
size, validation block 2017-2020 correctly signed but not significant).

**Why this is a new hypothesis, not a re-specification of EUR/USD-E** (RESEARCH_RULES.md 0.19): identical reasoning to
USD/JPY-J's own §1/§2 — the entire pre-2021 period was already examined by EUR/USD-E (both as its dev and
validation blocks); the only genuinely unseen data is 2022-2024, made accessible for the first time this
session by `scripts/extend_fomc_calendar_2021_2025.py`'s own verified extension of the FOMC-date corpus to
2008-2026.

**Explicitly pre-registered before seeing this pair's own result**: USD/JPY's own 2022-2024 result (wrong-
signed, NOT CONFIRMED) is not assumed to predict EUR/USD's own outcome on the identical window (RESEARCH_RULES.md
0.12's non-transfer principle) — though the plausible mechanism offered for USD/JPY's own failure (2022-2024's
own anomalous, intermeeting-decisions-became-unusually-consequential character) is a market-wide US-monetary-
policy phenomenon, not JPY-specific, so a weak, disclosed prior is that EUR/USD might show a similar pattern —
stated as a prior, not a claim, and not used to alter this hypothesis's own construction or decision rule.

## 2. Mechanism, named participant, and sign — identical to EUR/USD-E, magnitude-only

Identical to EUR/USD-E's own §2 (itself cross-referencing USD/JPY-I) — not restated. Magnitude comparison, no
directional sign.

## 3. Why a single-gate design — identical reasoning to USD/JPY-J's own §2

Not restated in full. The entire pre-2021 period (2008-2020) is already-examined data for this pair's own
Hypothesis E; only 2022-2024 is genuinely unseen. 2025-present remains this track's own reserved, untouched
holdout.

## 4. Construction — frozen, identical template to USD/JPY-J and EUR/USD-E except the sample window

SEP months = {3,6,9,12}; `reaction_ret = ln(EURUSD_close[meeting+1]) − ln(EURUSD_close[meeting−1])`;
`|reaction_ret|` compared via `block_bootstrap_difference(SEP_reactions, intermeeting_reactions,
block_size_a=1, block_size_b=1)`.

## 5. Sample period — 2022-01-01 to 2024-12-31 only

**Gate (single, decisive)**: 2022-01-01 → 2024-12-31 (24 meetings expected). α=0.05, one-tailed positive (SEP
mean > intermeeting mean).

- Gate fails → NOT CONFIRMED (as a confirmation of EUR/USD-E's own dev-block finding on this specific window).
- Gate passes → the mechanism is CONFIRMED on this track's own standard validation window for this pair.

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_F_fomc_meeting_tier_standard_window_confirmation"`, phase 5, trial 6 of the
declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing, no
directional prediction. This result, whichever way it goes, does NOT retroactively change EUR/USD-E's own
frozen NOT SUPPORTED disposition (RESEARCH_RULES.md 0.7). The 2025-present reserved holdout remains untouched.
