# MNQ Phase 9 (Stage 2 Strategy Assembly) — Combining Hypothesis TTTTTT (Insider-Flow Direction) with Hypothesis RRRRRR (GEX Regime/Magnitude)

**Not a new hypothesis, no variant-budget cost** (RESEARCH_RULES.md 0.14 — Stage 2 strategy engineering combining two
already-validated findings; the MNQ track's own Discovery-phase budget is fully exhausted regardless, 175/175
used, 0 remaining). Directly implements the "natural future Phase 9 candidate" named explicitly in
`reports/PHASE6_TTTTTT_RRRRRR_REGIME_INTERACTION.md`, and extends the already-disclosed "first-pass" backtest
(`reports/PHASE6_HYPOTHESIS_TTTTTT_FIRST_PASS_TRADE_BACKTEST.md`) with (1) realistic transaction costs at MNQ's
own established cost tiers (RESEARCH_RULES.md 0.4), (2) a GEX-regime split, and (3) monthly P&L consistency reporting
(RESEARCH_RULES.md 0.23).

## Construction

Genuinely sequential (non-overlapping) trades, reusing both already-validated components' own exact frozen
logic (RESEARCH_RULES.md 0.11): long MNQ when the insider-flow signal (TTTTTT's own 20-day rolling net-transaction
count) exceeds its own trailing 252-day causal rolling median, held exactly 10 trading days (TTTTTT's own
already-validated horizon), no position added while one is already open. Each trade is tagged by its own entry-
day GEX regime (RRRRRR's own already-established convention: negative/"amplifying" dealer-gamma regime vs.
positive/"dampening" regime), using the GEX median threshold **frozen from RRRRRR's own dev block only**
(2020-2023), never re-derived on the combined sample. Realistic MNQ round-trip transaction costs (RESEARCH_RULES.md
0.4's LOW/MEDIUM/HIGH tiers: 0.5/1.0/2.0 points) are netted out of every trade.

## Result (full 2020-2024 combined sample, n=68 non-overlapping trades — matches the already-disclosed
first-pass backtest's own trade count exactly, confirming no construction drift)

**Costs are not the binding constraint at any tier** — the mean gross edge (~+163 points/trade) is roughly
80-320× larger than even the HIGH cost tier's own 2.0-point round-trip drag; net figures at all three tiers are
essentially indistinguishable from the gross figures already reported in the first-pass backtest (pooled mean
net points/trade: LOW +162.87, MEDIUM +162.37, HIGH +161.37; win rate 70.6% unchanged across tiers; Sharpe-like
ratio 0.30 essentially unchanged; max drawdown −3,215 to −3,241 points).

**The GEX-regime split shows a real, meaningful, and mechanistically-predicted difference** (at the MEDIUM
cost tier):

| Regime | n | Win rate | Mean net pts/trade | Total net pts | Sharpe-like | Max DD (pts) |
|---|---|---|---|---|---|---|
| Pooled (both regimes) | 68 | 70.6% | +162.37 | +11,041.25 | 0.300 | −3,224.00 |
| Negative/amplifying GEX | 36 | 72.2% | +203.52 | +7,326.75 | 0.369 | −2,480.25 |
| Positive/dampening GEX | 32 | 68.8% | +116.08 | +3,714.50 | 0.218 | −1,625.25 |

Trades entered during the negative/amplifying dealer-gamma regime show a meaningfully larger mean edge (+204pt
vs. +116pt), a higher win rate, and a materially better Sharpe-like ratio — directly consistent with, not
merely repeating, the mechanistic finding already established in `PHASE6_TTTTTT_RRRRRR_REGIME_INTERACTION.md`
(dealers forced to buy into rallies / sell into declines when short gamma mechanically amplify whatever genuine
directional pressure the insider-flow signal is detecting).

**Monthly P&L consistency** (pooled, MEDIUM cost tier, RESEARCH_RULES.md 0.23): 39 distinct months contained at least
one completed trade over the full 5-year sample; **76.9% of those months were net profitable**; best month
+1,466.50 pts, worst month −1,186.00 pts — a reasonably consistent monthly profile for a signal firing roughly
once every 3-4 weeks on average, though this is disclosure only, never a pass/fail gate (0.23).

## Honest limitations, stated explicitly — this is exploratory Stage 2 engineering, not a validated strategy

1. **The GEX-regime split itself has not been independently validated with its own dev/validation gate.** It
   is a natural, mechanistically-motivated combination of two ALREADY-validated findings (TTTTTT's own
   dev/validation-confirmed direction signal, RRRRRR's own dev/validation-confirmed regime classifier), but the
   SPECIFIC rule of "only trade the negative-GEX-regime subset" has itself not been separately pre-registered
   or tested on genuinely blind data — it is presented here as an encouraging, disclosed observation, not a
   frozen design (RESEARCH_RULES.md 0.7's discipline against treating a post-hoc-observed split as if it had cleared
   its own independent validation bar).
2. **The regime split is based on a modest sample** (n=36 / n=32) — meaningfully smaller than either
   component's own individually-validated sample sizes, and not itself checked for combinatorial
   (CPCV-style) robustness in this pass.
3. **No stop-loss or intra-holding-period risk management** — the 10-day hold is a fixed time exit only; the
   maximum drawdown figures reflect the strategy's own realized equity curve, not a per-trade risk cap.
4. **The constituent-list approximation caveat from TTTTTT's own pre-registration still applies** (a fixed,
   disclosed ~40-ticker NDX-100 approximation, not a point-in-time-accurate historical constituent list).
5. **Costs were applied honestly but the model is simple** (a flat round-trip point deduction at three
   established tiers) — no slippage-beyond-spread or market-impact modeling at larger size (RESEARCH_RULES.md 0.17's
   Capacity Validation Requirement remains untested).

## Interpretation

This confirms the first-pass backtest's own encouraging shape survives realistic costs comfortably, and shows
that RRRRRR's own GEX regime classifier is not merely descriptive — it plausibly identifies which subset of
TTTTTT's own already-validated directional trades carries the larger, more reliable edge, exactly the kind of
genuinely complementary (not redundant) combination `PHASE6_TTTTTT_RRRRRR_REGIME_INTERACTION.md` anticipated.
**The clear, well-motivated next step, not performed here**: a freshly and independently pre-registered
Phase 5-style hypothesis testing the GEX-conditioned entry filter specifically (predicted sign and threshold
stated in advance, its own dev/validation split), once the MNQ track's own variant budget is raised again by
the owner's own explicit authorization.

## What does not change

Neither TTTTTT's nor RRRRRR's own frozen SUPPORTED dispositions are affected by this exploratory combination
(RESEARCH_RULES.md 0.7/0.20 — Stage 2 engineering, not a re-test of either). Not logged against the variant budget.
**MNQ variant budget unchanged: 175 of 175 used, 0 remaining.**
