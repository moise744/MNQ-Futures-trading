# Phase 5 — Hypothesis VVVVV Results: Overnight Compression Conditioning on Opening-Window Direction

**Result: NOT SUPPORTED — the dev-block near-miss did not replicate on genuinely blind validation data; if
anything, it reversed sign.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_VVVVV_PREREGISTRATION.md`; no threshold, window, or definition was adjusted after
seeing the validation-block result. Full script:
`scripts/phase5_hypothesis_vvvvv_overnight_compression_direction_mnq.py`.

## 1. What was tested

Whether the opening 30-minute window's own net move (09:30–10:00 ET) predicts the rest of that day's own net
move (10:00–16:00 ET) more reliably when it follows a **compressed** (below-median, relative to its own
20-trading-day causal rolling baseline) overnight session than unconditionally — using MNQ's own overnight
range (16:00 ET prior day → 09:30 ET today), not any external instrument.

## 2. Result

| Gate | n | r | p (r>0 required) | threshold used |
|---|---|---|---|---|
| **Gate 1 (dev, already examined during Discovery)** | 504 | **+0.0859** | 0.0540 | median computed on dev (0.8874) |
| **Gate 2 (validation, genuinely blind)** | 116 | **−0.0279** | 0.7663 | same frozen 0.8874 threshold, applied unchanged |

**Gate 1 failed exactly as disclosed in advance** — the pre-registration's own §3 explicitly flagged this as a
near-miss proceeding on the strength of the broader conditional pattern (compressed subset materially stronger
than the active subset in Discovery), not because p=0.054 alone would independently justify testing. Applied
literally, Gate 1 does not clear α=0.05.

**Gate 2 is more decisive than a simple loss of power would suggest**: the correlation is not merely weaker on
validation, it is **wrong-signed** (r=−0.0279), and the validation-block sample (n=116) is smaller than dev's
own (n=504) partly because the rolling 20-day baseline has to "warm up" fresh within the single 2024 calendar
year rather than carrying over any dev-block history across the block boundary — a disclosed, structural
consequence of the block split, not a data-quality problem.

## 3. Interpretation

**Overall NOT SUPPORTED per the frozen two-gate rule.** The dev-block pattern that motivated this
pre-registration — compressed-overnight subset r=+0.086 vs. active-overnight subset r=+0.009 in Discovery — did
not carry through to a genuinely new, out-of-sample year. Two honest, undecided readings, neither established
by this single test:

- The dev-block near-miss may have been a genuine but weak, noise-dominated effect that a 504-observation
  subset happened to catch a favorable draw of, with no reason to expect it to persist into a different year.
- The compression/breakout mechanism itself may be real but time-varying or regime-dependent in a way this
  simple median-split construction cannot capture (e.g., only operative during certain volatility regimes,
  similar to how several other MNQ constructions this project has tested turned out to concentrate their own
  signal in a single specific year rather than holding uniformly).

**This closes out the overnight-regime-conditioning angle at this specific construction.** Per RESEARCH_RULES.md
0.7/0.21, the disclosed-but-not-pursued "compressed + large opening move" compound subset from the
pre-registration's own §4 (n=169, r=+0.15, p=0.052 in Discovery) is **not** chased as a same-round rescue
attempt now that the primary specification has failed — doing so after seeing this exact result would be
precisely the kind of post-hoc threshold-shopping RESEARCH_RULES.md 0.7 exists to prevent. If pursued at all, it would
need its own fresh, independently-motivated pre-registration in a future session, explicitly disclosing that
the primary specification already failed.

## 4. Variant budget

1 trial logged (`H_VVVVV_overnight_compression_opening_direction_mnq`, phase 5,
`dev_2020_2023_then_validation_2024`). **Cumulative count: 151/155.**
