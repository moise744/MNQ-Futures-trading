# Evidence-Gathering: Moving-Average-Deviation ("Stretch") Reversion — Clean Null

**Not a pre-registered hypothesis test.** An explicitly flagged, never-tested candidate from this project's
own book-mining notes (`PHASE1_CHEATCODES_NOTES.md` Q_CC5.1, Kevin Davey's "Algo Trading Cheat Codes," rank-6
source). Confirmed distinct from Hypothesis E (which used an N-day directional run length, not distance from a
moving average) before testing.

## 1. The claim

Price far from its own 20-day moving average (measured in ATR units, causal/lagged) should revert toward it —
far below reverts up, far above reverts down.

## 2. Results

**Check 1 (far below MA → expect reversion up)**: nothing significant at any horizon — 1d p=0.649, 5d p=0.682,
20d p=0.998.

**Check 2 (far above MA → expect reversion down)**: same — 1d p=0.985, 5d p=0.950, 20d p=0.666.

**Check 3 (most extreme 3% — should show the strongest reversion)**: still null, and the extreme-low subset is
if anything wrong-signed (mean −54.24 pts at 5d, should be positive for reversion).

**Check 4 (regime breakdown)**: only 2023 individually notable (n=17, p=0.012), other years null — not a
stable pattern, likely a small-sample artifact.

## 3. Disposition

**Closed at the Discovery stage, cleanly.** No variant-budget cost. This closes the one explicitly-flagged
candidate from the Kevin Davey book corpus that had been sitting untested; the AND-combination-of-signals
finding from the same chapter remains a noted methodological point for any future multi-signal design, not a
standalone testable claim.
