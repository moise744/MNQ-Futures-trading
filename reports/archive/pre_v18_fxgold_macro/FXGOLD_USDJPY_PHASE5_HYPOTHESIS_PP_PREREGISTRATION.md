# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis PP Pre-Registration: Durable Goods Orders Growth (DGORDER) — Business-Capex/Discount-Rate Channel

**Status: PRE-REGISTERED, BEFORE ANY RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_fxgold_usdjpy_pp_durable_goods_growth.py` is run. Neither the development nor the
validation block has been examined.

## Background

Continuing the resumed USD/JPY work (budget raised 40→50, 2026-09-01; Hypothesis OO/Housing Starts already
closed NOT SUPPORTED this same round). Durable Goods Orders (DGORDER) is confirmed, via a full-text search
across `scripts/`, `reports/FXGOLD_*.md`, and both `reports/*variant_budget_log.jsonl` files, to have **never
been formally tested as a pre-registered hypothesis on any track** — the only prior contact with this series
was a budget-free MNQ-track Discovery-phase screen (`DURABLE_GOODS_GROWTH_CHANNEL_EVIDENCE_GATHERING.md`),
which found a weak, wrong-signed result and was explicitly not escalated there. Per RESEARCH_RULES.md 0.12's
non-transfer principle, that MNQ-track finding is background context only, not evidence for or against this
fresh USD/JPY test.

## Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Durable goods orders (new orders for manufactured goods designed to last 3+ years — machinery, equipment,
vehicles, and similar) are a hard, forward-looking measure of business capital-expenditure intentions, a
leading indicator of real investment activity distinct from the already-tested consumer-spending (RSAFS),
housing (HOUST), and broad-composite (CFNAI) channels. Via the standard discount-rate channel: stronger
durable goods orders → stronger business-investment momentum → less Fed rate-cut urgency → dollar strength →
USD/JPY rises (JPY-per-USD convention, predicted positive — matching this track's own already-established sign
convention for every other USD/JPY real-economy predictor in this family). Named loser: a trader ignoring
business-capex intentions who is structurally slower to reprice USD/JPY's own policy-path expectations than
one incorporating this genuinely forward-looking release.

## Data

`data/external_macro/fred_dgorder.csv` (already owned, full coverage 1992-present — RESEARCH_RULES.md 0.11 reuse).
Monthly resolution, matching this track's own already-established monthly-resample convention.

## Construction

Mirrors Hypothesis OO's own (and, by extension, EUR/USD-FF's) exact methodology (RESEARCH_RULES.md 0.11):
month-over-month log growth of DGORDER in calendar month *m*, vs. USD/JPY's own forward monthly log return
(month *m* → month *m+1*), Pearson correlation, predicted sign positive.

## Decision Rule (frozen, two gates)

- **Gate 1** (dev block, 2008-2021): correlation POSITIVE and p < 0.05.
- **Gate 2** (validation block, 2022-2024, reported regardless of Gate 1 for transparency): correlation
  POSITIVE and p < 0.05.
- **Overall**: SUPPORTED only if both gates pass.

## Novelty (RESEARCH_RULES.md 0.19/0.22)

Genuinely new — the first formal pre-registered hypothesis using DGORDER on any track or any instrument
(confirmed via full-text search). Not a reopening of the MNQ-track Discovery-phase screen (which was never a
pre-registered hypothesis, per RESEARCH_RULES.md 0.20 — no disposition exists there to reopen).
