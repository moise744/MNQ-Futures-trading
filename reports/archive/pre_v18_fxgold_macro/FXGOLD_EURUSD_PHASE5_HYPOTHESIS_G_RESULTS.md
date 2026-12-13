# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis G Results: XAU/USD (Gold) Prior-Day Return as a Leading Indicator via a Shared Dollar-Weakness/Risk-Sentiment Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_G_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — primary horizon correctly signed but weak; a genuine unregistered observation at the 5-day secondary horizon, disclosed but not acted on

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=4,367, r=+0.0169, p=0.3720 — correctly signed (predicted positive) but not significant.

**Gate 1 FAILS on the pre-registered primary horizon.**

**An unregistered observation, disclosed explicitly rather than acted on**: the 5-day secondary horizon is
independently significant and correctly signed (r=+0.0439, **p=0.0132**, CI=[+0.0078, +0.0829], entirely above
zero) — the 10-day horizon is not (r=+0.0141, p=0.4460). Per this pre-registration's own frozen decision rule
(§5), only the 1-day horizon was designated primary and decisive; the 5-day result does not change Gate 1's
own FAIL disposition. Per RESEARCH_RULES.md 0.7's discipline against re-specifying a hypothesis after seeing a result,
this is disclosed as a genuinely interesting observation, not elevated into a new "5-day gold lead-lag"
hypothesis in this same round — a materially different horizon promoted to primary after seeing which one
looked best is exactly the kind of after-the-fact selection this framework's own pre-registration discipline
exists to prevent.

## Gate 2 — Validation block (2022-2024), reported for transparency

n=937, r=+0.0098, p=0.8012 (1-day, moot since Gate 1 already failed) — correctly signed but essentially flat.
5-day: r=+0.0236, p=0.4500 (correctly signed, weak, does not corroborate the dev-block 5-day near-significance).
10-day: r=−0.0005, p=1.0000 (essentially exactly zero).

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Directly contrasted with USD/JPY-K** (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_K_RESULTS.md`, a clean,
internally consistent null across every horizon in both gates): EUR/USD's own result is less uniformly clean —
the primary horizon is weak in both blocks, matching USD/JPY's own pattern, but the dev-block's own 5-day
horizon shows a genuine, independently significant effect not replicated in validation. This is neither a
clean confirmation nor a clean rejection at that specific horizon — it is exactly the kind of single-look,
unregistered result this project's own discipline treats as noise until independently, prospectively
replicated on fresh data, not as evidence on its own.

**A genuinely new, freshly pre-registered EUR/USD-gold hypothesis using the 5-day horizon as its own primary,
decisive gate** — explicitly justified by this disclosed observation rather than derived from it after the
fact — is named as a legitimate future candidate (RESEARCH_RULES.md 0.19: a materially different horizon promoted to
primary is a new hypothesis, not a variant), not tested in this same round.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=7`. **EUR/USD variant budget: 7 of 40 used, 33
remaining.**
