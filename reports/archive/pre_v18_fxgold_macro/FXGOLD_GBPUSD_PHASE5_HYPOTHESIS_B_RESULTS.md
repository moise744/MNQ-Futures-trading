# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis B Results: VIX (Risk-Sentiment) Changes as a Leading Indicator for GBP/USD via the Risk-Currency/Safe-Haven-Demand Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_B_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 correctly signed but essentially flat; Gate 2 correctly signed, a near-miss, directionally consistent across horizons

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,370, r=−0.0068, p=0.7876 — correctly signed (predicted negative) but essentially zero. Secondary horizons
also correctly signed and weak (5-day: r=−0.0275, p=0.4536; 10-day: r=−0.0260, p=0.3624).

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), reported for transparency

n=754, r=−0.0719, p=0.0544 — correctly signed, a genuine near-miss. 10-day horizon corroborates directionally
(r=−0.0594, p=0.0860, also a near-miss); 5-day weaker but still correctly signed (r=−0.0209, p=0.5172).

**Gate 2 FAILS** (moot given Gate 1's failure, reported per this track's transparency standard).

## Interpretation

**A directionally cleaner, though still non-decisive, result than either prior VIX/risk-sentiment test in this
track.** Contrasted with USD/JPY-C (dev block decisively WRONG-signed, p=0.0000 — a genuine falsification of
the "yen is safe haven" story) and EUR/USD-C (dev block wrong-signed, gates pointing in opposite directions),
**GBP/USD-B is the first of the three risk-sentiment tests where every single horizon, in both the dev and
validation blocks, points the same (correctly predicted) direction** — it simply never clears significance
anywhere. This is a materially different failure shape: not a falsification of the underlying mechanism (as
USD/JPY-C effectively was) and not a genuinely mixed/inconsistent signal (as EUR/USD-C was), but a small,
directionally consistent, statistically inconclusive effect across the board — the closest any of this track's
three currency-vs-VIX tests has come to looking like a real but underpowered relationship, rather than either a
clean null or a wrong-signed rejection.

**Read alongside EUR/USD-C's own disclosed disambiguation caveat**: since GBP, like EUR, has no independent
safe-haven narrative competing with the dollar's own (unlike JPY), this consistent-but-weak result is at least
compatible with (not proof of) a dollar-safe-haven-dominance story extending to sterling as well as to the euro
— though, as already disclosed for EUR/USD-C, this specific design cannot separate "GBP is a risk currency"
from "USD is a safe haven," so no such claim is asserted here. **Not chased into a follow-up this round**
(RESEARCH_RULES.md 0.7) — a larger sample, a longer validation window (once the 2025 holdout is eventually available
for this purpose), or the same genuinely disambiguating multi-currency design already named for EUR/USD-C would
all be legitimate future steps.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=2`. **GBP/USD variant budget: 2 of 40 used, 38
remaining.**
