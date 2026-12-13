# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis O Results: WTI Oil Price vs. Forward EUR/USD Returns

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_O_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — weak on the primary 1-day horizon in both blocks; an unregistered, non-decisive secondary-horizon lean disclosed but not acted on

## Gate 1 — Development block (2008-2021)

n=3,385. Primary 1-day horizon: **r=−0.0196, p=0.2956** — correctly signed (predicted negative) but weak, not
close to significance. Secondary horizons (reported for transparency, not decisive): 5d r=+0.0059 (p=0.7640,
wrong-signed), 10d r=+0.0016 (p=0.9388, wrong-signed, essentially flat).

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=715. Primary 1-day horizon: **r=+0.0099, p=0.8012** — wrong-signed, essentially flat. Secondary horizons: 5d
r=−0.0495 (p=0.1516, correctly signed), 10d r=−0.0520 (p=0.0772, correctly signed, a genuine near-miss).

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A clean, uninformative null on the primary 1-day horizon in both blocks** — the eurozone net-oil-importer
mechanism shows no meaningful relationship to EUR/USD's own next-day return, in either the development or
validation period. This closes the genuine coverage gap this hypothesis was designed to fill: all three pairs
now have their own oil-price hypothesis on record. **The oil family across the three pairs shows no consistent
pattern**: USD/JPY-D found a validation-block-significant (though dev-block-near-miss-wrong-signed) result;
GBP/USD-C found the most internally inconsistent result in the track (a cross-block sign reversal at longer
horizons); EUR/USD-O finds a clean, uninformative null on its own primary horizon in both blocks. No two of the
three pairs share the same result shape — consistent with this track's own recurring theme (already documented
for the extreme-move-reversal and COT-positioning families) that plausible macro mechanisms often fail to
generalize uniformly across major USD pairs.

**An unregistered secondary-horizon observation, disclosed but not acted on** (RESEARCH_RULES.md 0.7): the 10-day
validation-block horizon shows a correctly-signed near-miss (p=0.0772), the only horizon/block combination in
this hypothesis showing any real lean toward the predicted mechanism. Per this track's own established
discipline, this is recorded as a data point for a future, freshly-pre-registered 10-day-primary hypothesis, if
ever pursued — not promoted or acted upon within this same round.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=15`. **EUR/USD variant budget: 15 of 40 used, 25
remaining.**
