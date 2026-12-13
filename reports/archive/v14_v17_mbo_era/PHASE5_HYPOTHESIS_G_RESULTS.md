# Phase 5 — Hypothesis G Results: Intraday Reversal After a Detected Price Shock

**Result: NEGATIVE. H_G is falsified as specified.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_G_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_g_test.py`.

## 1. What was tested

170,601 CUSUM-detected 1-minute shock events (threshold = 2 standard deviations of the 2020–2023 window's
own 1-minute log returns) on MNQ's continuous front-month series — by far the largest sample of any Phase 5
hypothesis, directly addressing the power concern raised in `PHASE5_POWER_ANALYSIS.md` by moving to intraday
resolution. Reversal signal (opposite direction from the trigger), forward markouts at 5/15/30/60-minute
horizons, tested against an unconditional baseline.

## 2. Results

| Horizon | n | mean (pts) | 95% CI | p | Baseline (pts) | Excess |
|---|---|---|---|---|---|---|
| 5m | 170,600 | +0.0954 | [+0.013, +0.179] | **0.024** | +0.0255 | **+0.0699** |
| 15m | 170,600 | +0.0055 | [−0.138, +0.149] | 0.944 | +0.0764 | −0.0709 |
| 30m | 170,600 | +0.0257 | [−0.179, +0.227] | 0.788 | +0.1527 | −0.1270 |
| 60m | 170,600 | +0.0307 | [−0.269, +0.325] | 0.828 | +0.3055 | −0.2748 |

## 3. A different failure mode from any prior test — statistically significant, economically meaningless

The 5-minute horizon **is** statistically significant (p=0.024) — but its excess over baseline is **+0.0699
MNQ points, roughly 0.28 ticks** (1 tick = 0.25 points). This is not a near-miss on materiality; it is two
full orders of magnitude below the 2.0-point materiality floor used throughout this project's Phase 5
hypotheses. **This is a clean, direct illustration of why statistical significance and economic significance
are checked as two separate, both-required conditions in every one of this project's decision rules, not
substitutes for each other.** With n=170,600 observations, the block-bootstrap test has enough power to
detect even a trivially small, economically irrelevant deviation from zero as "significant" — exactly the
scenario this session's own explicit instruction ("do not confuse statistical improvement with economic
improvement") anticipates. The pre-registered decision rule correctly rejects this result despite the
significant p-value, because materiality was required as a separate, non-negotiable condition from the
start, not added after seeing that the p-value alone would have been misleading.

The other three horizons show no significant effect and, notably, **negative** excess versus baseline
(reversal underperforms baseline at 15/30/60 minutes) — no evidence of a build-up or delayed reversal effect
either.

## 4. Does this invalidate the mechanism?

The transient-liquidity-impact reversal mechanism, at this specific detection threshold and these horizons,
shows at most a real but economically negligible effect (a fraction of a tick) at 5 minutes, and no effect
at all beyond that. Combined with the staleness/tradability caveat stated in advance in the pre-registration
(this class of effect, if real, is predominantly exploited by faster market-making participants) — even if
this ~0.07-point effect were somehow real and stable, it would not survive realistic transaction costs
(spread, slippage, commissions), which this markout-only test does not yet subtract. The mechanism is not
shown to produce anything actionable at MNQ's retail-accessible scale.

## 5. Disposition: closed

**H_G is closed** at this specification — not queued for a different threshold or horizon set. This closes
out candidate #147, the incidental observation from Hypothesis B, after appropriately independent
development (a different timescale, a different sample, held back for two full hypothesis cycles) rather
than an immediate chase of the original tempting result.

## 6. Running tally — seven hypotheses tested, seven falsified

A, B, C, D, E, F, and G are now all tested and closed. Unlike B/D/F's "underpowered, directionally
suggestive" pattern, G is a case of the opposite problem — abundant power revealing a real but economically
irrelevant effect — both are informative failure modes, and both are now represented in this project's
research record. Per RESEARCH_RULES.md §1, seven falsified ideas out of ~70 (plus this project's own newly-developed
candidates, like F and G) remains legitimate, expected research texture.

## 7. Variant budget

1 trial logged (`H_G_intraday_post_shock_reversal`, phase 5, "2020-2023 development block"). **Cumulative
count: 9/45.**
