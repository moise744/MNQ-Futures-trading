# XAU/USD Phase 5 — Hypothesis H18 Pre-Registration: ADX-Filtered Breakout Continuation (Low- vs. High-Trend-Strength Precondition)

**Track:** XAU/USD. **Phase:** 5 — a second genuinely new candidate sourced this session, this time from a fresh pass over the shared `books/` corpus, reusing the MNQ track's own existing book-knowledge catalog (`reports/PHASE1_KNOWLEDGE_MAP.md`, `reports/PHASE1_ENTRYEXIT_NOTES.md`) rather than re-reading the books from scratch (RESEARCH_RULES.md 0.11). **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Source and why this claim

Kevin Davey's *Entry and Exit: Confessions of a Champion Trader* (rank 6, RESEARCH_RULES.md 0.12), Entry #4 "Breakout With A Twist": a standard N-bar high/low breakout, taken **only when the preceding 15-period ADX is below 20** (i.e., during a non-trending, consolidating regime) — explicitly counter-intuitive, justified by the author's own (unsourced) claim that breakouts emerging from flat/low-ADX periods are more likely to produce large, sustained trends than breakouts occurring amid already-choppy or already-trending conditions. Logged by the MNQ track's own Phase 1 catalog as "a genuinely distinctive, falsifiable mechanism... not seen elsewhere in the corpus" (candidate #132) — and genuinely distinct from every breakout/reversion construction already tested on XAU/USD (H1's spread-conditioned reversion, H4's magnitude-conditioned reversion, H17's fixed pre-session box breakout — none condition on the *preceding trend-strength regime*).

## 2. Mechanism, named loser, and an honest limitation

The author supplies no rigorous mechanism (an unsourced "70–80% of breakouts fail" statistic is the closest to a justification). **A reasonable, not source-attributed, economic story**: a breakout emerging from genuine consolidation (low trend strength, compressed directional conviction) is more likely to reflect a real shift in the balance of informed positioning, since the preceding quiet period suggests no dominant view was yet priced in — whereas a "breakout" during an already-trending/choppy regime is more likely continuation noise within an already-active range. **Named loser**: participants who fade breakouts indiscriminately without conditioning on the preceding trend-strength regime, and slow-reacting trend-followers who under-react specifically to breakouts from quiet regimes (where the signal-to-noise ratio is highest) relative to breakouts from already-active ones. Stated as this project's own reasonable hypothesis (§6, claim-type 4), not inherited credibility — the same honest treatment already applied to H17.

## 3. Construction — frozen, no parameter search, testing the SPECIFIC claim (the contrast), not generic breakout continuation

Rather than merely re-testing "do breakouts continue" (already covered in spirit by H1/H4/H17), this test directly examines the book's own specific, falsifiable claim: **that breakouts from a low-ADX precondition outperform breakouts from a high-ADX precondition.**

1. **Breakout signal**: daily bars. `side[t] = +1` if `close[t]` is a new 20-trading-day high (strictly above the max close of the preceding 20 days, not including day `t`); `side[t] = -1` if a new 20-day low. Both directions logged. 20 trading days is a standard, round, non-fitted lookback (the same convention this project's own MNQ-track Hypothesis A/D used).
2. **ADX context**: 15-period Wilder ADX (`engine/features/adx.py`, reused unmodified), computed through day `t-1` (strictly causal — the trend-strength regime is measured *before* the breakout day itself, never contaminated by the breakout's own move).
3. **Two groups, same breakout trigger**: `low_adx_group` = breakout signals where `ADX[t-1] < 20` (the book's own exact stated threshold — no parameter search). `high_adx_group` = breakout signals where `ADX[t-1] >= 20`.
4. **Forward return**: `signed_forward_return[t] = side[t] * (close[t+10] - close[t])` — a 10-trading-day swing-horizon hold, matching the daily-bar, multi-day-swing nature of the source's own testing style (not an intraday construction).

## 4. Sample period

**2008-01-01 → 2018-12-31** — same liquidity-conscious restriction as this track's other daily-cadence hypotheses (cost modeling for Gate 2 depends on reliable spread data).

## 5. Statistical test and decision rule — directly tests the contrast, sign-gated per the H4 lesson

**Gate 1 (primary)**: `block_bootstrap_difference(low_adx_group_returns, high_adx_group_returns, block_size_a=3, block_size_b=3, n_bootstrap=2000, seed=0)` — decision requires **both** p<0.05 **and** the difference being **positive** (low-ADX breakouts outperforming high-ADX breakouts, matching the source's own claimed direction). A significant negative difference is FALSIFIED — wrong-signed.

**Gate 2** (only if Gate 1 passes): within the `low_adx_group` specifically, mean `signed_forward_return` vs. mean worst-case round-trip spread cost (entry-day and exit-day, i.e., `t` and `t+10`, spreads, same worst-case inflation as prior hypotheses).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

## 6. Variant-budget logging

`hypothesis_id="XAU_H18_adx_filtered_breakout_continuation"`, phase 5, trial 18 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A different lookback length, ADX threshold, ADX period, or holding horizon would each be a new, separately-logged variant.
