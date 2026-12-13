# Evidence-Gathering — MNQ's Own Test of the FX Track's "Real-Economy Discount-Rate Channel" Macro Family

**Not a pre-registered hypothesis test. Closed entirely at the Discovery stage (RESEARCH_RULES.md 0.15/0.20). No
variant-budget cost — MNQ budget remains 168/175 used, 7 remaining, unaffected.**

## Why this was checked

The FX & XAU/USD track spent an extensive session testing a family of real-economy FRED macro series
(RSAFS retail sales, INDPRO industrial production, HOUST housing starts, UMCSENT consumer sentiment,
ICSA jobless claims, BOPGSTB trade balance, JTSQUR quits rate, JTSJOR job openings, CFNAI composite
activity index) against forward FX-pair returns, with real, if disputed, findings (RSAFS in particular
produced that track's own strongest pooled cross-pair result, Cross-Pair Hypothesis JJ, validation
p=0.0004, though its own development-block gate failed decisively -- disclosed there as plausibly a
2022-2024-regime-specific pattern, not confirmed as regime-general). All of this data is already owned
(`data/external_macro/fred_*.csv`) and had never been tested against MNQ itself, per RESEARCH_RULES.md 0.12's
own non-transfer principle -- a real FX-track finding, or a real FX-track null, tells us nothing about
whether the same channel operates on a structurally different instrument (an equity index, not a
currency pair) until tested fresh.

Two of these nine series were already tested against MNQ specifically before this round: CFNAI
(Hypothesis MMMMM, growth/earnings channel, NOT SUPPORTED, wrong-signed and essentially exactly zero)
and UMCSENT (Hypothesis OOOOO, growth/risk-appetite channel, NOT SUPPORTED, wrong-signed and weak).
ICSA was also already tested (Hypothesis PPP, "bad-news-is-good-news" discount-rate channel, NOT
SUPPORTED but the family's own strongest MNQ near-miss, p=0.097 on the dev block). This evidence-
gathering pass checks the six remaining, never-before-tested-on-MNQ series in one batch: RSAFS,
INDPRO, HOUST, JTSQUR, JTSJOR, BOPGSTB.

## Method

Reused the already-verified `build_monthly_closes` helper (from `scripts/phase5_hypothesis_mmmmm_
cfnai_growth_channel.py`) and the panel-construction convention already established for this family on
MNQ (month `m`'s predictor value vs. MNQ's own realized log return during month `m+1`, no lookahead,
since each series' own final monthly reading is public well before the following month begins).
Predictor transform matched to each series' own already-established FX-track convention: month-over-
month **log growth** for series with a strong secular nominal trend (RSAFS, INDPRO, HOUST), plain
**level change** for series that are already bounded percentages or naturally differenced quantities
(JTSQUR, JTSJOR, BOPGSTB). Restricted strictly to the 2020-2023 development block for every series --
2024 was never touched by any of these six checks.

## Results — a clean, decisive negative finding across the entire remaining family

| Series | Transform | n | r | p |
|---|---|---|---|---|
| RSAFS (retail sales) | log growth | 47 | -0.0595 | 0.6909 |
| INDPRO (industrial production) | log growth | 47 | -0.0442 | 0.7680 |
| HOUST (housing starts) | log growth | 47 | +0.1160 | 0.4374 |
| JTSQUR (quits rate) | level change | 47 | -0.0283 | 0.8501 |
| JTSJOR (job openings) | level change | 47 | +0.0202 | 0.8928 |
| BOPGSTB (trade balance) | level change | 47 | -0.2299 | 0.1200 |

**Every single check is a clean null** -- no series comes remotely close to this project's own
significance bar on the dev block, and unlike RSAFS's own notably strong FX-track validation-block
result, nothing here shows even a dev-block hint worth chasing. BOPGSTB is the closest (p=0.12), still
far short of a genuine near-miss and on a small (n=47) monthly sample.

**RSAFS in particular is a genuinely informative contrast**: the FX track's own strongest finding for
this predictor (a validation-block Stouffer p=0.0004 across three currency pairs) does not replicate on
MNQ's own development block at all (r=-0.06, p=0.69) -- directly consistent with, and reinforcing, that
track's own disclosed caveat that its RSAFS finding may be a currency-market-specific, 2022-2024-regime
artifact rather than a general macro-to-any-risk-asset relationship. An equity index and a basket of
major currency pairs responding differently to the identical real-economy data release is itself a
reasonable, expected outcome (different transmission channels -- consumer spending strength maps more
directly to corporate earnings for an equity index than to a currency's own relative value), not a
contradiction requiring resolution.

## Disposition

**Closed at the Discovery stage for all six series.** No formal pre-registration is warranted for any
of them given the uniformly weak, decisive dev-block outcome -- escalating any one to a formal trial
would not be well-motivated (RESEARCH_RULES.md 0.7/0.21). **This closes the entire "real-economy discount-rate/
growth channel" macro family (all nine series: RSAFS, INDPRO, HOUST, UMCSENT, ICSA, BOPGSTB, JTSQUR,
JTSJOR, CFNAI) as thoroughly explored on the MNQ track** -- one genuine near-miss (ICSA/Hypothesis PPP,
p=0.097), everything else a clean or near-clean null. Whatever macro-driven relationships exist for
MNQ's own forward returns, this specific family of monthly real-economy releases does not appear to be
where they live, at least not in this simple month-over-month-change/level construction.

## What does not change

No prior hypothesis's own disposition is affected. MNQ variant budget: 168 of 175 used, 7 remaining,
unaffected.
