# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis L Results: Monday-to-Tuesday Reversal ("Turnaround Tuesday")

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_L_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — wrong-signed and weak in BOTH blocks, does NOT replicate USD/JPY-R's own promising pattern

## Gate 1 — Development block (2008-2021)

726 Monday-Tuesday pairs. Correlation between Monday's own daily return and the immediately following
Tuesday's own daily return: **r=+0.0231, p=0.6660**, CI=[−0.0867, +0.1416] — **wrong-signed** (predicted
negative/reversal) and weak, not remotely close to significance.

**Gate 1 FAILS**, decisively.

## Gate 2 — Validation block (2022-2024)

157 Monday-Tuesday pairs. **r=+0.0322, p=0.7410**, CI=[−0.1252, +0.1856] — also **wrong-signed**, also weak.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A genuinely informative, tempering result for USD/JPY-R's own promising cross-block consistency.** USD/JPY-R
showed a correctly-signed, near-miss-magnitude correlation in both blocks, with the validation block's own
point estimate actually *strengthening* relative to development (r=−0.0865 dev → r=−0.1166 validation). EUR/USD
shows the opposite pattern entirely: wrong-signed (positive, not negative) in both blocks, both weak — not a
near-miss in the predicted direction at all, and not even a directionally-inconsistent result (which would at
least suggest noise around a real signal) — a clean, decisive non-replication.

**This does not itself falsify USD/JPY-R's own result** (RESEARCH_RULES.md 0.7 — that hypothesis's own frozen
disposition is unaffected, and its own two-block consistency remains a genuine, disclosed property of its own
data). But it materially tempers the earlier optimism that the Turnaround Tuesday pattern might be a
generalizable, cross-pair FX phenomenon: **the first of two planned cross-pair replications shows no trace of
the effect, in either direction or magnitude.** A plausible, undecided explanation: USD/JPY-R's own result may
be a genuine, pair-specific — rather than general-FX — phenomenon, possibly connected to JPY's own distinct
market structure (its role as a funding/safe-haven currency, already documented elsewhere in this track to
produce genuinely different behavior from EUR/USD and GBP/USD on several other calendar and event-based
hypotheses in this session). Alternatively, USD/JPY-R's own result, despite its encouraging cross-block
consistency, may simply be a chance pattern in a single pair's own data that a GBP/USD replication would also
fail to reproduce. **GBP/USD's own replication (already planned as the next step in this family) becomes even
more decisive now**: if GBP/USD also fails to replicate, the balance of evidence would favor "USD/JPY-specific
or chance," not "general FX phenomenon requiring more power" — recorded here as the standing interpretive
question for that next test, not resolved by this one alone.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=12`. **EUR/USD variant budget: 12 of 40 used, 28
remaining.**
