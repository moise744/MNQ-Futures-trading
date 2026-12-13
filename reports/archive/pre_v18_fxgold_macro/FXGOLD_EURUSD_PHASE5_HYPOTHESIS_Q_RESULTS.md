# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis Q Results: NFP Release-Day Volatility Impact

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_Q_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block WRONG-signed (NFP days show a SMALLER reaction than ordinary days), a genuine near-miss; validation correctly signed, also a genuine near-miss — a materially more borderline shape than USD/JPY-O's own decisive null

## Gate 1 — Development block (2008-2021)

NFP days: n=168, mean |2d reaction|=0.005996. Ordinary days: n=4,199, mean |2d reaction|=0.006920.
**Difference (NFP − ordinary): −0.000924, p=0.1264** — **wrong-signed** (NFP days show a *smaller* average
2-day reaction than ordinary days) and a genuine near-miss, not decisively flat.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

NFP days: n=33, mean |2d reaction|=0.007199. Ordinary days: n=904, mean |2d reaction|=0.005795. **Difference
(NFP − ordinary): +0.001404, p=0.0860** — correctly signed and a genuine near-miss, close to α=0.05.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Closes the fifth genuine coverage gap found this session via the pair-audit technique**: USD/JPY-O tested
whether NFP release days carry more information-driven volatility than ordinary days; EUR/USD and GBP/USD had
never been tested for this specific scheduled-event type, despite the FOMC meeting-tier family (this track's
only SUPPORTED hypothesis, and its strongest cross-pair replication) already showing all three pairs share a
consistent event-magnitude signature for FOMC dates specifically.

**A materially different, more borderline failure shape than USD/JPY-O's own result**: USD/JPY-O found a
decisive, uninformative null on both gates (dev p=0.6352, essentially flat; validation p=0.4852, not close).
EUR/USD-Q instead shows a wrong-signed near-miss on development (p=0.1264 — NFP days genuinely showing a
*smaller* average reaction than ordinary days over 2008-2021, an unexpected direction, though not close to
significance) and a correctly-signed near-miss on validation (p=0.0860, EUR/USD's own reaction pattern
appearing to flip toward the predicted direction in the more recent period). Neither gate clears the frozen
decision rule, and per RESEARCH_RULES.md 0.7 this cross-block instability is disclosed, not chased or re-specified
within this same round.

**Contrasted with the FOMC meeting-tier family's own strong, tightly-clustered cross-pair consistency (all
three pairs significant on development, 37-43bp, RESEARCH_RULES.md v17.162)**: NFP's own event-magnitude signature
shows no comparable consistency so far across the two pairs tested (USD/JPY: flat null; EUR/USD: near-miss,
wrong-signed in dev) — a plausible, undecided reading is that NFP's own information content is more evenly
pre-absorbed via the extensive pre-release leading-indicator process this track's own Kathy Lien corpus
repeatedly describes (already offered as an explanation in USD/JPY-O's own results), and that this
pre-absorption may vary somewhat by pair rather than uniformly muting the effect everywhere. A matching GBP/USD
version of this hypothesis is named as the natural next step to complete this replication, not performed this
round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=17`. **EUR/USD variant budget: 17 of 40 used, 23
remaining.**
