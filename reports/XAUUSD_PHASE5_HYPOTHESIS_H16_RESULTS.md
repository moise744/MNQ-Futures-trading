# XAU/USD Phase 5 — Hypothesis H16 Results: Safe-Haven Co-Movement with VIX — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H16_PREREGISTRATION.md`, frozen before this test ran.

## A previously-flagged blocker, resolved rather than left assumed

Phase 4 deprioritized this candidate for lacking an owned risk proxy. Re-checked rather than left assumed-blocked: FRED's VIXCLS was reachable via the same free endpoint already used for Treasury yields (`scripts/download_fred_vix.py`) — confirming RESEARCH_RULES.md 0.18's own discipline of checking before accepting a block as permanent paid off here.

## Result

**FALSIFIED.** Contemporaneous correlation between daily VIX change and gold return, full sample (2008–2018): **r = −0.0168**, 95% CI **[−0.0834, +0.0471]**, **p = 0.608**. n=2,869, a well-powered sample. The point estimate is nominally negative (opposite the safe-haven prediction), though moot since not significant either way.

## The pre-registered acute-stress check — and why the answer is more interesting than a simple pass/fail

Phase 1 flagged, in advance, that gold's safe-haven behavior might not be uniform — that acute, liquidity-driven crises (2008 being the standing example) can see gold sell off *with* risk assets initially, deleveraging trumping safe-haven demand, with any haven bid emerging only later. The pre-registered secondary check tested this directly rather than leaving it a hand-wave:

| Subset | n | r | p |
|---|---|---|---|
| Acute (top decile \|ΔVIX\|, ≥2.53) | 287 | −0.0173 | 0.823 |
| Routine (remaining 90%) | 2,582 | −0.0236 | 0.303 |

**Both subsets show essentially the same null pattern.** This is itself informative: it is not that gold shows a real safe-haven relationship on routine days that breaks down specifically during acute stress (which is what Phase 1's caveat anticipated might be found) — there is no detectable *same-day* relationship in either regime, at this daily contemporaneous resolution, full stop. The honest reading: on XAU/USD's own daily data, "gold rises when VIX spikes" does not hold as a simple, immediate, mechanical co-movement — whatever safe-haven behavior gold shows historically (and there is a large narrative literature asserting it does, often around specific, memorable episodes) is not captured by a same-day linear relationship with VIX across this sample. This does **not** rule out a lagged relationship, an equity-index-specific (rather than VIX-specific) relationship, or an effect concentrated in a small number of extreme, narratively-memorable episodes rather than a systematic linear pattern across all stress days — any of those would be a new, separately-justified hypothesis, not a re-run of this one.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A lagged version, an equity-index-based proxy instead of VIX, or an episode-based (rather than linear-correlation) construction would each be a new, separately-logged variant (0.19).

## Variant budget

Trial logged: `hypothesis_id="XAU_H16_safe_haven_vix_comovement"`, trial_id 16, phase 5. **Cumulative XAU/USD trial count: 16 of 50 declared.**

## Track status

Sixteen hypotheses tested. One Category B (H2), one supported-descriptive-only (H12), one confirmatory-but-untradable regime study (H14), thirteen clean falsifications.
