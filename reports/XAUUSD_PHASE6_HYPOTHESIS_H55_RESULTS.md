# XAU/USD Phase 6 — Hypothesis H55 Results: Combined GVZ + Move-Size Conditioning on H2 — FALSIFIED Under the Cost Gate, But a Clean, Striking Dose-Response Pattern

**Decision: FALSIFIED under the frozen cost gate — statistically significant (p=0.0240) but not cost-net
tradable, matching H14's own disposition class exactly. This is not a wasted trial: it produces the
cleanest dose-response concentration pattern this track's own H2 mechanism has shown across any
conditioning tested to date.** Self-test passed cleanly on the first run. Executed exactly as pre-registered
in `reports/XAUUSD_PHASE6_HYPOTHESIS_H55_PREREGISTRATION.md`, using H2's own exact cost methodology; nothing
was adjusted after seeing the result.

## Result — a genuine dose-response pattern across all three conditioning states

| Subset | n | Mean | p |
|---|---|---|---|
| Neither large-move nor high-GVZ | 797 | +0.0280pt | 0.846 |
| Large-move only (H14's own conditioning) | 1,379 | +0.4248pt | 0.020 |
| High-GVZ only | 1,379 | +0.3809pt | 0.059 |
| **Both large-move AND high-GVZ (this trial's own primary test)** | **797** | **+0.6691pt** | **0.024** |

**Gate 1 (combined subset)**: mean=+0.6691pt, p=0.0240 — statistically significant. **Worst-case round-trip
cost for this subset (H2's own exact methodology): 1.6110pt.** Mean does not exceed cost. **FALSIFIED** per
the frozen decision rule.

## Interpretation — the pattern is the finding, not just the failed cost hurdle

The four-way breakdown shows an essentially clean, monotonic **dose-response relationship**: when neither
condition holds, the effect is indistinguishable from zero (+0.03pt, p=0.85); when either single condition
holds, the effect is real and roughly 14-15× larger (+0.38 to +0.42pt); when BOTH hold simultaneously, the
effect nearly doubles again (+0.67pt) — a combined effect **roughly 24× larger than the "neither" baseline**.
This is exactly the pattern H2's own stated liquidity-artifact mechanism predicts: the more evidence of
genuine overshoot (a large realized move AND elevated priced-in market volatility), the stronger the
subsequent reversion. This is now the second independent conditioning variable (after H14's own move-size
split) to show real concentration, and the two combine cleanly rather than one subsuming the other.

**Despite this clean pattern, the combined effect (+0.67pt) remains roughly 2.4× short of this specific
subset's own realistic round-trip cost (1.61pt)** — a real, honest shortfall, not glossed over. The
worst-case cost is itself notably HIGHER for this doubly-conditioned subset than the rough, approximate figure
used during Discovery-phase exploration (0.81pt) — a useful reminder that a quick approximate cost check can
meaningfully understate the real hurdle, and the formal methodology matters.

## What this closes and what it does not

**Closes this specific idea**: H2's own reversal mechanism, even at its most concentrated (both known
conditioning variables combined), does not clear this track's own realistic cost bar — a third, even more
specific regime cut (e.g., a stricter top-decile threshold on one or both variables) is a distinct, separately
motivated future candidate per this trial's own §4, not pursued here, and not obviously promising given how
much further the cost gap would need to close. **Does not affect** H2's own frozen Category B disposition, or
H14's own frozen falsified-but-confirmatory disposition (RESEARCH_RULES.md 0.7/0.22) — this is a new, additive
regime-discovery question. Does not affect any of the H50-H54 magnitude-forecasting findings either — GVZ's
own already-validated magnitude content is reused here as a conditioning input, not re-tested.

## What this establishes for the directional-mechanism question

This is a genuinely useful, honest data point in this track's own directional research: the magnitude-
forecasting predictors (GVZ specifically) DO connect meaningfully to an already-known directional mechanism's
own strength — the connection is real and mechanism-consistent, just not (yet, on this specific construction)
large enough to overcome realistic trading costs. This is a materially more encouraging finding than a clean
null would have been, even though the formal decision is FALSIFIED.

## Budget-free follow-up (2026-08-29, same day): does a MORE extreme threshold close the remaining gap? No — this specific family is now closed as a research direction.

Before considering whether to spend a further trial on a stricter threshold variant (explicitly named in this
document's own §4 as a legitimate distinct future candidate), a free Discovery-phase check pushed the
combined split from the median (this trial's own frozen threshold) to progressively more extreme cuts:

| Threshold | n | Mean | p | Worst-case cost | Exceeds? |
|---|---|---|---|---|---|
| Median (this trial) | 797 | +0.6691pt | 0.0240 | 1.6110pt | No |
| Top tercile | 434 | +0.7776pt | 0.0600 | 1.6864pt | No |
| Top quartile | 270 | +1.1737pt | 0.0430 | 1.7074pt | No |
| Top quintile | 197 | +1.2788pt | 0.0570 | 1.7522pt | No |

**The raw effect size does keep growing at more extreme cuts (as the dose-response pattern would predict),
but two structural headwinds keep it from ever clearing cost**: (1) the round-trip cost ALSO rises at more
extreme cuts — the highest-volatility, highest-conviction days are also the days with the widest bid/ask
spreads, a genuine structural link this specific strategy cannot escape by conditioning harder; (2) the
qualifying sample shrinks fast enough (797→197) that statistical power does not improve alongside the larger
effect — p-values bounce between 0.024 and 0.060 rather than steadily improving. **No threshold in this
family is likely to clear cost, and continuing to search progressively more extreme cuts hoping one does
would be exactly the kind of threshold-mining RESEARCH_RULES.md 0.7 exists to prevent.** This closes the H2→H14→H55
regime-conditioning family as a thoroughly-explored, non-tradable (though genuinely real and mechanism-
confirmatory) research direction — not logged as a further trial, since it changes no formal disposition and
was checked specifically to avoid spending one on a variant already shown unlikely to succeed.

## XAU/USD variant budget

Logged as trial `XAU_H55_session_reversal_gvz_and_move_conditioning` (trial_id 57) in
`reports/xauusd_variant_budget_log.jsonl`. **XAU/USD variant budget: 57 of 65 used, 8 remaining** (unchanged
by the budget-free follow-up above).
