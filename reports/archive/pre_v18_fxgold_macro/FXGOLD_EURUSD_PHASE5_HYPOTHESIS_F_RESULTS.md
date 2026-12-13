# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis F Results: FOMC Meeting-Tier Volatility Impact, Confirmation on the Track's Own Standard 2022-2024 Validation Window

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_F_PREREGISTRATION.md`.

## Result: **NOT CONFIRMED** — correctly signed but not significant, a genuine but unremarkable null

12 SEP meetings, mean |2-day reaction| = 0.00777 (≈0.78%). 12 intermeeting decisions, mean |reaction| = 0.00523
(≈0.52%). Difference = +0.00254, p=0.2272, CI=[−0.00157, +0.00661] — correctly signed (predicted positive) but
comfortably short of significance, with the confidence interval containing zero.

**Gate FAILS.** Hypothesis F is NOT CONFIRMED on this specific window.

## Interpretation — genuinely different from USD/JPY-J's own result, informative on its own terms

**A materially different outcome from USD/JPY-J's own test on the identical window and identical construction**
(USD/JPY: wrong-signed, diff=−0.29pp, p=0.4052; EUR/USD: correctly signed, diff=+0.25pp, p=0.2272). Where
USD/JPY showed the effect fully reversing on 2022-2024, EUR/USD shows the predicted direction intact, just
underpowered — a much closer miss, structurally similar to how EUR/USD-E's own 2017-2020 validation block also
came up correctly-signed-but-not-significant rather than reversed.

**This weakens, rather than corroborates, the specific mechanistic explanation offered for USD/JPY-J's own
failure** (that 2022-2024's own USD/JPY-specific anomalous character — the aggressive Fed hiking cycle making
intermeeting decisions unusually consequential for that pair — narrowed or reversed the SEP-vs-intermeeting
gap). If that explanation were the dominant driver and were a market-wide phenomenon (as the Fed's own
policy actions are, not JPY-specific), a comparable reversal would be a reasonably expected outcome for EUR/USD
too — instead EUR/USD shows no reversal, only reduced power. This is consistent with, though does not prove,
a more pair-specific reading: whatever made 2022-2024 unusual for the SEP-vs-intermeeting comparison may have
been more USD/JPY-specific (e.g., a JPY-specific factor, such as the Bank of Japan's own dramatic policy
divergence and the yen-carry-trade dynamics prominent throughout 2022-2024, potentially amplifying
intermeeting-decision reactions specifically in USD/JPY) than a generic US-monetary-policy-regime effect that
would be expected to hit every USD pair equally.

**Updated cross-pair picture for the FOMC meeting-tier mechanism, now spanning three windows each for two
pairs:**

| Pair | 2008-2016 | 2017-2020 | 2022-2024 |
|---|---|---|---|
| USD/JPY | p=0.0276 ✓ | p=0.0448 ✓ (fragile) | p=0.4052, WRONG-signed |
| EUR/USD | p=0.0272 ✓ | p=0.4024 ✗ | p=0.2272 ✗ (correct sign) |

Neither pair shows a clean three-for-three pattern; both show the effect clearly in the earliest window and
weaken thereafter, but via different failure modes (USD/JPY reverses outright on the most recent window; EUR/USD
never reverses, just loses power). Not adjudicated further this round (RESEARCH_RULES.md 0.7) — GBP/USD's own
equivalent test on this window is a natural next step to complete the three-pair picture.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=6`. **EUR/USD variant budget: 6 of 40 used, 34
remaining.**
