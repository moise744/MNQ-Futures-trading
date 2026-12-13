# MNQ Overnight-Range Midpoint Bias — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.287)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

Which side of the OVERNIGHT session's own range MIDPOINT does the RTH open sit on, and does that bias predict the rest of the session — the direct overnight-range analogue of the already-tested Initial-Balance-bias screen (v22.52, NULL, which used the first-RTH-hour's own range instead). Genuinely distinct reference range from every other overnight-level construction already tested.

**Mechanism, both tested equally**: TREND-DAY (the classical Market Profile reading — an open positioned on one side of the overnight range's own midpoint reflects a genuine, still-unfolding directional bias that persists) vs. REVERSAL (the overnight session is thinner-liquidity and prone to overshoot; RTH's own deeper liquidity corrects back through the midpoint).

## 2. Construction

`scripts/mnq_overnight_range_midpoint_bias_evidence_gathering.py`. Reuses `compute_overnight_levels` from v21.6 verbatim. Midpoint = (overnight high + overnight low)/2; bias = sign(RTH open − midpoint); target = the RTH session's own open-to-close return, signed onto bias. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | n | mean_signed_ret | p |
|---|---|---|---|
| Development | 774 | +0.000408 | 0.3007 (ns, trend-day) |
| Validation | 771 | −0.000414 | 0.1980 (ns, reversal) |

Neither block approaches significance, and the sign flips entirely between blocks — a genuine inconsistency, not a fading real effect. Mirrors the already-NULL Initial-Balance-bias screen's own shape.

## 4. Classification

**NULL** — no detectable directional bias from the RTH open's own position relative to the overnight range's midpoint.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
