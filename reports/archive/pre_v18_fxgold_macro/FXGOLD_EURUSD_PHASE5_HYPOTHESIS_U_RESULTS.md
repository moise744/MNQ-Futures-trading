# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis U Results: CFTC Positioning Extremity, Tail-Only Construction (|z| > 2)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_U_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — a materially better-powered sample than USD/JPY-H's own (84 vs. 48 qualifying weeks), showing a wrong-signed, essentially exactly flat development-block result

## Gate 1 — Development block (2011-2021)

547 total matched weekly observations, **84 with |z| > 2.0** — a genuinely usable sample, well above the
`n < 10` inconclusive floor, and nearly double USD/JPY-H's own comparable dev-block sample (48 qualifying
weeks). **r=+0.0196, p=0.8892** — wrong-signed (predicted negative) and essentially exactly flat.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

157 total matched weekly observations, **16 with |z| > 2.0** — a genuinely small sample, matching this track's
own disclosed small-sample caveat for tail-restricted constructions. **r=−0.0617, p=0.5376** — correctly
signed but far from significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Closes the last previously-identified known coverage gap this session**: USD/JPY-H tested the tail-only
(|z|>2) restriction of CFTC positioning extremity and found an inconclusive-leaning-negative result on a
disclosed-as-underpowered sample (48 dev-block qualifying weeks). EUR/USD had never been tested for this same
construction.

**Unlike USD/JPY-H, EUR/USD's own development-block sample is genuinely well-powered (n=84)** — restricting to
extreme positioning shrinks the sample less severely for EUR/USD than it did for USD/JPY, plausibly reflecting
EUR/USD's own generally larger and more actively-traded leveraged-fund positioning base. Despite the improved
power, the result is a clean, decisive null: r=+0.0196 is essentially indistinguishable from zero, and
wrong-signed. This is a materially more informative result than USD/JPY-H's own inconclusive one — where
USD/JPY-H's own small sample left genuine ambiguity about whether the contrarian tail-reversal theory might
still hold with more data, EUR/USD's own comparably-sized-to-adequate sample shows no hint of the predicted
relationship at all.

**Combined with the already-closed level/extremity family (Hypotheses G/D/D, all NOT SUPPORTED) and this same
tail-restricted family's own first leg (USD/JPY-H, inconclusive-underpowered)**, EUR/USD's own result provides
the clearest evidence yet in this specific mechanism family that CFTC positioning extremity — level or tail,
any threshold tested so far — does not carry genuine 1-week-forward predictive content for EUR/USD. A GBP/USD
version is named as the natural next step to complete the 3-pair picture for this final gap, not performed
this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=21`. **EUR/USD variant budget: 21 of 40 used, 19
remaining.**
