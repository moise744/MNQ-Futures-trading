# MNQ Phase 5 — Hypothesis SSS Results: NOT SUPPORTED — Essentially Zero Correlation, Clean Null

**Result: NOT SUPPORTED — the cleanest possible null, not a near-miss.** A 1-minute "thrust bar" carries no
detectable forward-continuation information at all. Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_SSS_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_sss_1min_volatility_expansion.py`. First trial under the newly-raised 105-trial
budget and the owner's own newly-stated small-stop/1-minute strategic direction.

## 1. Result

Dev block (2020-2023), frozen top-decile range_ratio threshold (≥1.4777):

| Metric | Value |
|---|---|
| Total qualifying-window signals generated | 33,478 |
| Qualifying (sequential, non-overlapping) trades | 3,349 |
| Gate 1 correlation (range_ratio vs. trade return, predicted POSITIVE) | r=+0.0001, p=0.9970 |
| Gate 2 (sequential, n=3349) mean edge | −0.0328 pts, p=0.9060 |
| Stop-hit rate | 50.0% |

**Gate 1: essentially exactly zero correlation** (r=0.0001, to four decimal places) — not a weak or
underpowered relationship, a complete absence of one at n=3,349. **Gate 2's mean is also essentially zero**
(−0.03pt), consistent with a coin-flip: the 50.0% stop-hit rate is exactly what a symmetric, no-edge process
would produce given a tight, mechanism-derived stop and a fixed short time exit. Per the pre-registration, the
validation block was correctly not touched.

## 2. Interpretation

No evidence whatsoever that an unusually large 1-minute bar carries forward-continuation information over the
following 10 minutes, at this specific construction (RTH-only, 20-bar trailing average, top-decile threshold,
tight bar-derived stop). This is a genuinely different failure mode from most of this session's daily-signal
near-misses (several of which were correctly-signed but underpowered) — here there is no directional signal to
even be underpowered about. A large sample (n=3,349 qualifying trades, far more statistical power than any
daily-signal candidate this session could ever reach) makes this a decisive, not merely inconclusive, null.

A plausible (not proven) explanation: MNQ's own 1-minute microstructure may already be efficient enough, or
dominated by high-frequency participants quick enough, that any genuine momentum-ignition effect from a single
large bar is fully arbitraged away within the same bar or the immediately following bar, well before this
trial's own next-bar entry could capture it — consistent with the general staleness-gate expectation for a
well-known, heavily-traded practitioner heuristic ("big bars have follow-through") on a liquid index future.

## 3. Disposition

Closed, NOT SUPPORTED per its own frozen rule. Not chased with a different threshold, trailing window, or
holding horizon per RESEARCH_RULES.md 0.7's discipline — a clean null this decisive at this sample size does not
warrant re-specification.

## 4. Variant budget

MNQ trial, spending 1 of 10 newly-available trials (95→105 raise, RESEARCH_RULES.md v17.20). **MNQ track: 96 of 105
used, 9 remaining.**
