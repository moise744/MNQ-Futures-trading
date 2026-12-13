# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis K Results: XAU/USD (Gold) Prior-Day Return as a Leading Indicator via a Shared Dollar-Weakness/Risk-Sentiment Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_K_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed on both gates, but weak throughout, no horizon reaching significance

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=4,360, r=−0.0164, p=0.4092 — correctly signed (predicted negative) but weak. Secondary horizons also
correctly signed and weak: 5-day r=−0.0033, p=0.8720; 10-day r=−0.0120, p=0.5700.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), reported for transparency

n=937, r=−0.0402, p=0.2420 — correctly signed, somewhat larger in magnitude than the dev-block result but
still not significant. Secondary horizons: 5-day r=−0.0264, p=0.4280 (correctly signed); 10-day r=−0.0064,
p=0.9108 (essentially flat).

**Gate 2 FAILS** (moot given Gate 1's failure, reported per this track's transparency standard).

## Interpretation

**The first hypothesis in this track using XAU/USD itself as a cross-asset predictor for an FX pair returns a
clean, internally consistent null** — every single horizon in both blocks points the predicted direction
(gold strength one day weakly associated with subsequent yen strength), but none approaches significance. This
is a materially different, more benign failure shape than either of this track's other risk-sentiment-adjacent
hypotheses: unlike Hypothesis C (VIX, decisively wrong-signed, p=0.0000 on the development block — an actual
falsification of the "yen is the primary safe haven" framing) and unlike Hypothesis F (dollar-index momentum,
a genuine near-miss at p=0.0628), gold's own lagged relationship with USD/JPY shows no sign flip and no
near-miss — just a small, consistently-directioned, statistically unremarkable effect.

**A plausible, disclosed reading**: gold and JPY may both partially reflect a shared dollar-weakness/
risk-sentiment theme, but the specific one-day-lagged transmission tested here does not appear strong or
reliable enough to detect with this construction — consistent with (not proof of) the idea that whatever
cross-asset risk-sentiment relationship exists between these two instruments operates primarily contemporaneously
(same-day, which this hypothesis deliberately did not test — see the pre-registration's own §1 disclosure)
rather than with next-day forecasting content. A genuinely fresh, separately-pre-registered same-day
contemporaneous-correlation hypothesis (a different, non-forecasting claim, explicitly out of scope for this
one) is named as a possible but lower-priority future direction — contemporaneous co-movement alone has
limited trading relevance without a genuine timing edge, so this is not a strong recommendation, only a
disclosed option.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=11`. **USD/JPY variant budget: 11 of 40 used, 29
remaining.**
