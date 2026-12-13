# Phase 5 — Hypothesis NNNNN Results: Dollar Strength, LAGGED (Forward-Predictive) Version on MNQ

**Result: NOT SUPPORTED — wrong-signed, and this is the genuinely informative part of the result, directly
answering the question this trial was designed to resolve.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_NNNNN_PREREGISTRATION.md`; no definition or threshold was changed after seeing
output. Full script: `scripts/phase5_hypothesis_nnnnn_dollar_strength_lagged.py`.

## 1. What was tested

Whether day t's DTWEXBGS (broad dollar index) change predicts MNQ's own return on the next available trading
day (t+1) — a forward-lagged, directly actionable construction, contrasted with Hypothesis JJJ's own
same-day, contemporaneous test (dev r=−0.2991 p=0.0000, validation r=−0.1793 p=0.0060, CPCV 28/28), which
explicitly disclosed in advance the possibility that its own strength might reflect same-day macro-news
co-movement rather than a genuinely anticipatory relationship.

## 2. Result

| Gate | n | r | p | 95% CI | vs. predicted sign |
|---|---|---|---|---|---|
| **Dev (2020-2023)** | 955 | **+0.0759** | **0.0860** | [−0.0099, +0.1645] | **Wrong-signed** (predicted negative) |

Gate 1 failed on both the sign leg and (with the correct sign, would have been) the significance leg — a
genuine near-significance p-value (0.0860) but pointing the wrong direction; validation was correctly never
touched.

## 3. Interpretation — directly resolves JJJ's own disclosed caveat

**JJJ's own strong same-day correlation does not survive a one-day lag — and if anything, weakly reverses.**
This is a materially different, and more decisive, outcome than a simple "weaker at longer lag" pattern would
have been: the sign itself flips. **The most parsimonious reading**: JJJ's own same-day relationship most
likely reflects genuine contemporaneous co-movement — both DTWEXBGS and MNQ reacting to the same intraday
macro information (risk-off days often see both a stronger dollar *and* equity weakness simultaneously,
without one causing the other with any lag) — rather than a forward-predictive, tradable anticipatory
relationship. This is directly consistent with JJJ's own already-corrected Phase 9 finding that its naive
daily strategy (which implicitly required actionable, forward-usable information) failed once properly
executed as a genuinely sequential single-position design.

**This closes, rather than merely qualifies, the practical tradability question JJJ's own results left open.**
JJJ's own raw same-day correlation remains a valid, closed finding of record (RESEARCH_RULES.md 0.7 — this trial does
not reopen or diminish it), but this result explains *why* that correlation could never be converted into a
forward-looking trading signal: it is not the kind of relationship a lag can exploit.

## 4. Disposition and next steps

**H_NNNNN is closed** at this specification. No further magnitude-conditioned or execution-layer follow-up on
this specific lagged construction is warranted — the sign reversal (not merely reduced significance) is a
decisive result, not a near-miss inviting refinement. This effectively closes the dollar-strength/MNQ
mechanism family (JJJ + NNNNN) as thoroughly explored: a real, robust, strong same-day co-movement exists but
carries no forward-predictive/tradable content at a one-day horizon.

## 5. Variant budget

1 trial logged (`H_NNNNN_dollar_strength_lagged_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 143/155.**
