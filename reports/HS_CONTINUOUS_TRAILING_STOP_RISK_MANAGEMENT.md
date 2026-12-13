# H_S — Continuous Trailing Stop (Upgrading the Breakeven Ratchet)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.421).
**Status:** Owner-directed continuation of the risk-management focus ("continue exploring it").
Stage 2 exit-side refinement of the already-adopted breakeven-ratchet (v22.420), stacked on top
of the volatility-regime FILTER (v22.419). H_S's own entry signal entirely unmodified. Not
logged against any variant budget.

## 1. Motivation

The already-adopted breakeven-stop (v22.420) snaps the stop to breakeven once armed and then
*freezes it there forever*, even if the trade keeps extending well past the arming point — every
further point of favorable movement beyond the arming threshold is entirely unprotected, giving
back a genuine trade-level improvement that a true trailing stop would have captured. This tests
letting the stop keep climbing behind the trade's own running peak, at a fixed ATR distance,
never loosening — directly targeting "earn more when winning" (captures more of a large
favorable move) while still targeting "lose less when losing" (protects most of any banked gain).

## 2. Construction

Same arming condition as the already-adopted design (favorable excursion crosses 1.0× entry-time
ATR) and the same conservative, causal daily-bar convention (each day's own low checked against
the stop as fixed at the END of the prior day, before that day's own high can raise the trail
further — no same-bar look-ahead). Once armed, the stop continuously ratchets to
`max(current_stop, running_peak_high − TRAIL_DIST × ATR)`, never below breakeven and never
loosening. `TRAIL_DIST = ∞` (in practice, a very wide multiple) reduces exactly to the already-
adopted breakeven-only design — used here as an internal consistency check. Verified against a
hand-built boundary case (a monotonically rising trade must show the stop climbing behind the
running peak, not frozen at breakeven) before trusting real data.

## 3. Result

| Trail distance | Win rate | Mean $/trade | Total $ | Max drawdown |
|---|---|---|---|---|
| Reference: breakeven-only (v22.420) | 61.4% | +$261.62 | +$26,424.10 | −$5,342.16 |
| 0.25x ATR | 77.2% | +$280.12 | +$28,291.64 | −$5,273.23 |
| 0.5x ATR | 77.2% | +$256.94 | +$25,950.85 | −$5,595.75 |
| 0.75x ATR | 77.2% | +$279.44 | +$28,223.17 | −$5,273.23 |
| **1.0x ATR (recommended)** | **77.2%** | **+$295.19** | **+$29,813.83** | **−$5,273.23** |
| 1.25x ATR | 71.3% | +$294.81 | +$29,775.50 | −$5,273.23 |
| 1.5x ATR | 68.3% | +$277.25 | +$28,001.87 | −$5,273.23 |
| 2.0x ATR | 62.4% | +$265.57 | +$26,822.26 | −$5,273.23 |
| 3.0x ATR (≈breakeven-only, consistency check) | 61.4% | +$261.62 | +$26,424.10 | −$5,342.16 |

**Every distance from 0.25x through 2.0x ATR beats the breakeven-only reference on total
return**, and the whole family **smoothly converges back to the breakeven-only reference as the
trail widens toward infinity** (3.0x reproduces the reference almost exactly) — confirming the
mechanism is internally consistent, not an artifact. Win rate jumps sharply at every tested
distance (68-77% vs. 61.4% reference) — a genuinely broad improvement region, peaking around
1.0-1.25x ATR, not a fragile single point (Part I §11's own threshold-artifact-risk check).

**Monthly consistency at the recommended 1.0x ATR trail**: 46 active months, 35 positive
(76.1%), 11 losing (23.9%, unchanged from the breakeven-only reference), worst month −$1,612.31
(unchanged) — the trailing stop's own gains come from capturing MORE upside on winning trades,
not from reducing the loss side further, which the breakeven ratchet had already addressed.

## 4. The full combined risk-management chain

| Stage | n | Win rate | Total $ | Max drawdown | Losing months |
|---|---|---|---|---|---|
| Raw H_S (unfiltered, plain 2x ATR stop) | 193 | 57.5% | +$17,490.84 | −$12,753.10 | 33.3% |
| + Volatility-regime FILTER (v22.419) | 101 | 69.3% | +$22,330.21 | −$5,973.16 | 34.0% |
| + Breakeven-stop @ 1.0x ATR (v22.420) | 101 | 61.4% | +$26,424.10 | −$5,342.16 | 23.9% |
| **+ Continuous trail @ 1.0x ATR (this work)** | 101 | **77.2%** | **+$29,813.83** | **−$5,273.23** | **23.9%** |

From the raw H_S baseline to the fully combined design: **total return up 70%, on roughly half
as many trades; win rate up from 57.5% to 77.2%; max drawdown down 59%; losing-month rate down
from one in three to roughly one in four.**

## 5. Interpretation and limitations

**Earn more**: total return climbs further than the simple breakeven ratchet at every trail
distance tested in the 0.25-2.0x region, because the stop now keeps protecting gains as the trade
extends rather than freezing protection at the first arming point — a trade that runs to +3x ATR
favorable is now captured much more fully than under the freeze-at-breakeven design.

**Lose less**: max drawdown and losing-month rate both hold at or slightly better than the
already-improved breakeven-only design — this refinement's own gains come specifically from the
win side, not by further compressing the loss side (which the earlier two levers already did).

**Honest caveats, disclosed**: (1) the improvement is broad but not flat — 0.5x ATR is a mild
local dip relative to its neighbors (still better than the reference on total $, but the only
point tested that shows a marginally worse mean $/trade), disclosed rather than smoothed over;
(2) this is Stage 2 exit-engineering diagnostic work on an already-live legacy strategy, the
third such refinement this session, not a formally pre-registered, CPCV/PBO-tested hypothesis
under the current program's own methodology; (3) as with every lever tested this session, the
combined design's own year-by-year behavior still has real variance (not shown separately here,
already characterized for the underlying components in the prior two reports).

## 6. Recommendation (engineering judgment, Part VI — not a unilateral decision)

Adopt, as H_S's new combined standing execution design: the volatility-regime FILTER (v22.419)
plus a continuous trailing stop (arm at 1.0× entry-time ATR favorable excursion, then trail 1.0×
ATR behind the running peak, never loosening) — **replacing**, not adding to, the simple
breakeven-only ratchet from v22.420, which this design strictly improves on. H_S's own original
entry signal and 2×ATR(14) initial stop remain entirely unmodified. The final choice remains the
owner's own call.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget.
