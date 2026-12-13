# XAU/USD Phase 5 — Hypothesis H6 Results: Real-Yield Sensitivity — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H6_PREREGISTRATION.md`, frozen before this test ran, with the H4-derived sign-gating fix built in from the start.

## Result

**FALSIFIED.** Correlation between monthly real-yield (FRED DFII10, 10Y TIPS) change and next-month gold return, development block (2003-05 → 2018-12): **r = +0.0914**, 95% CI **[−0.0574, +0.2156]**, **p = 0.230** — not significant. n=187 monthly observations.

The point-estimate sign is **positive** — nominally opposite the predicted mechanism (rising real yields should predict gold *under*performance, i.e., a negative correlation) — but since the result does not clear p<0.05 in the first place, this is a plain statistical null, not the "significant-but-wrong-signed" case the pre-registration specifically built a gate for (that distinction mattered for H4; here Gate 1 fails on significance alone, the sign is moot).

## Interpretation

Another genuinely notable null, in the same spirit as H3: real-yield sensitivity is arguably *the* most textbook, most-cited gold-macro relationship in the empirical literature (Erb & Harvey and a substantial following body of work), and it shows **no significant relationship at all** on XAU/USD's own monthly return sequence over this development period. As with H3, this is not a claim that real-yield sensitivity is false everywhere or forever — it is a specific, honest statement about this specific test: a monthly-change specification over 2003–2018 does not detect it. Possible reasons this project does not resolve here (stated as open questions, not conclusions): the relationship may operate at a different (longer or shorter) horizon than monthly; it may be regime-dependent (concentrated in specific periods, e.g. the post-2008 zero/negative-real-rate era, rather than uniform across the whole sample) rather than a constant linear relationship; or it may genuinely not hold as strongly for gold specifically as commonly assumed. Any of these would be a new, separately-justified hypothesis (0.19), not explored here.

Two of this track's five macro/cross-market-flavored tests (H5, H6) are now null; H3 (momentum) also null. Three of six tests total have been clean falsifications of well-evidenced mechanisms, one (H2) Category B, one (H4) a caught wrong-signed falsification. This is a normal, honest pattern for early-stage disciplined research, not a sign of a broken framework — exactly mirroring the MNQ track's own long-run experience.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** Per 0.22, a different tenor, cadence, or regime-conditioned specification would each be a new, separately-logged variant with its own justification — none pursued here.

## Variant budget

Trial logged: `hypothesis_id="XAU_H6_real_yield_sensitivity"`, trial_id 6, phase 5. **Cumulative XAU/USD trial count: 6 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #7 — **gold/silver ratio mean-reversion** — is next, using XAG/USD data acquirable via the same Dukascopy downloader already used for XAU/USD (no new vendor).
