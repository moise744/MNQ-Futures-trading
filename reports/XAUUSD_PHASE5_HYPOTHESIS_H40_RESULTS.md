# XAU/USD Phase 5 — Hypothesis H40 Results: Intraday EUR/USD → Gold Lead-Lag — CATEGORY B, DSR-Failed

**Result: CATEGORY B** (statistically decisive, correctly signed — but not remotely cost-net tradable).
Executed exactly as pre-registered in `reports/XAUUSD_PHASE5_HYPOTHESIS_H40_PREREGISTRATION.md`. Script:
`scripts/xauusd_phase5_h40_eurusd_gold_leadlag.py`. Ran as a background job (~30+ min, consistent with H32's
own disclosed runtime characteristic for `block_bootstrap_correlation` at n~4.9M).

## 1. Result

| Horizon | n | r | p |
|---|---|---|---|
| k=1min | 4,937,758 | +0.03770 | 0.0000 |
| **k=5min (primary)** | 4,937,754 | **+0.02727** | **0.0000** |
| k=15min | 4,937,744 | +0.01628 | 0.0000 |

Correctly signed at every horizon (EUR/USD rising → gold rising, the predicted inverse-dollar direction) and
decays with horizon — the same qualitative signature H20 (USD/JPY) and H32 (silver) both already showed: fast,
real, decaying cross-market information transmission.

**Gate 2**: mean signed edge = +0.0093, mean worst-case round-trip cost = 1.8799 — **~202× short of cost.**

## 2. Interpretation

**A third cross-asset pair now shows the identical pattern.** This track has now tested minute-scale lead-lag
for USD/JPY (H20, ~536x short), silver (H32, ~247x short), and EUR/USD (H40, ~202x short) — all three real,
decisively significant (p=0.0000 given million-row samples), correctly signed, and all three overwhelmed by
spread cost by two-to-three orders of magnitude. This is now a clear, consistent pattern rather than an isolated
finding: **XAU/USD's minute-scale cross-market information transmission is real but categorically too small
relative to even minimal spread-crossing cost to matter economically at any tested horizon or pair.** As H20
itself noted, statistical significance at million-row sample sizes is close to guaranteed for any genuinely
nonzero effect — the economically relevant number is the effect size (r≈0.01–0.04, r²≈0.0001–0.0014), not the
p-value, and the effect size is what fails here, consistently, across three independent pairs.

## 3. Disposition

**CATEGORY B, DSR-failed (RESEARCH_RULES.md 0.17).** Per RESEARCH_RULES.md 0.21, this specific template (minute-scale
cross-asset lead-lag against gold, tested against spread cost) is now a reasonable deprioritization candidate —
three independent pairs (JPY, silver, EUR) have each shown the same real-but-~200-500x-too-small pattern. A
fourth pair (e.g., a broader DXY-style basket, or a commodity-complex pair) would need a genuinely new reason to
expect a qualitatively different result, not just "try another currency."

## 4. Variant budget

Trial logged: `hypothesis_id="XAU_H40_eurusd_gold_intraday_leadlag"`, phase 5. XAU/USD trial count now **40 of
50, 10 remaining.**
