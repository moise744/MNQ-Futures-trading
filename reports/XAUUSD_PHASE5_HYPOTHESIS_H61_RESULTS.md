# XAU/USD Phase 5 — Hypothesis H61 Results: Treasury Note Auction Demand — NOT SUPPORTED, Correctly Signed but Not Significant

**Decision: NOT SUPPORTED — Gate 1 (development) FAILS, correctly signed but far short of significance.**
Executed exactly as pre-registered in `reports/XAUUSD_PHASE5_HYPOTHESIS_H61_PREREGISTRATION.md`; nothing was
adjusted after seeing the result. The self-test passed cleanly on the first run — no implementation bug found
this trial.

## Result

**Gate 1 (dev, 2003-05-05 → 2018-12-31, n=213 qualifying 7-Year/10-Year auction events)**: r=+0.0592,
p=0.4210, CI=[−0.0854, +0.1990]. **FAIL** — correctly signed (weaker demand, i.e. a higher sign-flipped
predictor value, associated with a somewhat higher next-day gold return, matching the predicted
sovereign-debt-risk/safe-haven-rotation direction) but far from significant — not a genuine near-miss, a small
effect indistinguishable from noise at this sample size. Non-overlap confirmed before testing (minimum 6
calendar days between qualifying auction base dates — no overlapping windows). Per the frozen pre-
registration, Gate 1's failure means the validation block is correctly NOT touched — it remains genuinely
blind for any future use.

**Overall: NOT SUPPORTED.**

## Interpretation

The sovereign-debt-risk/safe-haven-rotation mechanism proposed for Treasury auction demand does not clear
this track's own significance bar over the full 2003-2018 development block, though the point estimate leans
the predicted direction. A plausible, undecided explanation, not tested here (RESEARCH_RULES.md 0.7): the mechanism's
own motivating narrative (Treasury demand weakness as a signal of fiscal-sustainability concern specifically)
is itself argued elsewhere in this track's own Kathy Lien Research Foundation study to be a relatively
*recent* (2022-2024-era) framing for gold's own price behavior — a regime-dependent relationship diluted, not
falsified, by pooling it across the full ~16-year development window, which includes long stretches (e.g.
2003-2007, 2015-2019) where this specific narrative was not a prominent market theme. A sub-period restriction
to a more recent, fiscal-stress-salient window is named as a legitimate, distinct future candidate, not
pursued in this same trial.

**Cross-hypothesis observation, not itself a claim**: this trial's own data-access METHOD is reused from the
MNQ track's own already-closed Hypothesis OOO (which tested a different mechanism — funding-stress spillover
into equities — and was also NOT SUPPORTED there, though for entirely unrelated reasons: MNQ's own construction
used a narrower, discrete-threshold event design over a much shorter 2020-2023 window). No conclusion from
that MNQ result was assumed or transferred here (RESEARCH_RULES.md 0.12) — this trial's own mechanism, predicted sign,
and construction were independently specified and independently found weak on gold's own, much longer history.

## What does not change

No other hypothesis's own disposition is affected. The track's own reserved holdout (2023-01-01 →
2026-08-07) remains untouched. The MNQ track's own existing Treasury-auction data
(`data/treasury_auctions/notes_raw.json`) and Hypothesis OOO's own frozen disposition are both unaffected —
this trial used a freshly-downloaded, separate data file (`notes_raw_2003_2022.json`) covering this track's
own dev/validation window.

## XAU/USD variant budget

Logged as trial `H61_treasury_auction_demand_xauusd` (trial_id 63) in
`reports/xauusd_variant_budget_log.jsonl`. **XAU/USD variant budget: 63 of 65 used, 2 remaining.**
