# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis C Results: VIX (Risk-Sentiment) Changes as a Leading Indicator for USD/JPY

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_C_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED — decisively WRONG-SIGNED on the development block, not a null**

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,382, r=+0.0929, **p=0.0000** — highly statistically significant, but in the **opposite direction** from
the predicted sign (predicted negative: VIX up → USD/JPY down/yen strengthens; found positive: VIX up →
USD/JPY up/dollar strengthens against yen). Secondary horizons are directionally consistent with this same
wrong sign (5-day: r=+0.0635, p=0.0176, also significant; 10-day: r=+0.0336, p=0.1792, weaker but same sign).

**Gate 1 FAILS** the pre-registered decision rule outright — this is not an underpowered near-miss, it is a
decisive, statistically overwhelming finding in the opposite direction from what the "yen as the safe-haven
currency" mechanism predicted.

## Gate 2 — Validation block (2022-2024), reported for transparency

n=761, r=+0.0292, p=0.5444 — same (wrong) sign as the development block but far weaker and not significant.

## Interpretation, stated plainly per RESEARCH_RULES.md 0.6/0.7

The classic "yen strengthens during risk-off episodes" framing, while a real and repeatedly-documented pattern
in specific crisis episodes (this project's own Kathy Lien corpus documents the August 2024 carry-unwind
directly), **does not describe the average, unconditional 1-day relationship between VIX changes and USD/JPY
over 2008-2021 as a whole** — if anything, the opposite held on average over that period, with statistical
significance. A plausible (not proven) explanation, consistent with a well-known real-world debate in FX
markets: the **US dollar itself** may have been the dominant "flight to safety" currency across much of this
particular 14-year window (a global "dash for cash" in USD terms during acute stress, competing with or
dominating JPY's own safe-haven role), which would produce exactly this wrong-signed-on-average pattern even
though yen-specific carry-unwind episodes (like August 2024) are real and well-documented when they occur.
This is speculation offered for context, not elevated to a claim — the raw data simply shows what it shows.

**Per RESEARCH_RULES.md 0.7's explicit discipline against re-specifying a hypothesis with the opposite sign after
seeing the result, this finding is disclosed as-is and NOT flipped into a new "USD is the dominant safe haven,
predict positive" claim in this same session.** A genuinely fresh, independently pre-registered version of that
claim would require its own new hypothesis and its own trial, following the exact same precedent this
project's own MNQ track already established multiple times for an identical situation (e.g. Hypothesis VVV's
own decisively-wrong-signed momentum finding was not flipped into a same-session reversion claim).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=3`. **USD/JPY variant budget: 3 of 40 used, 37
remaining.**

## A well-motivated candidate for a future, separately-pre-registered hypothesis

A "USD as the dominant safe-haven/dash-for-cash currency during acute risk-off episodes" hypothesis (VIX
change → USD/JPY forward return, predicted POSITIVE, the mirror image of this one) is named here explicitly as
a legitimate future candidate, not tested in this session.
