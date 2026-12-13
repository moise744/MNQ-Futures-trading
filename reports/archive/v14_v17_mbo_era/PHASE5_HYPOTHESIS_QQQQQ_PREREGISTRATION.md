# Phase 5 — Hypothesis QQQQQ Pre-Registration: CPI Release-Day Volatility Impact on MNQ

**Status: FROZEN before any result is seen (RESEARCH_RULES.md 0.20).** Trial 146 of the declared 155 (10 remaining
before this trial).

## 1. Novelty check (RESEARCH_RULES.md 0.22) and motivation

`data/external_macro/cpi_release_dates.csv` is already owned (184 rows, 2008-01 to 2024-12) and was already
used once on MNQ by Hypothesis Z — but Z tested a narrow **pre/post-release intraday volatility spike**
within a 1-hour window around the release (identical construction style to Hypothesis W's own NFP version),
NOT SUPPORTED. **QQQQQ tests a genuinely different question, exactly mirroring the W→PPPPP relationship**
(this same round, PPPPP tested NFP's own `|2-day reaction|` magnitude vs. ordinary days, distinct from W's
narrow spike test): does a CPI release day carry a larger overall multi-day price reaction than an ordinary
day — the third and final leg of this session's own scheduled-macro-event-magnitude family (after IIIII/FOMC
and PPPPP/NFP, both closed NOT SUPPORTED, both decisive nulls).

**Particularly well-motivated, not merely "a third repeat of the same idea"**: on the FX & XAU/USD track, this
exact CPI-magnitude construction produced the **single strongest pooled cross-pair result of that entire
track** (Cross-Pair Hypothesis LL, validation-block Stouffer Z=+4.5005, p=0.0000 — stronger than the
FOMC-magnitude family's own already-strong pooled result). CPI's own magnitude effect was genuinely different
in kind from FOMC's and NFP's own weaker/null results there. Testing whether MNQ shows anything resembling
this CPI-specific pattern — given IIIII and PPPPP already found nothing for FOMC or NFP on MNQ — is directly
informative: either MNQ extends its own "no scheduled-event magnitude sensitivity" pattern to a third event
type, or CPI specifically breaks that pattern on MNQ the way it did (much more strongly) on FX.

## 2. Mechanism

CPI (Consumer Price Index) is among the most closely-watched monthly US macro releases, directly informing
Fed policy expectations and, per the FX track's own already-strong finding, carries genuine information
distinct from FOMC/NFP. **Predicted sign: positive** — mean absolute 2-day price reaction is larger on CPI
release days than on ordinary (non-CPI) days. A magnitude/impact claim, not a directional one, matching
IIIII's and PPPPP's own established non-directional framing.

## 3. Construction — frozen, reusing PPPPP's own exact machinery unchanged

Identical to Hypothesis PPPPP's own construction, substituting CPI dates for NFP dates: for each CPI release
date `d`, `|2-day reaction| = |ln(close[d+2]) − ln(open[d])|` computed from MNQ's own RTH bars. **Group A =
CPI release days. Group B = every ordinary (non-CPI) trading day.** **Statistical tool**:
`block_bootstrap_difference` (mean Group A − mean Group B), `block_size=5`. Reuses PPPPP's own already-
verified `build_daily_open_close`/`build_reactions`/`run_gate` functions directly (RESEARCH_RULES.md 0.11), only the
input date set differs.

## 4. Sample period and split

Dev block: 2020-01-01 to 2023-12-31. Validation block: 2024-01-01 to 2024-12-31 (CPI calendar coverage
confirmed present through 2024-12 before this pre-registration was written). 2025 holdout untouched.

## 5. Decision rule

- Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed positive (Group A mean > Group B mean).
- Gate 2 (validation block): identical construction, reported for transparency regardless of Gate 1's
  outcome, decisive only if Gate 1 first passes.
- Both pass → SUPPORTED at the raw-edge level only (RESEARCH_RULES.md 0.2 — a magnitude claim, not a strategy).

## 6. Self-test plan (before any real-data result is seen)

Reuses PPPPP's own already-verified self-test logic (boundary-case weekend-gap handling, Group A/B tagging,
synthetic larger-magnitude-group detection) — no new machinery, so a fresh, lightweight self-test only
re-confirms the CPI-date-set substitution (a synthetic CPI date correctly tagged Group A, a non-CPI date
correctly tagged Group B) before touching real data.

## 7. Variant-budget logging

`hypothesis_id="H_QQQQQ_cpi_magnitude_mnq"`, phase 5, `dev_2020_2023_then_validation_2024`. Trial 146 of 155.
