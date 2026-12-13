# XAU/USD Phase 5 — Hypothesis H12 Pre-Registration: Pre/Post-FOMC Volatility Compression–Expansion

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate and data (reused, no new acquisition)

Phase 1 candidate **#15** (pre/post-event volatility-regime pattern), ranked #12 in the Phase 4 queue, previously blocked behind H11's calendar prerequisite — now unblocked, reusing `data/external_macro/fomc_meeting_dates.csv` (88 dates, 2008–2018) built for H11. No new data acquisition needed.

## 2. Mechanism, named loser, and sign (0.6, 0.7) — directionally predicted, sign-gated per the H4/H6/H7/H8 lesson

Ahead of a scheduled, high-uncertainty event, realized volatility tends to compress as participants avoid taking new risk and wait for the outcome (thinning order flow); once the announcement resolves the uncertainty, realized volatility should expand sharply as the market reprices. This predicts a **positive difference-in-differences**: `(post-window vol − pre-window vol)` on FOMC days should exceed the same `(post − pre)` difference on ordinary non-FOMC weekdays (controlling for any generic early-afternoon volatility pattern unrelated to FOMC — the same matched-control logic as H11). **Named loser**: liquidity providers/options sellers who systematically underprice the realized-vol jump immediately following the announcement, or breakout-style participants caught by the pre-announcement quiet period who misread it as a stable regime.

## 3. An explicit, honest scoping limit — stated before the test, not discovered after

**This hypothesis, even if Gate 1 is fully supported, cannot advance to RESEARCH_RULES.md 0.17's Category B/C.** Those categories require a concrete, cost-net-tested *tradeable* rule — but a pure realized-volatility-regime finding has no direct spot-instrument trading rule (a real way to monetize "volatility will expand" is an options structure such as a straddle, which requires options-market data this project does not own, per 0.18's blocked-data protocol — not pursued here). If Gate 1 passes, the honest classification is **"statistically supported, descriptive regime finding only"** — informative for future regime-conditioning work (e.g., conditioning some other spot-directional hypothesis's position sizing on FOMC-proximity), never itself a Category B/C claim. This is stated up front specifically so a passing Gate 1 is never later mis-reported as economically tradable.

## 4. Construction — frozen, no parameter search

1. **Pre-window**: `13:00–14:00 America/New_York`. **Post-window**: `14:00–15:00 America/New_York` — tighter, symmetric 1-hour windows bracketing the historical ~14:00–14:15 ET release time (narrower than H11's broader 3-hour bracket, appropriate for a compression/expansion test specifically).
2. **Realized volatility per window** = standard deviation of 1-minute log returns within that window, computed separately for each calendar day (FOMC and non-FOMC alike).
3. `diff_FOMC[d] = post_vol[d] - pre_vol[d]` for each of the 88 FOMC dates. `diff_nonFOMC[d]` for every non-FOMC weekday in the same period.

## 5. Sample period

**2008-01-01 → 2018-12-31**, matching the FOMC calendar exactly.

## 6. Statistical test and decision rule — sign-gated (H4/H6/H7/H8 pattern)

**Gate 1**: `block_bootstrap_difference(diff_FOMC, diff_nonFOMC, block_size_a=3, block_size_b=5, n_bootstrap=2000, seed=0)` — decision requires **both** p<0.05 **and** the difference-of-differences being **positive** (matching the predicted compression-then-expansion direction). A significant negative result is FALSIFIED — wrong-signed.

**No Gate 2** — per Section 3's explicit scoping limit, there is no cost-net tradability step for this hypothesis under this track's currently-owned data.

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes → SUPPORTED, DESCRIPTIVE ONLY** (not Category B or C; see Section 3).

## 7. Variant-budget logging

`hypothesis_id="XAU_H12_fomc_vol_regime"`, phase 5, trial 12 of the declared 50.

## 8. What would make this a new hypothesis rather than a variant (0.19)

Different window widths, a different volatility estimator (e.g., Parkinson range-based rather than close-to-close std), or a different sample period would each be a new, separately-logged variant.
