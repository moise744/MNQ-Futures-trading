# Phase 5 — Hypothesis RRRRR Pre-Registration: G10-Only Dollar Sub-Index (DTWEXAFEGS) Same-Day Effect on MNQ
— Component-Composition Sensitivity Test

**Status: FROZEN before any result is seen (RESEARCH_RULES.md 0.20).** Trial 147 of the declared 155 (9 remaining
before this trial).

## 1. Novelty check (RESEARCH_RULES.md 0.22) and motivation — a single, isolated variable change from JJJ

**Genuinely distinct from Hypothesis JJJ, not a re-test**: JJJ tested DTWEXBGS (the Federal Reserve's own
*broad* trade-weighted dollar index, ~26 currencies including major emerging-market currencies) against MNQ's
same-day return, and found a strong, robust, CPCV-confirmed correlation (dev r=−0.2991, p=0.0000; validation
r=−0.1793, p=0.0060; 28/28 combinatorial paths correctly signed and significant) — a genuine, closed raw-edge
finding. `data/external_macro/fred_dtwexafegs.csv` (DTWEXAFEGS, the Fed's own *G10-only* "Advanced Foreign
Economies" dollar sub-index — Eurozone, Japan, UK, Canada, Switzerland, Australia, Sweden — excluding every
emerging-market currency) is already owned but has never been tested against MNQ. **This trial changes exactly
one variable from JJJ's own already-frozen construction**: the dollar-index data source, reusing JJJ's own
`build_dataset`/`test_block` logic verbatim (RESEARCH_RULES.md 0.11) with only the CSV path swapped.

**Why this is directly informative, not merely "another dollar-index variant"**: the FX & XAU/USD track's own
Stage 2 engineering work on Hypothesis AA (VIX vs. broad dollar index) found that testing the identical
mechanism against a real, G10-only tradable index (DXY) instead of the broad DTWEXBGS **reversed the sign**
of an otherwise-robust relationship — a materially informative, disclosed finding attributed there to
DTWEXBGS's own emerging-market-currency component (EM currencies often move differently from G10 currencies
during risk-off/dollar-strength episodes). **This trial asks the direct analog for MNQ's own already-validated
JJJ finding**: does MNQ's own strong same-day dollar-strength correlation hold, weaken, or reverse once the
EM-currency component is removed? Either outcome is informative — confirmation would show the relationship is
a genuine, broad-based dollar-strength phenomenon; a reversal or material weakening would reveal that JJJ's
own finding is substantially an EM-currency-specific effect, not a G10-dollar-strength one.

## 2. Mechanism

Identical to JJJ's own already-established mechanism (0.6): a strengthening dollar mechanically reduces the
dollar value of Nasdaq-100 constituents' own overseas revenue (earnings-translation effect) and pressures
export competitiveness. **Predicted sign: negative** (identical direction to JJJ) — a rising DTWEXAFEGS on day
t predicts a lower MNQ return the same day t.

## 3. Construction — frozen, reusing JJJ's own exact machinery unchanged except the data source

Reuses `build_dataset`/`test_block` from `scripts/phase5_hypothesis_jjj_dollar_index_mnq.py` verbatim (full
24-hour resampled daily close, raw point-difference `mnq_return`, `dollar_change` as the first difference of
the index level, `block_bootstrap_correlation` for Gate 1, a `-sign(dollar_change)`-direction mean-edge check
for Gate 2 against JJJ's own 2.0pt materiality floor) — only `DOLLAR_PATH` changes, from `fred_dtwexbgs.csv`
to `fred_dtwexafegs.csv`.

**Explicitly disclosed in advance**: this trial is a raw-edge correlation test only (Gate 1/2, matching JJJ's
own original design), not a strategy-assembly step — JJJ's own downstream Phase 9 naive-daily-strategy claim
was separately corrected for a pooled-P&L/overlapping-position execution bug (RESEARCH_RULES.md 0.7's discipline
against re-litigating that already-closed correction applies here too; this trial does not touch or reopen it).

## 4. Sample period and split

Identical to JJJ: dev block 2020-2023, validation block 2024. 2025 holdout untouched.

## 5. Decision rule

- **Gate 1 (dev block)**: `block_bootstrap_correlation(dtwexafegs_change, mnq_return)` must be NEGATIVE and
  p<0.05.
- **Gate 2 (dev block)**: mean signed edge (`-sign(dtwexafegs_change)` direction) vs. the 2.0pt materiality
  floor.
- **Gate 3 (validation block)**: identical construction on 2024. SUPPORTED only if all three gates pass.

## 6. Self-test plan (before any real-data result is seen)

Reuses JJJ's own already-verified `build_dataset` logic unchanged — no new machinery to re-derive. A
lightweight self-test confirms the CSV-path substitution loads DTWEXAFEGS correctly (column name `DTWEXAFEGS`,
not `DTWEXBGS`) and produces a non-empty, correctly-shaped panel before touching the real merge.

## 7. Variant-budget logging

`hypothesis_id="H_RRRRR_dtwexafegs_g10_dollar_mnq"`, phase 5, `dev_2020_2023_then_validation_2024`. Trial 147
of 155.
