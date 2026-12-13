# PREREG v23.154: ODM1-T-BRK definition robustness (overnight loop, angle 15)

**Written 2026-10-18 ~01:40 Kigali, before running.**

**Why:** angle 1 (v23.140) is tonight's only pass. RESEARCH_RULES.md §4.12 requires a threshold-artifact check: does the breakout effect survive reasonable changes to how "breakout" is defined? This is diligence on a forward-only idea; the frozen rule is unchanged.

**Variants** (the OUTSIDE/INSIDE split as in v23.140, except as stated):
- **V1:** the threshold is moved 10% of the prior range *inside* the range (prior high − 0.1 × prior range for longs, prior low + 0.1 × prior range for shorts).
- **V2:** the threshold is moved 10% of the prior range *outside* the range.
- **V3:** the range is the prior **two** sessions' high/low (both within 6 calendar days; no year boundary in era B).
- **V4:** the comparison uses the 09:34 close (the signal bar) instead of the 09:35 entry open.

**Robust** if OUTSIDE − INSIDE > 0 (pooled) in **both eras for all 4 variants**. Otherwise the BRK idea is flagged as definition-fragile. Sub-periods are reported.

**Reporting:** counted in the overnight family as diligence. No rescue.
