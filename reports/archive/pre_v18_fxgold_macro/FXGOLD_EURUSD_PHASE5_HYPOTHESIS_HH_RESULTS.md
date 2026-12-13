# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis HH Results: JOLTS Quits Rate — Labor-Market-Confidence/Discount-Rate Channel

**Pre-registered as:** `reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_HH_PREREGISTRATION.md`. **Disposition: NOT
SUPPORTED.** Wrong-signed and weak on both gates — not a near-miss in either direction.

## Result

| Gate | Block | n | r | p | Significant? | Correctly signed (negative)? |
|---|---|---|---|---|---|---|
| 1 | Dev 2008-2021 | 167 | **+0.0756** | 0.3318 | No | **No** |
| 2 | Validation 2022-2024 | 35 | **+0.2204** | 0.2033 | No | **No** |

Gate 1 fails outright — the predicted negative relationship (rising US quits rate → dollar strength → EUR/USD
falls) is not merely absent, it points the opposite way, though weakly. Gate 2 is wrong-signed too, and its
own point estimate is materially larger in magnitude than Gate 1's (+0.22 vs. +0.08) — but at n=35 months this
falls well short of significance (p=0.2033), and per the frozen decision rule Gate 2 is reported for
transparency only, never decisive once Gate 1 has already failed.

## Interpretation

**A clean, unremarkable wrong-signed null — not a near-miss, and not a result that motivates further
investment.** Unlike several of this track's other discount-rate-channel predictors (RSAFS, UMCSENT, INDPRO —
each of which showed at least one gate landing close to or clearing significance somewhere across the 3-pair
family), the quits-rate construction shows no meaningful signal on EUR/USD in either block. Two candidate,
undecided explanations, offered but not tested here (RESEARCH_RULES.md 0.7): (1) the quits rate may simply carry
weaker or noisier forward-return information at monthly resolution than the hard activity/spending releases
already tested; or (2) the level-change transformation (chosen because JTSQUR is already a bounded percentage,
unlike RSAFS/INDPRO/HOUST's own log-growth treatment) may not be the right normalization for this specific
series — a log-ratio or a rate-of-change-of-rate transform could behave differently, though testing that would
itself be a new, separately-logged hypothesis variant (RESEARCH_RULES.md 0.19), not performed on this same look.

## Cross-pair replication — deliberately NOT pursued this round

Per RESEARCH_RULES.md 0.21 (deprioritization without declaring impossibility) and matching the precedent already
established for USD/JPY Hypothesis KK (Industrial Production, `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_KK_RESULTS.md`
— "given this result's own comparative weakness... spending two more trials to replicate a result weaker than
several already-closed nulls in the same family would not be well-motivated"): this result is wrong-signed and
weak on both gates, with no genuine near-miss anywhere to motivate a replication. **Neither USD/JPY (3 of 40
remaining, reserved for high-confidence candidates only) nor GBP/USD (7 of 40 remaining) is spent replicating
this specific construction this round** — a disclosed, deliberate budget-conservation judgment call, not a
default. If a materially different transformation of the quits-rate series is proposed in a future session, it
would be a new hypothesis (0.19), free to test on any pair fresh.

## Variant budget

`FXGOLD_EURUSD_HH_jolts_quits_rate`, trial_id 34, phase 5. EUR/USD variant budget: **34 of 40 used, 6
remaining.**
