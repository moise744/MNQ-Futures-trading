# XAU/USD Phase 5 — Hypothesis H19 Pre-Registration: JPY Carry-Unwind Proxy vs. Gold

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and why it is genuinely distinct from H16 (not a re-test)

H16 tested gold's contemporaneous co-movement with VIX (an options-market implied-volatility fear gauge) — falsified, in both routine and acute-stress subsets. This hypothesis tests a **structurally different** risk-off channel: the Japanese yen's long-standing role as a low-yielding **funding currency** for cross-border carry trades (borrow JPY cheaply, invest in higher-yielding assets). When risk appetite deteriorates, carry positions unwind rapidly, forcing JPY buybacks and sharp JPY appreciation (USD/JPY falls) — a **flow-driven FX-market mechanism**, not an options-implied-volatility one. These two channels often move together but are not the same thing, and gold's relationship to one does not mechanically imply the same relationship to the other — this is a fresh, independently-motivated test, not H16 relitigated with a different label (0.19).

## 2. Data

USD/JPY, same Dukascopy downloader already used for XAU/USD/XAG/USD/EUR/USD (`instruments.py` confirms `USDJPY` support, `minute_candles_start=2003-05-05`). Downloaded bid-only (signal input, not a traded leg, same convention as H8's EURUSD use).

## 3. Mechanism, named loser, and sign — directionally predicted, sign-gated per the H4/H6/H7/H8/H12/H13/H16/H18 pattern

Carry-unwind episodes (JPY strengthening, USD/JPY falling) coincide with broad risk-off deleveraging, during which safe-haven reallocation into gold is commonly cited — predicting a **negative** correlation between USD/JPY change and gold return (USD/JPY falls → gold rises). **Named loser**: carry-trade participants forced to unwind and repurchase JPY funding under stress, and risk-asset holders slow to rotate into gold as the unwind accelerates.

## 4. Construction — frozen, no parameter search, same structure as H16 for direct comparability

1. `usdjpy_change[t] = usdjpy_close[t] - usdjpy_close[t-1]` (daily).
2. `gold_return[t] = gold_close[t] - gold_close[t-1]` (bid-close-based, contemporaneous — same justification as H16: carry-unwind-driven reallocation is a same-period phenomenon).
3. Sample period: **2008-01-01 → 2018-12-31**, same liquidity-conscious restriction as this track's other daily hypotheses.

## 5. Statistical test and decision rule

**Gate 1 (primary)**: `block_bootstrap_correlation(usdjpy_change, gold_return)`, block_size=5, n_bootstrap=2000, seed=0. Decision requires **both** p<0.05 **and** the correlation being **negative** (matching the predicted direction: USD/JPY falls, gold rises). A significant positive correlation is FALSIFIED — wrong-signed.

**Gate 2** (only if Gate 1 passes): implied rule `trade_side = -sign(usdjpy_change[t])`, applied to `gold_return[t]`. Mean tested against mean worst-case round-trip spread cost (same construction as prior daily hypotheses).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

## 6. Variant-budget logging

`hypothesis_id="XAU_H19_jpy_carry_unwind_proxy"`, phase 5, trial 19 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A lagged (rather than contemporaneous) version, a different JPY cross (e.g., EUR/JPY), or combining with the VIX proxy would each be a new, separately-logged variant.
