# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis P Pre-Registration: FOMC-vs-NFP Direct Magnitude Comparison

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 16 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — resolving the open question raised by Hypothesis O's own results

Hypothesis I (SUPPORTED) found FOMC SEP meetings produce larger 2-day reactions than FOMC intermeeting
decisions. Hypothesis O (NOT SUPPORTED) found NFP release days do **not** produce larger 2-day reactions than
ordinary days — a decisively wrong-signed, more conclusive failure than Hypothesis I's own comparable result.
Both hypotheses compared their own event type against an **ordinary-day baseline** separately; neither compared
**FOMC directly against NFP**. Hypothesis O's own results explicitly named this direct comparison as a
legitimate, distinct future candidate — this hypothesis performs it, **not as a re-specification or a chase of
either prior result** (RESEARCH_RULES.md 0.7 — this is a materially different comparison design: two event groups
against each other, not an event group against an ordinary-day baseline), but as the natural next step in this
specific sub-thread.

**Mechanism**: an FOMC meeting bundles a live policy decision (rate change or hold) with, for the four
quarterly SEP meetings, a full Summary of Economic Projections and a press conference — genuinely more
simultaneous, market-relevant information than a single monthly labor-market data point (NFP). The predicted
relationship: **FOMC meeting days (all tiers, not only SEP) show a larger mean |2-day price reaction| than NFP
release days.**

**Named participant**: not a specific counterparty — a magnitude/information-content claim, matching
Hypotheses I and O's own explicit non-directional framing.

**Sign, stated in advance**: **positive** — mean |2-day reaction| on FOMC days minus mean |2-day reaction| on
NFP days is greater than zero.

## 2. Data — fully reused, no new acquisition

`data/external_macro/fomc_meeting_dates.csv` (148 meetings, 2008-2026, extended in an earlier session via
`scripts/extend_fomc_calendar_2021_2025.py`) and `data/external_macro/nfp_release_dates.csv` (249 releases,
2004-2024, extended this session via `scripts/extend_nfp_calendar_2024.py`, 92% coverage in the validation
block, per Hypothesis O's own disclosure). **No new data acquisition for this hypothesis** — both corpora are
already owned and verified.

## 3. Construction — frozen, reuses the identical |2-day reaction| formula from Hypotheses I and O

**Group A = FOMC meeting days**: for each date in `fomc_meeting_dates.csv`, `|ln(close[d+2]) − ln(open[d])|`.
**Group B = NFP release days**: for each date in `nfp_release_dates.csv`, the identical construction. Any date
appearing in both corpora (an FOMC meeting and an NFP release on the identical calendar day) is excluded from
both groups — checked directly before running, not assumed absent.

**Statistical tool**: `block_bootstrap_difference` (mean Group A − mean Group B), `block_size=5`.

## 4. Sample period and split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-present,
reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed positive (FOMC mean > NFP mean). Gate 2
(validation block): same construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a magnitude/volatility-impact finding only, NOT
  a directional trading signal).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_P_fomc_vs_nfp_magnitude"`, phase 5, trial 16 of the declared 40. Logged via
`engine/fxgold_usdjpy_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2), a magnitude/volatility-impact comparison, NOT a directional trading signal. This uses ALL
FOMC meetings (not only SEP, as Hypothesis I did) — a deliberately broader classification appropriate for a
"typical FOMC day vs. typical NFP day" comparison, not a re-specification of Hypothesis I's own SEP-specific
construction. No claim about Hypothesis I's or O's own already-frozen dispositions, which are unaffected
regardless of this hypothesis's own result.
