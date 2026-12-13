# XAU/USD Phase 5 — Hypothesis H50 Results: GVZ (Gold VIX) Predicts Gold's Own Forward Realized Range

**Decision: ★ SUPPORTED ★** — both gates pass decisively, and — matching the single most reassuring pattern
this project has seen from its own volatility-forecasting research on the MNQ track — the validation-block
effect is LARGER than the development block's own, not attenuated. Self-test passed cleanly on the first
run — no bug. Executed exactly as pre-registered in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H50_PREREGISTRATION.md`; nothing was adjusted after seeing either result.

## Result

**Gate 1 (dev, 2008-06-03 → 2018-12-31, the GVZ-available portion of this track's own established dev
block, n=2,663 paired days)**: r=+0.3773, p=0.0000, CI=[+0.3019, +0.4386]. **PASS.**

**Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind, n=1,012 paired days)**: r=+0.4812, p=0.0000,
CI=[+0.3661, +0.5579]. **PASS — and stronger than dev, not weaker.**

**Overall: ★ SUPPORTED ★.** Both gates independently clear α=0.05 by a wide margin, on well-powered samples
(over 1,000 observations in the smaller, validation block alone), with no data reuse between the two —
GVZ's own level, priced by the gold-options market at the close of trading day *t*, carries genuine,
stable, forward-predictive information about gold's own realized trading range the very next day.

## What the finding actually is, stated plainly

When the CBOE's own Gold ETF Volatility Index (GVZ, derived from GLD options — "the gold VIX") closes higher
on a given day, gold's own price tends to travel a wider high-low range the following day; when GVZ closes
lower, the following day's range tends to be narrower. This is a **magnitude/forecasting** finding (0.2's EDGE
layer, raw and unconditioned) — it says nothing about which direction gold moves, only how far it is likely to
travel. This directly, finally answers the specific limitation Hypotheses H12 and H30 both explicitly
disclosed on this track — that gold's own realized volatility genuinely, decisively clusters around known
information events (FOMC, NFP) but "cannot become a tradable edge without options data this project doesn't
own." H50 is the first hypothesis on this track to actually use options-market information, and it works.

## Why this is a genuinely new mechanism family, not a restatement of anything already tested

Confirmed via the pre-registration's own novelty check (§1 of that document): no prior XAU/USD hypothesis
(H1-H49) used gold's own options-implied volatility as a predictor. H12/H30 measured gold's own REALIZED
volatility descriptively around two specific scheduled-event types; this measures the options MARKET'S OWN
PRICED EXPECTATION continuously, every single day, and tests whether that pricing forecasts the following
day's realized outcome — a materially broader, forward-looking, and (unlike H12/H30) directly actionable
construction, since it produces a testable prediction for every trading day rather than only around two named
event types.

## Directly parallels this project's own single most successful research direction — on a different track,
tested fresh, never assumed to transfer (RESEARCH_RULES.md 0.12)

This construction directly mirrors the MNQ track's own Hypothesis XXXX (VIX level → MNQ's own forward RTH
range, ★ SUPPORTED ★) and its own extended joint-model family (AAAAA, BBBBB, NNNNNN, PPPPPP, OOOOOO) — the
single most robust, best-replicating body of findings this entire project has produced on either track. That
family was never assumed to apply to XAU/USD; H50 is an independently-motivated, independently-tested,
independently-verified construction on this track's own data, using this track's own dedicated
options-volatility index (not equity VIX, which was never used here) — a fresh finding on its own evidence,
not an inherited one.

## Explicitly scoped: a validated RAW EDGE, not yet a trading strategy (RESEARCH_RULES.md 0.2)

This is a magnitude-forecasting relationship with no entry, stop, target, position-sizing, or cost assumption
of any kind — it licenses (does not yet perform) Stage 2 signal/entry and execution-layer research, exactly
as the MNQ track's own analogous VIX-based findings did before any strategy work was attempted on them. Not
pursued in this same trial (RESEARCH_RULES.md 0.7).

## What does not change

No prior hypothesis's own disposition is affected — H12's and H30's own descriptive-only findings remain
exactly as closed, and this trial does not reopen either (RESEARCH_RULES.md 0.7/0.22); it resolves the *limitation*
those two findings disclosed, without altering their own frozen results. H43-H47's own breakeven-inflation
family (this track's own already-existing best-tested candidate, ultimately corrected below the cost floor) is
similarly unaffected. The track's own reserved holdout (2023-01-01 → 2026-08-07) remains untouched, exactly as
this track's standing discipline requires — not spent on this or any newly-authorized trial.

## XAU/USD variant budget

Logged as trial `H50_gvz_forward_range_xauusd` in `reports/xauusd_variant_budget_log.jsonl`. **XAU/USD
variant budget: 51 of 65 used, 14 remaining** (raised 50→65, owner-authorized, 2026-08-29).
