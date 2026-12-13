# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis N Results: Equity-Index Co-Movement (Unconditional Lead-Lag)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_N_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block a genuine near-miss, validation reverses sign, closely mirroring EUR/USD-N's own pattern rather than USD/JPY-U's own

## Gate 1 — Development block (2020-2023)

n=1,242. Correlation between MNQ's own daily return and GBP/USD's own forward 1-day return: **r=+0.0878,
p=0.0570**, CI=[−0.0015, +0.1859] — correctly signed (predicted positive), a genuine near-miss just short of
significance, and **closely matching EUR/USD-N's own dev-block correlation** (r=+0.0805, p=0.0170).

**Gate 1 FAILS**, narrowly.

## Gate 2 — Validation block (2024)

n=311. **r=−0.0746, p=0.2630**, CI=[−0.1987, +0.0544] — **wrong-signed**, reversing from the development
block's own positive lean, and again **closely matching EUR/USD-N's own validation-block reversal**
(r=−0.1105, p=0.0650).

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation — completing the three-pair picture, and a genuine quoting-convention-aligned cross-pair pattern

**A cross-pair comparison, now complete across all three pairs**:

| Pair | Dev r | Dev p | Validation r | Validation p |
|---|---|---|---|---|
| USD/JPY (U) | −0.0825 | 0.0890 (wrong-signed near-miss) | +0.0056 | 0.8460 (flat) |
| EUR/USD (N) | +0.0805 | 0.0170 (correct, significant) | −0.1105 | 0.0650 (reversed near-miss) |
| GBP/USD (N) | +0.0878 | 0.0570 (correct, near-miss) | −0.0746 | 0.2630 (reversed) |

**EUR/USD and GBP/USD — the two pairs sharing the "USD-per-foreign-currency" quoting convention — show a
strikingly similar dev-block-positive/validation-block-reversal pattern, while USD/JPY (the opposite quoting
convention) shows the reverse dev-block sign entirely.** This is not a new phenomenon in this track: an almost
identical quoting-convention-aligned divergence was already documented for the gold-lead-lag family (EUR/USD-G
and GBP/USD-G both showed a matching unregistered 5-day effect that USD/JPY-K never showed, per this track's
own already-logged 2026-08-19 finding). **Whether this reflects a genuine "dollar basket" effect expressing
more cleanly against EUR/GBP than JPY, or is a coincidental artifact of both cross-pair replications happening
to involve the same three pairs and the same 2020-2023/2024 windows, is not established by this result alone**
— disclosed as a pattern worth noting for a future session, not elevated into a new claim (RESEARCH_RULES.md 0.7).

**None of the three pairs' own dispositions change** — this is a cross-hypothesis synthesis, not a reopening.
With this, the equity-index co-movement (unconditional) family is closed across all three pairs: no pair
provides validation-confirmed evidence for seed #51's own general claim, and the development-block signals that
do appear (EUR/USD, GBP/USD) both fail to survive into the validation period, plausibly reflecting the same
2020-2023-window-specific artifact already flagged in EUR/USD-N's own results.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=14`. **GBP/USD variant budget: 14 of 40 used, 26
remaining.**
