# XAU/USD Phase 6 — Hypothesis H23 Pre-Registration: Weekly-Trend-Conditioned Large-Move Continuation

**Track:** XAU/USD. **Phase:** 6 (Regime/condition discovery — "when does a mechanism actually work," RESEARCH_RULES.md §4) — a genuine higher-timeframe-mechanism/lower-timeframe-execution structure, the first true multi-timeframe design this track has tested. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20). Logged as a new hypothesis (0.19), following up H4 (falsified, unconditional) with a genuinely different, regime-conditioned question — not a reopening (0.22 does not apply; this asks something H4 never asked).

## 1. Why this follow-up, and why it is genuine multi-timeframe research, not a re-test

H4 (`reports/XAUUSD_PHASE5_HYPOTHESIS_H4_RESULTS.md`) tested, unconditionally, whether large 1-minute moves revert — found the opposite sign (weak continuation), though not economically significant either way, and explicitly flagged that a genuine "large-move continuation" claim was a *different, unregistered* hypothesis that would need its own fresh pre-registration. **This is that pre-registration** — but sharpened with a real, well-motivated conditioning variable, not a bare retest of the same unconditional claim: does a large intraday move's tendency to continue depend on whether it aligns with the prevailing **weekly** trend? This is a genuine higher-timeframe-mechanism → lower-timeframe-execution design (discovery timeframe: weekly; execution timeframe: intraday/minute), not a same-timeframe magnitude-conditioning exercise like H14's own follow-up to H2.

## 2. Mechanism and named loser (0.6) — directionally predicted, sign-gated per the H4 lesson (applied to its own follow-up)

A large intraday move that aligns with the prevailing weekly trend plausibly reflects genuine trend-confirming order flow (informed participants adding to an already-established directional view) and should be more likely to continue; a large move *against* the weekly trend plausibly reflects a temporary, noise-driven counter-move that trend-following participants are more likely to fade. **Named loser**: counter-trend momentum-chasers who extend a large move that goes against the dominant weekly trend (faded by trend-defenders), contrasted with participants who prematurely fade a large move that is actually confirming the dominant trend.

## 3. Construction — frozen, no parameter search, reuses H4's own large-move detection unmodified

1. **Weekly trend regime**: `trend_regime[week] = sign(weekly_close[week] − weekly_close[week − 12])` — a trailing 12-week (one-quarter) lookback, a standard, round, non-fitted trend-following convention (matching this track's own H3 precedent, scaled from months to weeks). Mapped onto each 1-minute bar using the most recently *completed* week's value only (strictly causal — never the in-progress week's own partial data).
2. **Large-move event**: identical to H4's own construction — `|1-min logret[t]| >= 4.0 * trailing-60-min-std[t]`, side `= sign(logret[t])`.
3. **With-trend / against-trend split**: `with_trend` = events where the move's own side matches `trend_regime`; `against_trend` = events where it does not.
4. **Forward continuation return**: `signed_continuation[t] = side[t] * (close[t+5] − close[t])` — the same 5-minute primary horizon H4 itself used, testing continuation (not reversion, given H4's own sign finding) this time.

## 4. Sample period

**2008-01-01 → 2018-12-31**, identical to H4 — a liquidity-sensitive intraday construction, same restriction, plus enough trailing history for the 12-week regime lookback.

## 5. Statistical test and decision rule — directionally gated (H4's own lesson, applied to its follow-up)

**Gate 1 (primary)**: `block_bootstrap_difference(with_trend_returns, against_trend_returns, block_size_a=5, block_size_b=5, n_bootstrap=2000, seed=0)` — decision requires **both** p<0.05 **and** the difference being **positive** (with-trend continuation stronger than against-trend). A significant negative difference is FALSIFIED — wrong-signed.

**Gate 2** (only if Gate 1 passes): mean `signed_continuation` within the `with_trend` group specifically, vs. mean worst-case round-trip spread cost (same construction as H4).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory as part of this hypothesis's own results report** (not deferred), per the standing requirement established after the track-wide DSR analysis — the properly signed `with_trend` return series will be logged and checked against the full trial population immediately.

## 6. Variant-budget logging

`hypothesis_id="XAU_H23_weekly_trend_conditioned_large_move"`, phase 6, trial 23 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A different regime lookback (e.g., 4-week or 26-week), a different regime definition (e.g., a moving-average-slope classifier instead of a simple return sign), or a different execution horizon would each be a new, separately-logged variant.
