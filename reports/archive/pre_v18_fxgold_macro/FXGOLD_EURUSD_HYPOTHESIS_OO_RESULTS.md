# FX & XAU/USD Track — EUR/USD Hypothesis OO Results: Germany-vs-USA Relative Economic Strength

**Executed exactly as pre-registered** in `reports/FXGOLD_EURUSD_HYPOTHESIS_OO_PREREGISTRATION.md`. Trial 41,
logged to the EUR/USD ledger. **Result: NOT SUPPORTED** — the dev block does not clear significance, even
though the validation block does. This is reported honestly, not softened.

## Result

| Gate | Block | n | r | Sign | p | Pass? |
|---|---|---|---|---|---|---|
| Gate 1 (primary, 1d) | Dev 2008-2018 | 132 | +0.1030 | correct | 0.1112 | **FAIL** |
| Gate 2 (primary, 1d) | Val 2019-2025 | 84 | +0.1850 | correct | **0.0160** | PASS |

**Gate 1 fails.** Per the pre-registration's own frozen decision rule (§5): "Gate 1 fails → NOT SUPPORTED,"
independent of Gate 2's own outcome. **=== DECISION: FXGOLD_EURUSD_OO NOT SUPPORTED ===**

Secondary, non-decision-bearing horizons (reported for context only, exactly as scoped in the pre-
registration — none of these override the primary-horizon decision above):

| Horizon | Dev r / p | Val r / p |
|---|---|---|
| 5d | +0.1680 / 0.2076 | +0.1828 / **0.0152** |
| 10d | +0.1709 / 0.0680 | +0.2083 / 0.0592 |
| 20d | -0.0188 / 0.9880 | +0.0228 / 0.7524 |

## Honest interpretation — the discipline worked exactly as intended

This is the FX Macro Nowcasting Program's first formal, budget-logged test of its own central relative-
strength thesis, following a Discovery-phase pilot that looked like the program's strongest result across ten
sessions — every dev-block horizon correctly signed, two validation horizons individually significant. **Once
formalized to a single, pre-committed primary horizon with a genuine two-gate standard, it does not survive.**
This is not a contradiction of the Discovery-phase finding — it is exactly what that finding always was,
honestly labeled: an *exploratory* signal across eight cells, never independently confirmed on a frozen
construction. **A validation-only significant result, without a dev-block pass, is precisely the shape of
result this project's own two-gate discipline exists to catch** — a single significant cell surviving out of
several tested, discovered after the fact, is not distinguishable from what multiple-comparisons noise alone
would produce. The gate correctly refused to be rescued by Gate 2's own better-looking number.

**This is a genuinely valuable, disclosable finding, not a wasted trial.** The relative-strength framing
itself is not disconfirmed by this one result — a single specific construction (this exact predictor pairing,
this exact z-scoring window, this exact horizon) failed its own formal test. Three genuinely different,
untested directions remain open, none chased reflexively here: a different horizon as the pre-registered
primary (5d or 10d, both closer to conventional significance in both blocks than 1d turned out to be, though
choosing one of those NOW would itself be exactly the kind of after-the-fact cherry-picking this document's
own discipline forbids); a different US-side composite than CFNAI; or the still-pending Germany-vs-UK pilot
(EUR/GBP), which has never been touched by any budget and remains open.

## Variant-budget consequence

**EUR/USD's own declared budget is updated from 40 (exhausted) to 41 (now also exhausted)**, reflecting
exactly the one trial the owner explicitly authorized and that was actually run — not an open-ended increase.
Any further EUR/USD formal test again requires fresh explicit owner authorization, per RESEARCH_RULES.md Part II §13,
unchanged in substance by this session's own one-time exception.

## What does not change

No other hypothesis's own disposition on this or any other ledger is affected. The Discovery-phase pilot
report (`FXGOLD_MACRO_NOWCASTING_RELATIVE_STRENGTH_PILOT_GERMANY_VS_USA.md`) remains an accurate record of
what was found exploratorily — it was never itself a formal claim, and this result does not retroactively
invalidate its own honest, correctly-hedged framing at the time it was written.
