# Evidence-Gathering: Multi-Touch-Then-Break Continuation — Clean, Well-Powered Null

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `reports/PHASE1_VIDEO_
TRANSCRIPTS_NOTES.md` catalog entry 3 (videos 1-3): *"when price tests the same support/resistance level...
multiple times without breaking, then finally breaks through, enter in the direction of the break."*

## Construction

Genuinely distinct from the already-closed double-top/bottom construction (which FADES a third touch of a
twice-tested level — a reversal trade): this trades WITH a genuine BREAK of a twice-tested level instead — the
opposite direction and opposite mechanism. Reused double_top_bottom's own already-verified `find_swings()`
(legitimate only for historical reference points — touches 1 and 2, always fully resolved before any live
decision) and `valid_gap()` (≥10pt retrace, ≥30min elapsed, establishing a genuine "tested and held" level).
The entry trigger — the level finally breaking — is detected via a purely causal forward scan (first bar whose
CLOSE clears the level by more than `LEVEL_TOLERANCE`), mirroring the same lookahead-safety discipline already
applied to double_top_bottom's own touch-3 detection. Neutral 15pt stop/target, matching the reused convention.

## Result

`scripts/multitouch_break_continuation_evidence_gathering.py`, self-tested (one self-test bug caught and fixed
before trusting the real result: the synthetic break magnitude needed to clear `LEVEL_TOLERANCE` beyond the
level, not merely exceed it nominally). Dev block 2020-2023: **n=11,423 genuinely sequential trades**, mean=
**+0.02pt**, p=0.8957, win rate 49.6% — an essentially exact coin flip. By level kind: resistance breaks (long)
+0.26pt/50.6%; support breaks (short) -0.25pt/48.5% — opposite-signed, cancelling out. Year-by-year is mixed
with no consistent direction (2020 +0.47pt near-miss, 2021 -0.57pt significant negative p=0.031, 2022 -0.24pt,
2023 +0.39pt near-miss).

## Interpretation

A decisive, well-powered, genuinely uninformative null — this specific "repeated test then break" continuation
claim shows no detectable edge on MNQ's 1-minute data, in either direction, at this construction. Consistent
with the source's own acknowledged weakness (no named loser — a pure chart-pattern claim, not a stated
mechanism) and with this session's broader emerging pattern that momentum/breakout-flavored constructions on
MNQ's 1-minute tape have repeatedly failed to show a real edge.

## Disposition

Closed, decisively. **MNQ variant budget unaffected: 190 of 205 used, 15 remaining.**
