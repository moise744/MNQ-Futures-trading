# MNQ Phase 6 — Hypothesis HHH: Breakeven + Real-Yield Agreement Filter (Last Trial, 85/85)

**Status: pre-registered, frozen before any result is computed. This is the final trial in the MNQ track's
85-trial variant budget — treated with corresponding care.**

## 1. Motivation and mechanism

FFF (breakeven composite) and GGG (raw real yield, DFII10) both tested the same underlying "rates → MNQ
discount-rate channel" idea and both landed as correctly-signed, cost-clearing, dev-significant, but
validation-short near-misses, for two different reasons (FFF: power; GGG: partial shrinkage). Since
`breakeven = DGS10 − DFII10`, on a day where the NOMINAL yield (DGS10) also moves materially, the breakeven
signal is contaminated by a nominal-yield component unrelated to the stated real-yield-discount-rate
mechanism, and the raw-DFII10 signal is unaffected by that contamination but loses the "large, salient move"
selection FFF's own threshold provides. **This hypothesis asks whether requiring both signals to agree**
(i.e., restricting to days where the breakeven move and the raw real-yield move point in mechanically
consistent directions) filters out the nominal-yield-contaminated days and concentrates the two near-misses
into a single, cleaner effect.

**Named loser**: unchanged from FFF/GGG — traders slow to reprice long-duration equity valuations after a
real-yield-driven move; same disclosed limitation (timing-based, not forced-seller) and the same competing
contemporaneous-news explanation applies.

## 2. Construction, fixed in advance

- **Breakeven leg**: `|breakeven_change| >= 0.0300` (H47/FFF's own frozen threshold, unchanged), direction
  `sign(breakeven_change)`.
- **Real-yield leg**: direction `-sign(dfii10_change)` (GGG's own frozen, stated-in-advance convention).
- **Agreement filter**: qualifying days are restricted to those where the breakeven leg's direction equals the
  real-yield leg's direction (both point the same way). No magnitude threshold applied to the DFII10 leg
  itself — only the breakeven leg's existing 0.0300 threshold, plus the agreement condition.
- **Trade direction**: the (now-necessarily-shared) direction of both legs.
- **Data/split**: identical to FFF/GGG — dev block 2020-2023, validation block 2024, 2025 holdout untouched.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation must be positive (in the shared trade direction) and
p<0.05, on the agreement-filtered subset.

**Gate 2 (dev block)**: mean signed edge vs. the 2.0pt materiality floor.

**Gate 3 (validation block)**: same construction, tested fresh on 2024. SUPPORTED only if all three gates
pass. This is the final, decisive test of the "rates channel" family this session — no further variant will
be tried after this regardless of outcome, since the budget is exhausted either way.

## 4. Variant budget

**Final trial: MNQ track 84/85 before this trial, 85/85 (fully exhausted) after.** Owner explicitly directed
continued hunting ("continue").
