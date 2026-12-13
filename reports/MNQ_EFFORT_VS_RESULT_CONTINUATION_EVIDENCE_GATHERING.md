# MNQ Effort vs. Result (Wyckoff) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.359+)
**Status:** Track B, an eighteenth fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **NULL.**

## 1. Motivation

Tests Wyckoff's own "Effort vs. Result" concept — does the morning's own net price move (the "result") relative to the volume behind it (the "effort") predict whether the rest of the session continues that move? Genuinely distinct from Kaufman's own morning Efficiency Ratio (v22.201, NULL, a PATH-LENGTH-normalized measure, no volume involved) and from the Initial-Balance-bias screen (v22.52, NULL, which uses which side of the IB midpoint price sits on, not the morning's own net move normalized by volume).

**"LOW EFFORT, HIGH RESULT" account** (a large net move on comparatively low volume): CONTINUATION — a genuinely efficient, low-resistance move continues easily. **"HIGH EFFORT, LOW RESULT" account** (heavy volume producing comparatively little net movement): REVERSAL/EXHAUSTION — churning volume that fails to move price is a classic absorption signature. Both directions tested for each regime, no asymmetry assumed.

## 2. Construction

`scripts/mnq_effort_vs_result_continuation_evidence_gathering.py`. RTH-only, OHLC+volume. Morning window = RTH open through 10:30 ET. effort_result_ratio = |morning net move| / (morning volume causally normalized by its own trailing 20-day average), terciled within each block. Direction = sign(morning net move). Forward return = remainder-of-session.

## 3. Result

No cell significant in either block, any tercile (dev best p=0.3787; validation best p=0.1220). No discrimination between terciles — all three lean the same (continuation) direction in validation with similar magnitude; development is mixed and inconsistent.

## 4. Classification

**NULL** — neither the unconditional effect nor the discrimination hypothesis is supported.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
