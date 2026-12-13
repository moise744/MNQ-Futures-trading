# Evidence-Gathering: "Rising-Cross Higher-Low" Continuation — Null (Win Rate Below the R:R-Implied Breakeven)

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `reports/
FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` (RESEARCH_RULES.md §0.25-authorized source): a two-condition entry —
(1) an 8-period-SMA crossover at a level more extreme than the prior same-direction crossover, AND (2) the
triggering candle's own low (long)/high (short) confirming versus the immediately prior bar. Stop/target
translated from the source's own stated gold ratio (7 ticks target/15 ticks stop, ≈0.47:1, implying a 68.2%
breakeven win rate) applied proportionally to an MNQ-appropriate, bar-derived stop distance rather than
porting gold's own absolute tick counts (RESEARCH_RULES.md 0.12's non-transfer principle).

## Result

`scripts/rising_cross_higher_low_evidence_gathering.py`, self-tested (passed cleanly). Dev block 2020-2023,
genuinely sequential: n=9,447 trades, mean=-0.1511pt (not significant, p=0.126), **win rate=64.0%** — a
respectable-looking win rate in isolation, but **below the 68.2% breakeven this specific R:R requires**,
consistent with the resulting small negative mean. Both directions negative (long -0.01pt/64.9%, short
-0.32pt/63.0%); year-by-year mixed, none individually significant. The source's own self-reported win rate
(67.8-74.5%, ~40 trades on gold) does not replicate on MNQ's own much larger, independently-measured sample
(64.0%, n=9,447) — an informative gap between a small self-reported sample and this project's own measurement,
consistent with RESEARCH_RULES.md 0.12's standing skepticism toward self-reported practitioner performance claims.

## Disposition

Not escalated — a clean, well-powered near-null landing on the wrong side of its own implied breakeven, not a
promising near-miss. Closes this candidate from the Kathy Lien corpus. **MNQ variant budget unaffected: 190 of
205 used, 15 remaining.**
