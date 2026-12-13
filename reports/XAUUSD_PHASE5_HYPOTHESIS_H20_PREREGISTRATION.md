# XAU/USD Phase 5 — Hypothesis H20 Pre-Registration: Intraday USD/JPY → Gold Lead-Lag

**Track:** XAU/USD. **Phase:** 5 — a disciplined, mechanism-motivated follow-up to H19, not a re-test of it. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Why this follow-up, and why it is not just re-running H19

H19 found a real, statistically decisive **same-day** co-movement between USD/JPY and gold (r=−0.284, p≈0), but confirmed that relationship carries **no** genuinely tradeable information at a **1-day** lag (r=−0.006, p=0.713 when properly lagged). That daily-lag null does not settle whether the two markets' genuine, real-time information transmission — if any exists — happens on a timescale a 1-day lag is simply too coarse to see. Cross-market information-transmission lags, where they exist, are conventionally discussed in the microstructure/cross-asset literature in **minutes**, not days (RESEARCH_RULES.md 0.16's own "execution algorithms," "liquidity," and "order flow" table rows are minutes-to-seconds scale) — testing at 1-minute resolution is the mechanism-appropriate timeframe for this specific question, not an arbitrary finer slice chosen because H19's daily version failed (0.16, 0.19).

## 2. Mechanism, named loser, and sign — directionally predicted, sign-gated per the established H4/H6/H7/H8/H12/H13/H16/H18/H19 pattern

If USD/JPY genuinely leads gold intraday (e.g., because FX markets are deeper/faster and incorporate risk-off/carry-unwind information marginally before gold's own OTC market fully reprices), a USD/JPY move in one minute should predict gold's move over the following few minutes — predicting a **negative** correlation between USD/JPY's return and gold's *subsequent* return (USD/JPY falls now → gold rises next). **Named loser**: gold-market participants who react to the same information more slowly than FX-market participants, a standard cross-market information-diffusion story.

## 3. Construction — frozen, no parameter search

1. `usdjpy_return[t] = usdjpy_close[t] - usdjpy_close[t-1]` (1-minute, bid-based).
2. `gold_forward_return[t, k] = gold_close[t+k] - gold_close[t]` for horizon `k` minutes (bid-close-based) — genuinely in the future relative to when `usdjpy_return[t]` became observable.
3. **Primary horizon**: `k = 5` minutes — a stated, round, pre-chosen horizon in the range cross-market information-transmission lags are conventionally discussed at, not a value searched over. **Secondary/context horizons** (reported, never substituted for the primary): `k = 1` and `k = 15` minutes.

## 4. Sample period

**2008-01-01 → 2018-12-31**, same liquidity-conscious restriction as this track's other minute-resolution hypotheses.

## 5. Statistical test and decision rule — sign-gated, WITH the H19-derived mandatory check built in from the start

**Gate 1 (primary)**: `block_bootstrap_correlation(usdjpy_return[t], gold_forward_return[t,5])`, block_size=10, n_bootstrap=2000, seed=0. Decision requires **both** p<0.05 **and** the correlation being **negative**. A significant positive correlation is FALSIFIED — wrong-signed.

**Gate 2** (only if Gate 1 passes): implied rule `trade_side = -sign(usdjpy_return[t])`, applied to `gold_forward_return[t,5]`. Mean tested against mean worst-case round-trip spread cost (gold's own entry-bar and exit-bar [t and t+5] spreads — USD/JPY is a signal input only, bid-only data, same convention as H8/H16/H19).

**The H19-derived mandatory check, satisfied by construction here, not left implicit**: this hypothesis is *already* the lagged, genuinely-tradeable version by design (`usdjpy_return[t]` is fully realized and observable before `gold_forward_return[t,k]`'s window begins) — there is no contemporaneous-vs-lagged ambiguity to separately check, unlike H19's original construction. This is stated explicitly so the methodology lesson from H19 is visibly, not just nominally, applied.

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

## 6. Variant-budget logging

`hypothesis_id="XAU_H20_usdjpy_gold_intraday_leadlag"`, phase 5, trial 20 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A different primary horizon, or reversing the lead-lag direction tested (gold leading USD/JPY, rather than the other way), would each be a new, separately-logged variant.
