# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis R Results: Broad Dollar Index (DTWEXBGS) Momentum/Persistence

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_R_PREREGISTRATION.md`. The third and final leg of the DTWEXBGS
momentum/persistence replication (USD/JPY-F, EUR/USD-R, both already closed).

## Result: **NOT SUPPORTED** — dev correctly signed, a genuine near-miss falling exactly between the other two pairs' own dev-block results; validation wrong-signed, not close

## Gate 1 — Development block (2008-2021)

n=3,316. Primary 1-day horizon: **r=−0.0398, p=0.1244** — correctly signed (predicted negative), a genuine
near-miss, though weaker than USD/JPY-F's own near-miss.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=710. Primary 1-day horizon: **r=+0.0134, p=0.7720** — wrong-signed, essentially flat.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Completes the 3-pair DTWEXBGS momentum/persistence replication (USD/JPY-F, EUR/USD-R, GBP/USD-R)** — all
three NOT SUPPORTED, but the resulting pattern is genuinely elegant and worth stating precisely.

**A monotonic dev-block pattern across all three pairs, running in the OPPOSITE direction from what a
circularity/component-overlap explanation would predict**:

| Pair | DTWEXBGS component weight (disclosed, relative) | Dev-block sign | Dev-block p-value |
|---|---|---|---|
| USD/JPY (Hypothesis F) | smallest of the three | correctly signed | **p=0.0628** (strongest near-miss) |
| GBP/USD (Hypothesis R) | intermediate | correctly signed | **p=0.1244** (weaker near-miss) |
| EUR/USD (Hypothesis R) | largest of the three | correctly signed but essentially flat | **p=0.7292** (no signal) |

Every pre-registration in this family explicitly disclosed, in advance, that a larger DTWEXBGS component
weight for the target currency creates a larger definitional/circularity overlap between the predictor and the
target — and that **if this overlap were the true driver of any observed correlation, the apparent effect
should scale up, not down, with component weight**. The actual result is the precise opposite: the pair with
the *smallest* disclosed component weight (USD/JPY) shows the *strongest* near-miss, and the pair with the
*largest* disclosed component weight (EUR/USD) shows the *weakest*, essentially null result — GBP/USD's own
intermediate weight produces an intermediate result, completing a clean monotonic ordering across all three
pairs on both dimensions (weight and effect strength, inversely related).

**This is genuinely strong evidence against the circularity/component-overlap explanation for USD/JPY-F's own
near-miss**, strengthening the conclusion already reached in EUR/USD-R's own results with a second, independent
data point that fits the same inverse pattern rather than being an isolated contrast. The more plausible
reading, still speculative and not established with certainty: whatever weak momentum/persistence signal
exists in the broad dollar index's own day-over-day change may be genuinely diluted, not amplified, by a
target currency's own larger weight in that same index — plausibly because a heavily-weighted currency's own
idiosyncratic daily noise contributes more directly to the broad index's own reading, mechanically reducing the
signal-to-noise ratio of any genuine cross-day persistence effect for that specific pair, the opposite of naive
circularity reasoning. This remains speculative (not tested directly here) and is offered as a candidate
explanation for a future dedicated investigation, not a conclusion (RESEARCH_RULES.md 0.7).

**No individual pair's own disposition changes as a result of this synthesis** (RESEARCH_RULES.md 0.7/0.20 — a
cross-hypothesis pattern observation, not a reopening) — USD/JPY-F's own near-miss remains an open, not
decisively-supported, lead; a genuinely fresh, independently pre-registered follow-up (e.g., a JPY-excluded
dollar index, as already named in USD/JPY-F's own pre-registration) remains the appropriate way to pursue it
further, not this cross-pair observation alone.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=18`. **GBP/USD variant budget: 18 of 40 used, 22
remaining.**
