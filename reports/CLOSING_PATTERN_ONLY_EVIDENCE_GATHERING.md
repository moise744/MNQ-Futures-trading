# Evidence-Gathering: Kevin Davey Entry #31 "Closing Pattern Only" (3-Close Monotonic Ordering) — A Clean, 2020-Concentrated Null in Both Directions

**Not a pre-registered hypothesis test. No variant-budget cost.** From Kevin Davey's own book (`reports/PHASE1_ENTRYEXIT_NOTES.md`, Entry #31) — a simple 3-consecutive-close monotonic-ordering pattern. The single most distinctive fact the author states about this exact pattern: it is profitable LONG-ONLY (continuation) in metals, but the OPPOSITE (reversal) version of the IDENTICAL rule is profitable in energies — a genuine same-rule sign-flip between instruments, not merely "works in some markets." This makes MNQ's own sign honestly unknown a priori, so this screen tests both interpretations openly.

Novelty confirmed: distinct from Hypothesis VVV (3-consecutive-1-MINUTE-BAR directional persistence, a different timescale and signal definition) and from every already-closed streak/momentum construction.

## Design

Daily MNQ bars, full 2020-2024. A qualifying pattern day t: closes at t-2, t-1, t strictly monotonically increasing (up-pattern) or decreasing (down-pattern). Entry at day t+1's open, exit at day t+1's close (a 1-day hold, matching this pattern's own deliberately simple construction — no additional filter). Both CONTINUATION (bet the pattern direction persists) and REVERSAL (the mirror) interpretations scored from a single pass.

## Result

`scripts/closing_pattern_only_evidence_gathering.py`. 637 qualifying pattern days (390 up-patterns, 247 down-patterns).

| Interpretation | n | mean pts | p | win rate |
|---|---|---|---|---|
| Continuation | 637 | −6.5856 | 0.2849 | 49.9% |
| Reversal | 637 | +6.5856 | 0.2849 | 50.1% |

Neither interpretation clears the 2.0pt materiality floor or approaches significance — a clean, essentially exact-mirror null (expected, since the two are algebraically opposite of each other).

**A real, disclosed 2020-concentration pattern, the same red flag already documented repeatedly elsewhere in this project's history**: the continuation interpretation's year breakdown shows 2020 alone individually significant and large (n=114, mean=−29.62pt, p=0.0206), while 2021–2024 are all weak and non-significant, with the sign even flipping in 2023–2024 (+5.92pt, +1.74pt). This is the same single-year-dominance signature that has already correctly disqualified several other free-screened candidates this session — a further, not chased, red flag rather than a lead.

**Up-pattern-only vs. down-pattern-only breakdown** (an author-noted within-instrument-asymmetry check): up-patterns show essentially nothing (n=390, mean=+0.03pt, p=0.997); down-patterns show a modestly larger, still non-significant lean (n=247, mean=−17.03pt, p=0.120) toward the down-pattern's own REVERSAL. Not chased further given the already-established 2020-dominance concern and the overall pooled result's own decisive lack of significance.

## Interpretation

Both candidate interpretations of Entry #31's own construction — continuation and reversal — are clean, uninformative nulls on MNQ, with the only nominal significance traced to a single already-flagged anomalous year. This closes the pattern as tested; a different holding period, a stricter (4+ close) monotonic-ordering requirement, or a session/volatility-regime filter are all named as legitimate distinct future candidates, not pursued here (RESEARCH_RULES.md 0.7/0.21).

## Disposition

Closed. **MNQ variant budget unaffected: 191 of 205 used, 14 remaining.**
