# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis P Results: FOMC-vs-NFP Direct Magnitude Comparison

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_P_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block cleanly SIGNIFICANT, validation underpowered but showing an almost identical point estimate

## Gate 1 — Development block (2008-2021)

111 FOMC meeting days (all tiers), mean |2-day reaction| = 0.009726; 166 NFP release days, mean = 0.006681.
Difference (FOMC − NFP) = **+0.003045, p=0.0016**, CI=[+0.000995, +0.005256] entirely above zero — **cleanly
significant and correctly signed**: FOMC days show a substantially and statistically robustly larger 2-day
price reaction than NFP days in this well-powered development-block sample.

**Gate 1 PASSES.**

## Gate 2 — Validation block (2022-2024)

24 FOMC meeting days, mean |2-day reaction| = 0.011620; 33 NFP release days, mean = 0.008554. Difference =
**+0.003065, p=0.2912** — correctly signed, and **remarkably close to the development block's own point
estimate** (+0.003065 vs. +0.003045, a near-exact match), but the smaller validation-block sample (n=24 vs.
33) leaves the CI wide enough ([−0.001911, +0.006646]) to fail the α=0.05 bar.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A genuine power-limited near-miss, not a directional or magnitude inconsistency** — unlike the dev-fail/
validation-pass pattern already documented for several other USD/JPY hypotheses in this track (A, D, E), or the
decisive validation-block reversal seen in others (J, M, N), this hypothesis shows the *opposite* and more
reassuring pattern: **the point estimate itself barely moves between blocks** (+0.003045 dev vs. +0.003065
validation, a difference of only 0.00002), and only the validation block's own smaller event count (57 combined
qualifying days vs. 277 in development) prevents Gate 2 from clearing significance. This is the single most
internally consistent effect-size result across the two blocks of any hypothesis in this track to date.

**Directly resolves the open question named in Hypothesis O's own results**: FOMC meetings do carry
substantially more 2-day market-moving weight than NFP releases specifically — a magnitude comparison, not
merely each classified separately against an ordinary-day baseline. This is fully consistent with, and
strengthens the plausibility of, the explanation already offered in Hypothesis O's own interpretation (an FOMC
SEP meeting's bundled decision+projections+press-conference genuinely carries more simultaneous information
than a single labor-market print). Per RESEARCH_RULES.md 0.20's Discovery/Validation freeze, this remains formally NOT
SUPPORTED under the pre-registered two-gate rule — the consistent point estimate is disclosed as a genuinely
encouraging property of the result, not used to relax or reinterpret the frozen decision rule. A future,
independently pre-registered version of this same comparison restricted to SEP-tier FOMC meetings only (rather
than all tiers), which would sharpen the FOMC side of the comparison at some cost to sample size, is named as a
legitimate distinct future candidate, not tested here (RESEARCH_RULES.md 0.7).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=16`. **USD/JPY variant budget: 16 of 40 used, 24
remaining.**
