# PRE-REGISTRATION v23.198: Tom Sosnoff's position-sizing rules on ODM1-T (owner request)

Written 2026-10-24, before any number below is computed. Engineering on the frozen ODM1-T trades: R per trade from `odm1t_levers.entries/sim/net_bp`; era A = 2012-19 CFD (selection), era B = 2020-25 MNQ (validation).

**Evaluation.**
- Start $200, 36 months, block bootstrap of whole months, 10,000 paths (as in v23.175).
- Report median / 10% worst / 10% best / P(≤ $50).
- Also a realistic-edge version (−0.06R per trade) and the actual-order path.

**Rules.**
- **S0 fixed fractional 5%.** Baseline; already the recommended band (v23.175).
- **K1 / K2 / K4: full / half / quarter Kelly.** f* comes from era A only (computed in-script as mean R / var R) and is applied unchanged to era B. Reported, not selected; v23.175 already showed that full Kelly is fragile.
- **V1 implied-volatility-scaled.** risk = 5% × clip(median VXN over the prior 250 sessions / prior-day VXN, 0.5, 2.0). Bigger when Nasdaq implied vol is low, smaller when high: his "volatility adjusted", on top of ODM1-T's own ADR-based R. VXN is the CBOE free history, prior-day close only (PIT).
- **P1 "prove concept" tranches.** Levels 2.5% / 3.5% / 5%, starting at 2.5%. At each 3-month checkpoint on the trade calendar (every 18 trades, about 3 months at ODM1-T's frequency): if the account is higher than at the last checkpoint, go up one level (max 5%); if lower, go down one level (min 2.5%). Never above 5%, never martingale.
- **C2 conviction 2x.** Double risk (5% → 10%) on the strongest opening moves (above the causal 90th percentile). Already tested in v23.177 (the STRONG tier reversed in era B); re-reported for completeness, not selected.
- **M1 martingale** (illustration only, forbidden as a rule by RESEARCH_RULES.md §4.7): 1% base, double after every loss, reset after a win, capped at the whole account.

**Selection / validation.** Only V1 and P1 are candidates for adoption.
- Era A: median ≥ S0 median AND ruin ≤ S0 ruin + 1pp.
- Era B: the same test.
- PASS only if both eras pass.
- A FAIL is logged with no rescue (no other clip bounds, levels or checkpoint lengths).

**Reading rule.** Sizing never creates an edge (§22). The question is only whether a rule gives a better trade-off between growth and ruin than flat 5%.
