# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis Z Results: AAII Weekly Retail Sentiment (Contrarian Risk-Unwind Channel)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_Z_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 is decisively significant but WRONG-signed, not a null, replicating the exact tension disclosed in advance in this hypothesis's own pre-registration

## Gate 1 — Development block (2008-2021)

n=729 AAII weekly reports. Pearson r=+0.0807, **p=0.0294** — **statistically significant, but in the OPPOSITE
direction from what was predicted** (predicted negative: higher retail bullishness → weaker USD/JPY via a
risk-unwind/JPY-safe-haven-bid channel; actual: higher retail bullishness associated with a STRONGER USD/JPY
the following week).

**Gate 1 FAILS** — decisively, not a near-miss.

## Gate 2 — Validation block (2022-2024)

n=155 AAII weekly reports. Pearson r=−0.0409, p=0.6134 — correctly signed but far from significant, and does
not corroborate the development block's own (wrong-signed) significant finding either.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED.**

## Interpretation

**This replicates, on a genuinely new and independent data source, the exact same directional pattern already
found by Hypothesis C (VIX/risk-sentiment).** Hypothesis C found that VIX increases were associated with
USD/JPY moving UP (dollar strengthening), not down — the opposite of the classic "yen is the safe-haven
currency" framing — and speculated, without independent proof, that the US dollar itself may be a dominant
"flight to safety" currency on this specific pair, at least across this specific development-block window.

**This hypothesis's own Gate 1 result shows the identical directional pattern**: a market-wide risk-sentiment
proxy (here, retail equity bullishness rather than options-implied volatility) moving in the "more risk-on"
direction is followed by USD/JPY strengthening, not weakening — consistent with, though not independently
proving, the same speculative dollar-dominance explanation. **This is now the second, genuinely independent
risk-sentiment-type predictor (after VIX) to show this same wrong-signed-relative-to-the-classic-JPY-safe-
haven-framing pattern on USD/JPY specifically**, a materially stronger piece of evidence for that speculative
reading than either result alone, since the two predictors are constructed from entirely different underlying
data (options-market-implied volatility vs. a retail-investor sentiment survey).

**Per RESEARCH_RULES.md 0.7's explicit discipline, this pattern is disclosed and NOT flipped into a same-session
"USD-dominance" claim or re-tested with the opposite sign** — a genuinely fresh, independently pre-registered
hypothesis explicitly testing the mirror-image "USD as dominant safe haven, JPY as a secondary/competing
safe-haven currency" framing remains the appropriate way to formally test this now-twice-observed pattern, not
performed this round. **Cross-pair replication (EUR/USD, GBP/USD)** is also named as a natural next step — if
this pattern is USD/JPY-specific (as Hypothesis C's own results already suggested for VIX, given EUR/USD-C and
GBP/USD-C both showed different, less decisive patterns than USD/JPY-C), that would further sharpen this
reading; if it appears on EUR/USD or GBP/USD too, that would argue for a more general phenomenon. Neither
performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=26`. **USD/JPY variant budget: 26 of 40 used, 14
remaining.**
