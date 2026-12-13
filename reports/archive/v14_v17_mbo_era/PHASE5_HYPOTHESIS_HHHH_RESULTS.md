# MNQ Phase 5 — Hypothesis HHHH Results: NOT SUPPORTED — Correctly Signed and Material, But Underpowered

**Result: NOT SUPPORTED — correctly signed (positive) and materially large, but not statistically
significant.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_HHHH_PREREGISTRATION.md`.
Script: `scripts/phase5_hypothesis_hhhh_mbo_large_trade_continuation.py`.

## 1. Result

Dev block (2020 full year MBO), RTH trade candidates:

| Metric | Value |
|---|---|
| Total RTH trade candidates (dev) | 24,454 |
| Frozen 99th-percentile trade-size threshold | 6.0 contracts |
| Qualifying (sequential, large-trade) trades | 456 |
| Gate (mean, predicted POSITIVE) | **mean=+0.9463 pts, p=0.1680** |
| Stop-hit rate | 75.7% |

**Gate 1: FAILS** — the mean is correctly signed and, at +0.9463pt, nearly double this family's own 0.5pt
materiality floor, but the p-value (0.168) falls well short of the 0.05 significance bar at this sample size
(n=456 — the smallest qualifying sample of any trial in this family after EEEE and GGGG). **Gate 2: PASSES**
— the mean comfortably clears the materiality floor. Per the pre-registration, both dev gates are required;
Gate 1's failure means the validation block was correctly not touched.

## 2. Interpretation

**A genuine near-miss, materially different in character from this family's own decisive nulls and reversals.**
Unlike VVV/YYY/CCCC (large samples, decisively wrong-signed) or SSS/BBBB/ZZZ/DDDD/FFFF (large samples, clean
nulls), HHHH's own signal — an individual trade in the top 1% of the RTH size distribution — is, by
construction, a genuinely rare event: only 456 qualifying trades across an entire year of MBO data, an order of
magnitude fewer than any OHLCV-derived signal tested in this family. The 75.7% stop-hit rate (a small,
mechanism-derived stop relative to typical post-large-trade volatility) is a plausible partial explanation for
why the point estimate, though correctly signed and material, does not reach significance: most of the signal's
own information content may be getting cut short by the tight stop before it can play out, similar to the
pattern already diagnosed for WWW/GGGG.

**This is the first trial in the family using genuinely individual-event (not windowed-aggregate or
recurring-geometry) MBO data**, and its own result — a real, large point estimate that simply lacks the sample
size to clear significance — is a different, more encouraging failure mode than a confident null. A materially
different stop construction (e.g., an ATR-scaled stop, following the same successful WWW→XXX pattern already
used in this family) is a plausible, well-motivated follow-up — not tested here, and not free, since a
different stop is a new hypothesis variant under RESEARCH_RULES.md 0.19.

## 3. Disposition

Closed, NOT SUPPORTED. Correctly signed and material but underpowered — not chased with a different threshold,
stop, or hold time in the same trial.

## 4. Variant budget

MNQ trial, spending 1 of 5 remaining. **MNQ track: 111 of 115 used, 4 remaining.**
