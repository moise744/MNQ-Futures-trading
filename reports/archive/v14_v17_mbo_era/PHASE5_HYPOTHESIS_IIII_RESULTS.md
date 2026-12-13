# MNQ Phase 5 — Hypothesis IIII Results: NOT SUPPORTED — Widening the Stop Collapsed HHHH's Edge, Did Not Rescue It

**Result: NOT SUPPORTED — a materially different outcome from this family's own WWW→XXX precedent. Widening
the stop did not rescue HHHH's own near-miss; it collapsed the edge to essentially zero.** Executed exactly as
pre-registered in `reports/PHASE5_HYPOTHESIS_IIII_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_iiii_mbo_large_trade_atr_stop.py`.

## 1. Result

Dev block (2020 full-year MBO), RTH trade candidates:

| Metric | HHHH (bar-extreme stop) | IIII (1.5× ATR(20) stop) |
|---|---|---|
| Total RTH trade candidates | 24,454 | 12,092 (fewer — the ATR(20) requirement filters the first ~19 minutes of each session, before the rolling window fills) |
| Frozen trade-size threshold | 6.0 contracts | 7.0 contracts (the 99th percentile of a different, ATR-filtered candidate population — mechanical, not hand-tuned) |
| Qualifying trades | 456 | **140** |
| Gate (mean, predicted POSITIVE) | +0.9463pt, p=0.1680 | **−0.0364pt, p=0.9690** |
| Stop-hit rate | 75.7% | **46.4%** |
| Mean stop distance | (bar's own range) | 11.29pt |

**Gate 1: FAILS decisively** — the mean is now essentially exactly zero (p=0.969), not merely non-significant
like HHHH's own near-miss. **Gate 2: FAILS**, far short of the 0.5pt floor. Per the pre-registration, both dev
gates are required; the validation block was correctly not touched.

## 2. Interpretation — the opposite of the WWW→XXX pattern, a genuinely informative negative result

**This is not a wasted trial — it is a materially informative contrast with this family's own prior success
story.** When Hypothesis XXX widened Hypothesis WWW's own tight stop, the stop-hit rate fell (90.1%→43.5%) and
the mean net edge nearly *doubled* (+0.259→+0.493pt), directly confirming that WWW's own stop was too tight to
let a real underlying signal play out. Here, widening HHHH's own tight stop produced the opposite pattern: the
stop-hit rate fell by a similar proportion (75.7%→46.4%), but the mean edge did not strengthen — it **collapsed
from a promising +0.9463pt to essentially zero**. This distinguishes two explanations that looked similarly
plausible after HHHH's own result: (a) "HHHH's edge is real but was being cut short by too tight a stop"
(the WWW/XXX-style explanation, now falsified for this specific signal) versus (b) "HHHH's own near-miss point
estimate was itself largely a product of the small qualifying sample (n=456) combined with the tight stop's
own specific properties, not a robust underlying edge that a wider stop would reveal more of" (the surviving,
more likely explanation).

**A plausible contributing factor, disclosed rather than asserted as proven**: HHHH's own signal is a rare,
already-small-sample event (large individual trades). Applying a materially wider stop shrinks the qualifying
sample further still (456→140, since the frozen size threshold is now computed over a smaller, ATR-filtered
population) — at this point the trade construction may be too thin to draw any confident conclusion in either
direction from a single-multiplier test; this is disclosed as an honest limitation of this specific follow-up,
not a claim that the ATR-widening idea itself is definitively wrong for large-trade signals in general.

## 3. Disposition

Closed, NOT SUPPORTED. Not chased with a different ATR multiplier or lookback window in the same trial. HHHH's
own original disposition (NOT SUPPORTED, correctly signed but underpowered with the tight stop) is unaffected
by this result.

## 4. Variant budget

MNQ trial, spending 1 of 4 remaining. **MNQ track: 112 of 115 used, 3 remaining.**
