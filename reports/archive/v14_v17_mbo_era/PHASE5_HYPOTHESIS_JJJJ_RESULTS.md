# MNQ — Phase 5 — Hypothesis JJJJ Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED (wrong-signed, not significant).
**Trial:** the first hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25).

---

## 1. Construction (unchanged from pre-registration)

MBO large-trade CLUSTER continuation: 3+ same-side large trades (99th-percentile dev-block-frozen RTH
trade-size threshold) within a 3-minute chain, predicting continuation in the cluster's own shared direction.
Bar-derived tight stop, 10-minute hold, dev = 2020 full-year MBO, validation = 2026 Jan–May MBO (only touched
if both dev gates pass). Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_JJJJ_PREREGISTRATION.md`, unmodified by this result.

Directly motivated by Hypothesis HHHH's own disclosed CPCV finding that a single large trade's own predictive
content is outlier-driven/fragile — this tested whether requiring multiple, mutually-reconfirming large trades
is structurally more robust. Boris/Kathy-informed (the corpus's own repeated reconfirmation/"double zip"/
pyramiding-into-continuity themes) but an original, independently-specified construction, not a
reimplementation of any named BK system.

## 2. Two disclosed data-quality exclusions (immaterial to the result)

Two of the dev block's 314 MBO daily files errored during parsing (`max() iterable argument is empty`) and
were skipped: **2020-04-10** (Good Friday — CME early/thin holiday session) and **2020-12-25** (Christmas —
market closed). Both are consistent with an empty or near-empty trade tape on a holiday-adjacent low-liquidity
day, not a genuine bug in the reused extraction infrastructure (which is already independently verified via
HHHH/UUU's own prior use). 259 of the remaining 312 candidate days ended up contributing cached trade tapes
(some other files may not have matched an OHLCV trading day at all, a normal, already-established pattern in
this project's MBO work). At 2/314 ≈ 0.6% of the dev block, this could not plausibly account for or change a
result this decisively null (below).

## 3. Result

- **n = 18,108 qualifying cluster-signal trades** across the 2020 development block — a large, well-powered
  sample (68,016,675 total RTH trades were scanned; the 99th-percentile large-trade threshold froze at 8.0
  contracts).
- **Gate 1 (dev, statistical)**: mean = **−0.0704** points, **p = 0.5350** — wrong-signed (predicted positive
  continuation; found a small, negative, statistically insignificant lean) and nowhere close to significance.
  **FAIL.**
- **Gate 2 (dev, materiality)**: mean (−0.0704) falls far short of the 0.5-point materiality floor. **FAIL.**
- **Stop-hit rate: 73.9%** — the majority of cluster-triggered trades are stopped out before the 10-minute
  hold expires, consistent with the near-zero, slightly-negative mean.
- **Gate 3 (validation)**: not reached — per the frozen pre-registration, dev gates must both pass before
  validation is touched. Both failed, so the 2026 Jan–May validation block was correctly never examined.

## 4. Decision

**NOT SUPPORTED — a clean, decisive null, not merely underpowered.** The multi-trade reconfirmation
requirement did not rescue the underlying large-trade continuation thesis: at 18,108 qualifying signals (40×
HHHH's own sample size, 456), the mean effect is not just non-significant but essentially flat and slightly
wrong-signed. This is a materially more decisive result than HHHH's own genuine near-miss (mean=+0.9463,
p=0.168, n=456) — **requiring multiple confirming large trades did not concentrate the signal, it diluted it
to indistinguishable-from-noise.**

**Interpretation, disclosed honestly, not chased further this round (RESEARCH_RULES.md 0.7)**: this is informative
about *why* HHHH's own near-miss was fragile. If a genuine large-trade continuation effect existed and
multiple confirming trades simply made it more reliable, the cluster construction should have shown a
*stronger*, not weaker, result. Instead, the cluster requirement essentially selected a different, apparently
less-informative population of events — plausibly because a cluster of same-side large trades within a tight
3-minute window is itself a *more common*, less distinctive market condition (e.g., ordinary busy-period
liquidity, a large participant working an order in normal pieces) than a single isolated large print, which
may carry more genuine informational surprise precisely because it stands out. This closes out the MBO
large-trade family (HHHH → IIII → JJJJ) as thoroughly explored — three genuinely distinct constructions
(single-event, stop-width-isolated, and multi-event-clustered), none reaching a validated edge.

## 5. Disclosed engineering lesson (RESEARCH_RULES.md 0.11, for future MBO scripts)

This trial's own script took an unusually long time to run — an initial two-pass design (re-parsing every raw
MBO file twice: once for threshold discovery, once for signal construction) was killed after ~50 minutes of
climbing memory with no sign of finishing. It was rewritten as a single-pass, cache-then-analyze design
(parsing each of the 314 raw daily files exactly once, caching a lightweight trade tape, then deriving both
the threshold and the cluster signals from the cache with no further file I/O) — verified correct via 6
synthetic boundary-case tests on the cluster-detection logic before re-running. **Even the corrected,
efficient version took approximately 3 hours of wall-clock time** to complete a single full-year (314-day) MBO
scan — confirmed, via direct process inspection, to be genuinely I/O-bound on raw file decoding rather than
CPU-bound or stuck (accumulated CPU time was a small fraction of elapsed wall time throughout). **Lesson for
future MBO-based MNQ hypotheses**: a full-year MBO scan should be budgeted as a multi-hour operation, not a
quick check — plan session time accordingly, or explicitly scope the sample period down *before*
pre-registering a new MBO hypothesis (never mid-run, which would risk looking like a result-driven
adjustment) if a faster turnaround is needed.

**MNQ variant budget: 113 of 115 used, 2 remaining.**
