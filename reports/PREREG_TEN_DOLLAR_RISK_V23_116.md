# PREREG v23.116: $10 fixed risk, big winners (owner request 2026-10-14)

**Written before running.**

**Owner's idea:** risk about $10 per trade with a small stop; when the trade works, let it run far, so that a few big wins cover many small losses.

## Two ways to risk $10
1. **MNQ micro, stop 5 points** ($2/pt × 5 = $10). Era B (MNQ 2020-2025) only.
2. **Nasdaq CFD, stop = 0.25 × ADR20** (about 68 points in 2025), sized so the stop costs about $10 (about $0.15/pt).
   - Results come from v23.115 (variants B1 / C / E at s = 0.25), converted to dollars; no new variants.

## Test 1 (MNQ, 5-point stop)
**Entries:**
- (a) Frozen ODM1 at the 09:35 open.
- (b) Random placebo: the same days, entry at 09:35, random direction. 200 repeats; the 95th percentile is the bar to beat.

**Exits (9, fixed now):**
- Targets 2R, 3R, 5R, 10R (time stop 15:59).
- Trail once the trade reaches +2R, at the best close − 2R.
- Stop only, hold to 15:59.
- Move the stop to breakeven at +2R, hold to 15:59.
- Trail once the trade reaches +1R, at the best close − 1R.
- Half off at 2R, rest to 15:59 at breakeven.

**Bar rules:** the stop is checked first inside each 1-minute bar. A stop gapped through fills at the bar open. A target fills only if price goes strictly beyond it.

**Cost:** 1.5 pt per round trip ($3, i.e. 30% of the $10 risk; stated up front).

**Pass:** mean net > 0 in both halves (2020-22, 2023-25), and the mean beats the random 95th percentile.
Holm across the 9 exits uses the one-sided t-test p-value.

## Reporting
Dollars per trade, per year and per trading day; win rate; average win and loss; worst losing streak; max drawdown; percentage of days with a profit.

**No rescue.**
