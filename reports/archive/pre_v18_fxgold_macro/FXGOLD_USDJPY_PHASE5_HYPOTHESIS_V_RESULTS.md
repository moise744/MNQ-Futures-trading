# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis V Results: CFTC Positioning Flow (Trend-Confirmation)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_V_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — weak in both directions, a fairly uninformative null

## Gate 1 — Development block (2011-2021)

n=546 matched weekly observations. Correlation between the week-over-week change (delta) in net leveraged-fund
positioning (52-week rolling z-scored) and USD/JPY's own forward 1-week return: **r=+0.0498, p=0.2284**,
CI=[−0.0298, +0.1367] — correctly signed (predicted positive) but weak, not close to significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=157. **r=−0.0306, p=0.7144**, CI=[−0.1937, +0.1327] — wrong-signed, also weak.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A fairly weak, uninformative result in both directions** — unlike Hypotheses G's and H's own decisive
(if ultimately non-significant) contrarian-level results, this trend-confirmation/flow-based construction
shows no meaningful signal at either gate. The week-over-week change in leveraged-fund positioning does not
appear to predict USD/JPY's own forward 1-week return, in either the predicted trend-confirming direction or
the opposite. Combined with Hypotheses G/H's own already-closed level-extremity results, this closes out both
the "level" and "flow" transformations of the CFTC positioning data tested on USD/JPY, neither showing a real
predictive relationship at the 1-week horizon. Not chased into a same-round follow-up (RESEARCH_RULES.md 0.7) — a
cross-pair replication on EUR/USD/GBP/USD, or a different forward horizon, are both named as legitimate,
distinct future candidates, not pursued this round given the weakness of this own result.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=22`. **USD/JPY variant budget: 22 of 40 used, 18
remaining.**
