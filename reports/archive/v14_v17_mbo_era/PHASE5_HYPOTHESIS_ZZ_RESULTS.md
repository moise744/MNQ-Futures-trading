# Phase 5 — Hypothesis ZZ Results: 2-Year Treasury Yield vs. MNQ — NOT SUPPORTED

**Result: NOT SUPPORTED**, exactly per the frozen decision rule. Script: `scripts/phase5_hypothesis_zz_2yr_yield.py`.

## 1. Result

| Horizon | n | r | p |
|---|---|---|---|
| **1d (primary)** | 958 | −0.0362 | 0.3244 |
| 5d (secondary) | 954 | −0.0625 | 0.0824 |

**Decision: NOT SUPPORTED** — primary 1-day horizon correctly signed but not significant.

## 2. On the secondary 5-day near-miss — explicitly NOT chased, citing this session's own direct precedent

The 5-day secondary result (p=0.0824, correctly signed) is a near-miss of the same shape SS's own secondary
observation showed (p=0.0420) — and this project has **direct, same-session evidence of what happens when that
exact move is made**: Hypothesis TT tested SS's own secondary observation fresh on the 2024 validation block,
and it did not replicate — the sign flipped entirely (r=−0.0731 → +0.0376). Given that precedent, spending
another trial to test this near-miss fresh would very plausibly produce the same non-replication, and per
RESEARCH_RULES.md 0.21 this is treated as a reasonable deprioritization rather than a new trial — not because
near-misses can never be real (the Monday-RTH effect's own PP→QQ thread shows they sometimes are), but because
this specific class (a secondary, non-primary-horizon macro-correlation near-miss) has already been tested once
this session and failed.

## 3. Disposition

**Closed as NOT SUPPORTED (RESEARCH_RULES.md 0.17 Category A).** Completes the three-way rates-channel family on this
track (curve slope, 10yr real yield, 2yr nominal yield) — all three now closed, none independently confirmed.

## 4. Variant budget

Trial logged: `hypothesis_id="H_ZZ_2yr_yield_vs_mnq"`, trial_id 80, phase 5. Genuine MNQ trial count now
**77 of 85, 8 remaining.**
