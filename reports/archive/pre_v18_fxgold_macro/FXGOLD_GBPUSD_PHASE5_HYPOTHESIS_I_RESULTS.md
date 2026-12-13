# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis I Results: Equity-Selloff Risk-Currency Barometer

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_I_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — the strongest dev-block near-miss in this family, but validation reverses sign a third time

## Gate 1 — Development block (2020-2023)

Using the frozen MNQ selloff threshold reused from USD/JPY-N/EUR/USD-I (−0.015793): 125 qualifying
extreme-selloff days out of 1,242 total (identical qualifying set to both prior legs of this family). Mean
forward GBP/USD 1-day return following a selloff day: −0.000885; following an ordinary day: +0.000062.
Difference = **−0.000947, p=0.0988** — correctly signed (predicted negative) and the **strongest dev-block point
estimate of all three pairs tested in this family** (vs. USD/JPY-N's −0.000205 and EUR/USD-I's −0.000538), the
closest genuine near-miss to significance so far. CI=[−0.002319, +0.000186] narrowly contains zero.

**Gate 1 FAILS**, but by the smallest margin in this family.

## Gate 2 — Validation block (2024), same frozen threshold

17 qualifying extreme-selloff days out of 311 total (identical count to both prior legs). Difference =
**+0.000448, p=0.2060** — **wrong-signed** (predicted negative), the third pair in this family to show a
validation-block sign reversal from its own development-block lean.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation — completing the three-pair equity-selloff/risk-barometer family

**All three pairs now tested; none supported, but a striking, consistent pattern emerges across the family**:

| Pair | Mechanism | Dev diff | Dev p | Validation diff | Validation p |
|---|---|---|---|---|---|
| USD/JPY (N) | carry-funding-unwind | −0.000205 | 0.7792 | −0.000475 | 0.1264 (correctly signed) |
| EUR/USD (I) | flight-to-USD-safety | −0.000538 | 0.2052 | +0.000903 | 0.0916 (wrong-signed) |
| GBP/USD (I) | flight-to-USD-safety | **−0.000947** | **0.0988** | +0.000448 | 0.2060 (wrong-signed) |

**A monotonic dev-block strengthening pattern across the three pairs** (USD/JPY weakest → EUR/USD middle →
GBP/USD strongest), directionally consistent with sterling's own structurally greater vulnerability to
risk-off capital flight (the UK's persistent twin deficits, named in this hypothesis's own §2 mechanism, imply
a larger reliance on continued foreign inflows than either the US or the eurozone) — but this pattern is
**speculative and not established by this test alone**: all three dev-block results individually fail to
reach significance, and **two of the three validation blocks (EUR/USD, GBP/USD) reverse sign outright**, while
only USD/JPY's own validation result stays correctly signed (itself only a near-miss). Per RESEARCH_RULES.md 0.7, this
cross-pair pattern is disclosed as an interesting, internally consistent dev-block gradient — not acted on or
elevated into a new claim — since the validation evidence does not corroborate it for two of the three pairs.

**No hypothesis's own disposition changes** — this is a cross-hypothesis synthesis (RESEARCH_RULES.md 0.7), not a
reopening of USD/JPY-N or EUR/USD-I. With this, the equity-selloff/risk-barometer family joins the
extreme-move-reversal and CFTC/COT-positioning families as a case where individually plausible mechanisms
fail to generalize cleanly across all three major USD pairs at this sample-size scale — in contrast to the
FOMC meeting-tier family's own unusually strong cross-pair consistency. A same-day contemporaneous
(rather than forward-lagged) construction, and/or a more extreme selloff threshold, remain named, distinct
future candidates for this family, not pursued this round.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=9`. **GBP/USD variant budget: 9 of 40 used, 31
remaining.**
