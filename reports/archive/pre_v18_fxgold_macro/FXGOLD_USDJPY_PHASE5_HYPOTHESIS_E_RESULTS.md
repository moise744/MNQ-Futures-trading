# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis E Results: April Calendar-Month Seasonality

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_E_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 wrong-signed, not significant; Gate 2 correctly signed AND significant (but small-sample, disclosed as such in advance)

## Gate 1 — Development block (2008-2021)

April: n=359 days (14 distinct years), mean daily return = −0.000131. Non-April: n=4,002 days, mean daily
return = +0.000019. Difference (April − non-April) = −0.000150, **p=0.5188** — wrong-signed (predicted
positive) and far from significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), reported for transparency

April: n=76 days (only 3 distinct years — 2022, 2023, 2024), mean daily return = +0.001739. Non-April: n=862
days, mean daily return = +0.000208. Difference = +0.001531, **p=0.0080** — correctly signed and, taken at face
value, strongly significant.

**Gate 2 is moot** (Gate 1 already failed per the frozen decision rule), but is itself a genuinely notable
result, reported in full with its own explicitly pre-registered caveat: this validation-block "significant"
result rests on only **3 distinct Aprils** — a very thin basis for a seasonal claim regardless of the nominal
p-value, exactly the small-sample caution this pre-registration flagged in advance (§5) before any result was
seen. A p-value computed from a block bootstrap with `block_size=5` on 76 total days drawn from only 3
independent yearly episodes should not be read as comparably strong evidence to a p=0.008 result drawn from a
much larger number of genuinely independent episodes.

## Interpretation

**A clean, decisive dev-block rejection of the specific seed claim** (seed #61's "April specifically as
historically strong for USD/JPY") over the fullest, most rigorous test available (14 distinct Aprils,
2008-2021): the effect is not merely absent, it points weakly in the wrong direction. This is a useful,
informative negative result for a claim that had no crisp causal mechanism to begin with (§2 of the
pre-registration explicitly disclosed the absence of a specific named participant) — consistent with RESEARCH_RULES.md
0.7's staleness-gate expectation that well-known, easily-interpreted calendar patterns are unlikely to survive
rigorous out-of-sample testing.

**The validation-block result is disclosed honestly, not suppressed, despite being moot for the frozen
decision** — and it is yet another instance of this track's now-recurring "development block fails, 2022-2024
validation block shows a real-looking effect" pattern, joining USD/JPY-A (10yr yield) and USD/JPY-D (oil) as
the third such case, now across three genuinely unrelated predictor/mechanism types (a macro yield, an
energy-price series, and now a pure calendar classification). **This considerably strengthens, rather than
merely repeats, the general "2022-2024 was macro-anomalous" caution already flagged in USD/JPY-D's own results
report**: a calendar effect sharing no economic content whatsoever with a yield differential or an oil price
cannot plausibly be driven by the same "dollar co-moved with rising yields/oil" mechanism proposed there —
which suggests either (a) 2022-2024 genuinely was an unusual enough period that many unrelated statistical
tests turn up spurious "significant" results purely from a smaller, more volatile, differently-distributed
sample (a general small-sample/regime-anomaly concern, not specific to any one predictor's own story), or (b)
each of these three findings is coincidental and unrelated. **Not adjudicated here** (RESEARCH_RULES.md 0.7) — this
observation is recorded as a track-wide methodological note worth keeping in mind for any future hypothesis
whose validation-block result looks unexpectedly strong, not chased into a new hypothesis this round.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=5`. **USD/JPY variant budget: 5 of 40 used, 35
remaining.**
