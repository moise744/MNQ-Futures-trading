# XAU/USD Phase 5 — Hypothesis H16 Pre-Registration: Safe-Haven Co-Movement with Risk-Off Stress

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and data — a previously-flagged blocker resolved, not assumed

Phase 1 candidate **#4** (safe-haven/risk-off co-movement) was deprioritized in the Phase 4 queue specifically because this project did not, at the time, have an owned risk/volatility proxy. Re-checked this session rather than left assumed-blocked: **FRED's `VIXCLS`** (CBOE Volatility Index daily close) is reachable via the same free, no-API-key public CSV endpoint already used for the Treasury-yield series, coverage back to 1990 — confirmed before committing to it (`scripts/download_fred_vix.py`), per RESEARCH_RULES.md 0.18's own discipline of checking rather than assuming a block persists.

## 2. Mechanism, named loser, and sign — directionally predicted, but WITH an explicit, pre-registered regime-dependence caveat (not assumed constant)

Rising risk-off stress (proxied by a rising VIX) is commonly associated with safe-haven reallocation into gold — predicting a **positive** correlation between VIX changes and gold returns. **Named loser**: risk-asset holders who reallocate into gold late, or short-gold "risk-on carry" positioning unwound in a scramble.

**Phase 1 itself flagged, in advance, a specific reason this may not hold uniformly**: in acute, liquidity-driven crises (2008 is the standing historical example), gold has at times sold off *alongside* risk assets initially, as leveraged positions across the board are liquidated for cash regardless of asset quality, with any safe-haven bid emerging only later. This pre-registration takes that concern seriously rather than testing only the simple average relationship: the **primary** decision-determining test is the full-sample relationship (Section 5), but a **secondary, non-gating** split by VIX-move magnitude (extreme spikes vs. moderate moves) is also run, to check honestly whether an acute-crisis subset behaves differently from the full-sample average — exactly the kind of check Phase 1's own caveat calls for.

## 3. Construction — frozen, no parameter search

1. `vix_change[t] = VIXCLS[t] - VIXCLS[t-1]` (daily, forward-filled across rare missing business days).
2. `gold_return[t] = gold_close[t] - gold_close[t-1]` (bid-close-based daily return, **contemporaneous** with the VIX change — safe-haven reallocation is a same-period phenomenon, not a lagged one; this is a deliberately different design from H8's lagged USD-proxy test, which tested a predictive lag specifically. Testing contemporaneous co-movement here is the correct, honest match to the actual claim being made).
3. Sample period: **2008-01-01 → 2018-12-31** (daily granularity, same liquidity-conscious restriction as this track's other daily-scale hypotheses).

## 4. Statistical test and decision rule — sign-gated (H4/H6/H7/H8 pattern), full sample only decides

**Gate 1 (primary)**: `block_bootstrap_correlation(vix_change, gold_return)`, block_size=5, n_bootstrap=2000, seed=0. Decision requires **both** p<0.05 **and** the correlation being **positive** (matching the predicted safe-haven direction). A significant negative correlation is FALSIFIED — wrong-signed.

**Secondary (reported, non-gating)**: the same correlation computed separately on the **top decile of |vix_change|** (extreme, acute-stress days) vs. the **remaining 90%** (routine days) — reported in full to honestly show whether the relationship is stable, stronger, or reversed in acute stress, per Section 2's caveat. Never substituted for the primary decision.

**Gate 2** (only if Gate 1 passes): implied rule `trade_side = sign(vix_change[t])`, applied to `gold_return[t]` — note this is contemporaneous, so this Gate 2, unlike prior hypotheses' next-period tests, describes same-day co-movement magnitude, not a forward-looking tradeable signal in the usual sense; it is reported for completeness (cost-net magnitude) but any economic interpretation must account for the fact that VIX's own close and gold's own close are not perfectly synchronized real-world execution points — flagged honestly here rather than glossed over.

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C** (with the above execution-timing caveat noted in the results regardless of outcome).

## 5. Variant-budget logging

`hypothesis_id="XAU_H16_safe_haven_vix_comovement"`, phase 5, trial 16 of the declared 50.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A lagged (rather than contemporaneous) version, a different risk proxy (e.g., an equity index directly), or treating the acute-stress subset as decision-determining would each be a new, separately-logged variant.
