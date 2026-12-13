# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis L Results: Monday-to-Tuesday Reversal ("Turnaround Tuesday")

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_L_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — wrong-signed in both blocks, completing a decisive three-pair picture: USD/JPY's own pattern does NOT generalize

## Gate 1 — Development block (2008-2021)

722 Monday-Tuesday pairs. Correlation between Monday's own daily return and the immediately following
Tuesday's own daily return: **r=+0.0754, p=0.3370**, CI=[−0.0612, +0.2295] — **wrong-signed** (predicted
negative/reversal), not close to significance.

**Gate 1 FAILS**, decisively.

## Gate 2 — Validation block (2022-2024)

152 Monday-Tuesday pairs. **r=+0.0509, p=0.5610**, CI=[−0.1353, +0.2135] — also **wrong-signed**, also weak.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation — completing the decisive three-pair picture

**A cross-pair comparison, now complete across all three pairs**:

| Pair | Dev r | Dev p | Validation r | Validation p |
|---|---|---|---|---|
| USD/JPY (R) | −0.0865 | 0.0840 (near-miss, correct sign) | −0.1166 | 0.2050 (correct sign, LARGER magnitude) |
| EUR/USD (L) | +0.0231 | 0.6660 (wrong sign, weak) | +0.0322 | 0.7410 (wrong sign, weak) |
| GBP/USD (L) | +0.0754 | 0.3370 (wrong sign, weak) | +0.0509 | 0.5610 (wrong sign, weak) |

**Two of three pairs (EUR/USD, GBP/USD) show a wrong-signed, weak result in both blocks; only USD/JPY shows the
correctly-signed, strengthening near-miss.** This is now a decisive picture, answering the interpretive
question raised in EUR/USD-L's own results directly: the Turnaround Tuesday reversal pattern documented for
USD/JPY does **not** appear to be a generalizable FX-market phenomenon — it is either genuinely specific to
USD/JPY (plausibly connected to the yen's own distinct market structure as a carry-funding and safe-haven
currency, already documented elsewhere in this track to produce materially different behavior from EUR/USD and
GBP/USD on several other hypotheses this session — the equity-selloff/risk-currency family and the FOMC-vs-NFP
family both showed USD/JPY as an outlier in one direction or another), or a chance pattern in USD/JPY's own
14-plus-3-year sample that happened to hold its sign and even strengthen across two non-overlapping windows.

**USD/JPY-R's own frozen NOT SUPPORTED disposition is unaffected** (RESEARCH_RULES.md 0.7 — this is a cross-hypothesis
synthesis informing the interpretation of a related-but-independent claim, not a reopening). Given this
decisive three-pair divergence, a further, freshly-pre-registered pooled or extended-sample USD/JPY-specific
test (rather than a cross-pair generalization attempt) would be the more appropriate future direction if this
specific candidate is revisited — not performed this round (RESEARCH_RULES.md 0.19/0.21).

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=12`. **GBP/USD variant budget: 12 of 40 used, 28
remaining.**
