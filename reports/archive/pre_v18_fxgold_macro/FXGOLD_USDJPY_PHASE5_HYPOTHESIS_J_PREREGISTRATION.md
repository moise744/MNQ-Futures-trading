# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis J Pre-Registration: FOMC Meeting-Tier Volatility Impact, Confirmation on the Track's Own Standard 2022-2024 Validation Window

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 10 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and why this is a new hypothesis, not a re-specification of Hypothesis I

Hypothesis I (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_I_RESULTS.md`, **SUPPORTED**) tested the FOMC
meeting-tier volatility-impact construction on a data-availability-constrained split (dev 2008-2016, validation
2017-2020), explicitly disclosing that no holdout, and no test against this track's own standard 2022-2024
validation window, was possible at the time — the FOMC-date source used then (`download_fomc_calendar.py`)
did not extend past 2020.

**This session, a genuinely new, independently verified data source was found and extracted** (the Federal
Reserve's own live calendar page, `federalreserve.gov/monetarypolicy/fomccalendars.htm`, distinct in structure
and URL pattern from the "historical archive" pages Hypothesis I's own source used) —
`scripts/extend_fomc_calendar_2021_2025.py` extracted 45 further verified meeting dates (2021 through
2026-07-29), extending `data/external_macro/fomc_meeting_dates.csv` from 103 to 148 total meetings. **A real
data-contamination risk was caught and avoided during verification**: a naive URL-pattern match would have
wrongly included 2025-08-22's "Statement on Longer-Run Goals and Monetary Policy Strategy" (a periodic
framework-review document sharing the same `monetary<date>...` URL prefix as genuine meeting statements, but
not itself a policy-decision meeting) — excluded by requiring the specific, verified
`/monetarypolicy/files/monetary<date>a1.pdf` "Implementation Note" link pattern present only for actual
meetings, confirmed by direct inspection before trusting the extraction.

**This is a genuinely new hypothesis, not a re-specification of Hypothesis I** (RESEARCH_RULES.md 0.19): it tests the
identical, already-frozen construction against a materially different, previously-inaccessible dataset (the
2022-2024 window specifically), which is this track's own standard validation window used by every other
hypothesis in this track — a design choice made possible only by new data becoming available, not by
re-examining or re-fitting anything about Hypothesis I's own already-closed result.

## 2. Why a single-gate design, not the usual two-gate dev/validation structure

Every prior hypothesis in this track uses two independent gates (dev, then validation) precisely because both
periods were genuinely unseen at pre-registration time. **That is not the case here**: the entire pre-2021
period (2008-2020) was already fully examined by Hypothesis I (both as its own "dev" and "validation" blocks) —
treating any part of it as a fresh "Gate 1" for this hypothesis would not be a genuine blind test, since its
own outcome is already known. **The only genuinely unseen data available for this specific construction is the
2022-2024 window** (24 meetings — this track's own standard validation window) — 2025-present remains this
track's own reserved, one-shot holdout, untouched by this hypothesis exactly as by every other (RESEARCH_RULES.md 0.8).

**Design, therefore**: a single decisive gate on 2022-2024 only, explicitly framed as an out-of-sample
confirmation attempt for Hypothesis I's own already-published finding, not a fresh two-gate discovery process.
This mirrors this project's own established precedent for spending a scarce, newly-available data resource as
a single confirmatory test (e.g., the MNQ track's own Monday-RTH holdout spend) — the key difference being that
2022-2024 is not this track's official reserved holdout (which remains 2025-present, still untouched); it is
simply data that did not exist in this hypothesis's own accessible corpus until this session.

## 3. Mechanism, named participant, and sign — identical to Hypothesis I

Identical to Hypothesis I's own §2 — not restated, cross-referenced instead. Sign: mean |2-day reaction| around
SEP meetings > mean |2-day reaction| around intermeeting decisions.

## 4. Construction — frozen, identical to Hypothesis I except the sample window

Identical to Hypothesis I's own §3: SEP months = {3,6,9,12}; `reaction_ret = ln(close[meeting+1]) −
ln(close[meeting−1])`; `|reaction_ret|` compared via `block_bootstrap_difference(SEP_reactions,
intermeeting_reactions, block_size_a=1, block_size_b=1)`.

## 5. Sample period — 2022-01-01 to 2024-12-31 only, this track's own standard validation window

**Gate (single, decisive)**: 2022-01-01 → 2024-12-31 (24 meetings expected: 8/year × 3 years). α=0.05,
one-tailed positive (SEP mean > intermeeting mean).

- Gate fails → NOT SUPPORTED (as a confirmation of Hypothesis I on this specific window).
- Gate passes → Hypothesis I's own finding is CONFIRMED on this track's own standard validation window,
  independently of the ad-hoc 2008-2020 split it was originally tested on — materially strengthening confidence
  in the underlying mechanism without reopening or altering Hypothesis I's own frozen disposition.

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_J_fomc_meeting_tier_standard_window_confirmation"`, phase 5, trial 10 of the
declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing, no
directional prediction. This result, whichever way it goes, does NOT retroactively change Hypothesis I's own
frozen SUPPORTED disposition (RESEARCH_RULES.md 0.7) — it either strengthens or tempers confidence in the underlying
mechanism's own generality, stated as such either way. The 2025-present reserved holdout remains untouched by
this hypothesis.
