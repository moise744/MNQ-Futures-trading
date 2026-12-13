# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis BB Results: Does Broad Dollar Strength Fully Explain USD/JPY's Own "Wrong-Signed" VIX Relationship?

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_BB_PREREGISTRATION.md`.

## Result: a genuinely split, informative outcome — the two blocks disagree on which of the three pre-registered outcomes obtains, itself the most informative finding

## Gate 1 — Development block (2008-2021)

n=3,186. OLS: `usdjpy_fwd_ret ~ const + vix_change + dxy_ret`.

- `vix_change` coefficient: **+0.000186, p=0.0002** — small in magnitude but statistically significant, and
  still **positive** (same direction as Hypothesis C's own raw, unconditional finding).
- `dxy_ret` coefficient: +0.230026, p=0.0000 — the dollar's own broad move is, unsurprisingly, a much larger
  and highly significant driver of USD/JPY's own forward return.
- R²=0.0272.

**Outcome: RESIDUAL SAME-DIRECTION EFFECT.** Even after netting out the dollar's own broad contemporaneous
move, USD/JPY still shows a small but statistically real *additional* sensitivity to VIX changes, in the same
(non-classic-JPY-safe-haven) direction as Hypothesis C's own raw finding — the broad-dollar effect (Hypothesis
AA) does **not** fully explain USD/JPY's own C-hypothesis result in this block; some genuine, small, USD/JPY-
specific anomalous component remains.

## Gate 2 — Validation block (2022-2024)

n=704.

- `vix_change` coefficient: **−0.000148, p=0.2837** — small, not significant, and has flipped sign (negative,
  the classic safe-haven direction) though far from statistically distinguishable from zero.
- `dxy_ret` coefficient: +0.856799, p=0.0000 — a materially larger coefficient than the development block's own
  (+0.230 → +0.857), meaning USD/JPY's own forward return became roughly 3-4× more sensitive to the broad
  dollar's own contemporaneous move in this later period — a striking, disclosed side observation, not chased
  further this round.
- R²=0.1956 — also materially higher than development's own 0.0272, consistent with USD/JPY moving much more
  in lockstep with the broad dollar index during 2022-2024.

**Outcome: FULLY EXPLAINED.** In this block, once the dollar's own (now much larger) broad move is controlled
for, USD/JPY's own residual VIX sensitivity is statistically indistinguishable from zero — Hypothesis AA's own
broad-dollar effect does fully account for USD/JPY's own relationship with VIX in this specific window.

## Interpretation

**The two blocks give genuinely different, non-corroborating answers to the question this hypothesis asked**,
which is itself informative, consistent with this track's own repeatedly-documented pattern that USD/JPY's
own 2022-2024 window is a confirmed statistical outlier (`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`)
with unusually elevated trend and volatility. A plausible, undecided reading (not established by this
hypothesis alone): the 2022-2024 window's own extreme, sustained dollar strength (driven by an aggressive Fed
hiking cycle and BoJ divergence) may have been so dominant that essentially all of USD/JPY's own daily variance
became explainable by the broad-dollar factor alone, mechanically crowding out any smaller, JPY-idiosyncratic
signal that might be more visible in a calmer, more typical period — consistent with the development block's
own smaller, still-detectable residual effect.

**Neither outcome supports the "genuine masked classic JPY-safe-haven effect" reading** that would have shown
up as a significant *negative* `vix_change` coefficient — development shows a small but real *same-direction*
residual (the opposite of the classic framing, just smaller than the raw/unconditional effect), and validation
shows no residual effect at all in either direction. **This further tempers, rather than reverses, USD/JPY-C's
and USD/JPY-Z's own already-cautious framing**: there is no evidence here of a hidden classic safe-haven effect
waiting to be uncovered once the broad-dollar effect is controlled for — if anything, development block's own
small residual leans further in the non-classic direction.

**This decomposition is explicitly diagnostic, not a new tradable claim** (§6 of the pre-registration) — `dxy_ret`
is a contemporaneous, same-window covariate, not a forecasting-usable predictor, and no causal claim is made
about the direction of the relationship between the dollar's own broad move and USD/JPY's own move (both may
be jointly driven by a common underlying flow). A future, properly-designed forecasting test (using only
information available at the point of prediction, not a contemporaneous covariate) would be needed before any
of this could inform a genuinely tradable signal — named as a legitimate future step, not pursued this round
(RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=28`. **USD/JPY variant budget: 28 of 40 used, 12
remaining.**
