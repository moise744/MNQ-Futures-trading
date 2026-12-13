# Evidence-Gathering: Session-Open Reference-Price Trend Filter + Breakout Trigger — Clean Null

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `reports/
FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`: "Session-Open Reference-Price Trend" — trend classified by
price's position relative to the most recent major session-open level, explicitly NOT any moving average
("every single moving average... is a blend of past history... by definition a lagging value"). For a US
equity-index future specifically, the source's own stated reference levels reduce, for MNQ's own RTH session,
to a single fixed level: that day's own RTH open price (the Asia/London reference levels both precede RTH,
and no later reference level occurs before RTH ends).

Paired with the SAME 1-minute breakout trigger already tested this round for "rocket"/"dumpster fire" (an
8-period-SMA deviation trigger, clean null when gated by an hourly moving-average trend filter) — swapping
ONLY the trend-filter definition (session-open reference vs. hourly MA), a genuine single-variable isolation
test directly addressing the source's own explicit critique of lagging moving-average trend filters.

## Result

`scripts/session_open_reference_trend_evidence_gathering.py`, self-tested. Dev block 2020-2023: n=24,019
trades, mean=+0.0897pt (not significant, p=0.419), win rate 57.0% — again landing almost exactly on the R:R-
implied breakeven (57.1%), the same signature already seen for the hourly-MA-filtered version. Both directions
and all four years weak/non-significant.

## Disposition

A clean null, and a genuinely informative one: it rules out the "the hourly-MA trend filter was the problem"
explanation for rocket/dumpster-fire's own earlier null — swapping in the source's own preferred, non-lagging
trend definition changes nothing. The breakout-trigger construction itself carries no detectable edge on MNQ,
independent of which trend filter gates it. Not escalated. **MNQ variant budget unaffected: 190 of 205 used,
15 remaining.**
