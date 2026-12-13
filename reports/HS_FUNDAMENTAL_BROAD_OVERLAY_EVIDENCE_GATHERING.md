# H_S — Broad Point-in-Time Fundamental Risk Overlay (no overlay adopted; VIX/VXN = MARGINAL lead)

RESEARCH_RULES.md v22.428. Owner-directed (2026-09-23), H_S only. `scripts/hs_fundamental_broad_overlay.py`,
`scripts/hs_fundamental_vxn_yearly_redundancy_check.py`. H_S entry signal, 2×ATR stop, trailing stop and sizing unmodified.

## 1. Point-in-time discipline
Only never-revised market-priced series plus advance-published calendars. Value at entry date d = last observation
strictly BEFORE d; rolling medians trailing. Excluded: NFCI, PAYEMS, INDPRO, CFNAI, M2, JOLTS, CPI/NFP values.
CPI/NFP calendars end 2024-12 and NVDA earnings 2023 (tested only inside coverage). Credit spread excluded (coverage 2023-08+).

## 2. Pre-registered family: 17 flags, all predicting "flagged trades do worse"
RY_UP, Y2_UP, Y10_UP, CURVE_INV, USD_UP, VIX_HIGH, VIX_RISING, VIX_BACKWARD, VXN_HIGH, GVZ_HIGH, OIL_UP,
GEX_NEG, DIX_LOW, FOMC_WIN, CPI_WIN, NFP_WIN, NVDA_EARN_WIN. Adoption rule fixed in advance: both blocks same
predicted sign with p<0.10 each AND Holm-adjusted pooled p<0.10 (17 tests -> ~0.85 expected false dev hits at α=0.05).
193 all-signal trades, dev 2020-22 / validation 2023-25, block-bootstrap difference.

## 3. Result: no flag passes
Closest: **VXN_HIGH** (dev −$259 p=0.146; val −$431 p=0.031; pooled −$371 p=0.007, Holm 0.119) and **VIX_HIGH**
(dev −$225 p=0.223; val −$345 p=0.052; pooled −$309 p=0.013, Holm 0.208): both blocks correctly signed, but dev
does not clear p<0.10 and Holm >0.10. Every other flag is NULL, sign-flipping between blocks, or too rare
(VIX_BACKWARD n=3/3, GEX_NEG val n=1). USD_UP again opposite to prediction (pooled +$206).

## 4. Follow-up on the two near-misses (disclosed, not a rescue)
- Year by year (VXN_HIGH flagged vs unflagged mean): worse when flagged in 5 of 6 years (2020, 2021, 2023, 2024, 2025);
  2022 dissents (flagged −$134 vs unflagged −$217). Cells as small as n=1-3, so no year is individually testable.
- Redundancy: overlaps the adopted design's own realized-vol flag (agreement 0.68-0.69, corr 0.37-0.39) — partly the same information.
- Overlay on the adopted hybrid: skip VXN_HIGH +$41,575 → +$36,548, max DD unchanged (−$3,989), losing months 8/44 → 9/40;
  skip VIX_HIGH → +$35,799, max DD unchanged. **They cost return and add no drawdown protection.**

## 5. Overlay on adopted hybrid, all 17 reported
Every skip rule reduces total return (+$41,575 → +$15.9k…+$41.99k). Only a few lower max DD (RY_UP −$1,462, Y10_UP −$1,404,
Y2_UP −$2,358, OIL_UP −$2,614, DIX_LOW/FOMC −$3,125) and each does so by discarding 40-55% of trades on flags that failed validation.

## 6. Conclusion
Classification: NULL for all adoptions; **MARGINAL lead** for VIX/VXN-level regime (correctly signed in both blocks and 5/6 years,
pooled p≈0.01) that does not clear the pre-registered bar, is partly redundant with the existing vol filter, and adds no
risk reduction. The calibrated hybrid remains H_S's leading design. Not logged against any variant budget. Not chased with
threshold tuning (Part I §12); worth re-testing when more out-of-sample months accumulate.

## 7. Deeper follow-up (v22.429): continuous + partial-on-existing-vol, and a correction
`scripts/hs_fundamental_continuous_partial.py`. 16 pre-registered lagged predictors (levels and 20d/5d changes), target =
UNSIZED per-contract trailing-stop P&L (n=193), rank association per block, then PARTIAL on the adopted design's own causal_vol,
block-bootstrap p, Holm-adjusted pooled partial p. Rule fixed in advance: same-sign partial rho in both blocks, each p<0.10, Holm<0.10.
- **No predictor passes.** Raw VIX/VXN rank correlation with per-contract P&L is ~0 (VIX pooled −0.04, VXN −0.08; p 0.50/0.19).
- **CORRECTION to §3-4:** the VIX/VXN "MARGINAL lead" came from the binary tests on SIZED dollars. Trades were already scaled by
  inverse realized vol, so high-vol trades mechanically carry smaller dollar P&L. On unsized P&L the effect vanishes; the earlier lead was
  substantially a sizing artifact. Reclassified NULL.
- Nearest: GEX (partial rho dev −0.24 p=0.016, val −0.09 p=0.29, pooled p=0.017, Holm 0.27) and GVZ/VIX_TERM (pooled partial p 0.07/0.04, wrong-sign-unstable, Holm>0.6). None clears the rule.
- Tail-risk: worst-decile trades (n=20, ≤ −$1,196) sit at ~median percentile of every predictor (0.47-0.59); no fundamental concentrates the tail.
- Accumulation: `scripts/hs_pit_snapshot_logger.py` appends today's as-of values to `data/pit_snapshots/hs_fundamentals_pit.csv`
  (append-only, never overwritten). Seeded 2026-09-23; obs_dates are still Aug 2026 because underlying data files were not refreshed today.
Conclusion unchanged: no fundamental improves the adopted hybrid; H_S design unchanged.
