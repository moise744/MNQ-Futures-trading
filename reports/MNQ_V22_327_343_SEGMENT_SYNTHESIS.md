# MNQ Track B Segment Synthesis (v22.327–343)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.343+)
**Status:** Framework-only synthesis, mirroring the established checkpoint precedent (v20.7, v21.7, v22.14/22/31/48, v22.176, v22.281/289, v22.313/316, v22.320). No new hypothesis tested, no result altered, not logged against any variant budget.

## 1. Scope

This segment (17 dated RESEARCH_RULES.md entries, v22.327 through v22.343) continued the standing autonomous Track B search per the owner's own repeated "never stop" instruction. It worked through three successive phases:

**Phase A — Reference-level activity-regime filter recipe** (v22.327–330, 4 screens): systematically applied the one filter recipe already proven twice on `MNQ_CAA1`/`XAUUSD_ARLB1` (v22.206–210 — conditioning a candidate's own entry on the activity/range regime of the SAME window its own reference level is built on) to four other MARGINAL/ACTIVE-list candidates that had never received it. **Result: 0/4 transferred** — every attempt showed either a clean null or a cross-block ordering flip, including the structurally closest possible analog (overnight-range conditioning on the overnight-level candidate). **Conclusion: the recipe's own success appears specific to `MNQ_CAA1`/`XAUUSD_ARLB1`'s own particular construction shape (static, single-touch level tests with a heavy-volume or breakout trigger), not a generalizable lever.** Closed as exhausted.

**Phase B — Roll-implied illiquidity conditioning** (v22.331–333, 335–336, 5 screens): applied the intraday/daily Roll (1984) implied-spread estimator (already validated as a magnitude classifier, v22.290–291) as a conditioning variable on 5 different candidates. **Result: 2/5 partial/MARGINAL** (swing-structure-break — a genuine cross-block match at the same horizon, HIGH-illiquidity/15m, with reasonable year-by-year sign consistency; overnight gap-fill — full 10/10-cell sign consistency but significant cells at different horizons in each block), **3/5 clean NULL** (multi-day-extreme intraday, prior-day-level sweep-reclaim, breakout-absorption-failure). A moderately more productive lever than Phase A, but still no genuine same-horizon two-gate pass. Closed as exhausted.

**Phase C — Fresh base mechanisms** (v22.334, 337–343, 8 screens): pivoted away from conditioning cuts entirely to genuinely new directional constructions:
- Liquidity-deterioration streak (Roll-spread acceleration + price direction) — NULL.
- Swing-break "retest and hold" (the classic discretionary "break, retest, continue" pattern) — **MARGINAL for REVERSAL**, actively contradicting the classic continuation belief in development (p≤0.002 at all 3 horizons, n=9,440), fading (not flipping) in validation.
- VWAP slope reversal (a smoothed trend-following use of VWAP, not a level) — NULL.
- Momentum ignition (streak persistence × monotonic range expansion, a Phase-F combination) — NULL.
- Overnight-level confirmed-breakout continuation (the complement of the already-tested sweep-failure-reclaim fade) — **MARGINAL for CONTINUATION**, decisive in development (p≤0.004 at 5m/10m, n=175), fading with a partial sign drift in validation.
- Nested triple-inside-bar breakout — NULL (power-limited, n=56–61).
- First VWAP cross of the day (a discrete one-time-per-day event) — NULL.
- Overnight VWAP position within its own range (a close-location-value analogue for the whole overnight session) — NULL (a genuine date/Timestamp comparison bug caught and fixed before trusting the result).

## 2. Tally

| Phase | Screens | MARGINAL/partial | NULL |
|---|---|---|---|
| A — reference-level filter recipe | 4 | 0 | 4 |
| B — Roll-spread conditioning | 5 | 2 | 3 |
| C — fresh base mechanisms | 8 | 2 | 6 |
| **Total** | **17** | **4** | **13** |

**Zero two-gate passes. Zero formal registrations this segment.** MNQ-OHLC ledger remains 3/60 used, XAU-OHLC 1/60 used — unchanged throughout.

## 3. Central findings

1. **Conditioning-variable levers show real but modest, inconsistent transfer.** Neither the reference-level activity-regime recipe nor Roll-spread illiquidity conditioning generalizes reliably across candidates — each worked on 0–2 of 4–5 attempts, with the successes themselves not clearing a full same-horizon two-gate standard. This is consistent with the book-grounded competitive-liquidity-erosion account (v22.0): a conditioning scheme, once discovered to sharpen one candidate, is not automatically a general-purpose lever — each application must be tested fresh, exactly as this segment did.

2. **Two genuinely informative negative results on classic discretionary patterns.** The "break, retest, continue" screen (v22.337) decisively contradicts, rather than merely fails to confirm, one of the most widely-taught setups in discretionary trading — a real, sizeable development-block effect (n=9,440) favors REVERSAL, not continuation. This is valuable Discovery-phase knowledge regardless of its own MARGINAL classification.

3. **A methodological catch worth carrying forward**: the overnight-VWAP-position screen's own date/Timestamp comparison bug (`pd.to_datetime`-converted daily index vs. a plain `datetime.date` array, comparing unequal) is a genuinely new failure mode for this program's own family of "iterate over daily events, look up a forward return in the full-resolution series" scripts — distinct from the already-documented lookahead, stale-bar, and timezone bugs. Any future script using this pattern should compare `.date()` to `.date()`, never a raw Timestamp to a date array.

## 4. Next steps, not decided

- Continue fresh base-mechanism hunting (the only lever with any remaining, unexhausted headroom this segment).
- Consider the still-untested heavier `BookBuilder` full-order-book queue-depletion path (flagged repeatedly, a real resource-cost decision, case neither strengthened nor weakened this segment).
- Consider a parallel XAU/USD-side sweep of any of this segment's own fresh mechanisms not yet cross-tested on gold.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — synthesis, not a hypothesis test. `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout the segment.
