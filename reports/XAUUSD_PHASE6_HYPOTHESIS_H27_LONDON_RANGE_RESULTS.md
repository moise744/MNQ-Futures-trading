# XAU/USD Phase 6 — H27 Regime Conditioning Results: London-Range-Conditioned PM Fix Pre-Drift

**Track:** XAU/USD. **Phase:** 6 (Regime/Condition Discovery), a follow-up on the already-established Category
B finding H27. Pre-registration:
`reports/XAUUSD_PHASE6_HYPOTHESIS_H27_LONDON_RANGE_CONDITIONING.md`, frozen before this result was seen.

## Result

**The pre-fix drift concentrates meaningfully on higher-activity days, mirroring H14's own precedent for H2.**

| Group | n | Mean (pts) | 95% CI | p |
|---|---|---|---|---|
| Pooled (H27's own original result) | 3,511 | +0.1866 | — | 0.0000 |
| **Above-median London-session range** | 1,755 | **+0.3176** | [+0.1374, +0.4916] | **0.0010** |
| Below-median London-session range | 1,756 | +0.0556 | [−0.0142, +0.1350] | 0.1300 (not significant) |

The above-median-range half's effect is roughly **70% larger** than the pooled H27 estimate, and remains
clearly significant on its own. The below-median half is far weaker and not even individually significant —
the pooled H27 result is substantially, though not entirely, carried by days with genuinely more London-session
trading activity, exactly as the conditioning mechanism (more activity = more fuel for the fix's own
concentrated flow to move price) predicted.

**Decision: CONCENTRATES (significant, larger than pooled) BUT STILL SHORT OF COST.** Even the above-median
group's mean (+0.3176) remains well short of H27's own established worst-case round-trip cost (1.8689pt) — a
~5.9× gap, better than the pooled result's ~10× gap, but not close to economically tradable.

## DSR check

Above-median-group Sharpe = +0.0841. Naive PSR ≈ 0.0000. Expected max Sharpe under null (N=35) = +0.8289. DSR
≈ 0.0000 — fails, consistent with H27's own already-established DSR-failed status.

## Interpretation

This sharpens, without changing, H27's own conclusion — exactly the same pattern H14 established for H2. The
mechanism's own predicted concentration is real and statistically confirmed (a genuine, informative regime
signal), but even in the most favorable identifiable subset, the effect remains an order of magnitude short of
tradability. This is useful, disclosed evidence about *where* the pre-fix drift mechanism is strongest — real
value for anyone doing future strategy-engineering work on this finding, or on other benchmark/fixing-type
mechanisms — but does not itself create a deployable edge.

## Disposition

**Closed as a Phase 6 diagnostic — does not change H27's own Category B (DSR-failed) classification.** A
tercile split, a different conditioning window, or conditioning on a different variable (day-of-week,
month-end proximity) would each be a new, separately-logged variant (0.19) — not pursued here without a fresh,
independent justification, and given the concentration effect, while real, remains far short of the roughly
6-10× gap needed, further slicing this same finding is unlikely to be the best use of remaining budget.

## Variant budget

Trial logged: `hypothesis_id="XAU_H35_h27_london_range_conditioning"`, trial_id 35, phase 6. **Cumulative
XAU/USD trial count: 35 of 50 declared — 15 remaining.**
