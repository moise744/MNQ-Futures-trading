# MNQ Phase 5 — Hypothesis RRRRRR Results: Dealer Gamma Exposure (GEX) Predicts MNQ's Forward RTH Range — ★ SUPPORTED ★

**Decision: ★ SUPPORTED ★ — both gates pass decisively.** The first new SUPPORTED MNQ hypothesis since the
2026-08-29 research freeze, and the first to clear every point of that freeze document's own 5-point bar for
spending one of the track's 3 protected trials. Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_RRRRRR_PREREGISTRATION.md`; nothing was adjusted after seeing the result. The
self-test passed cleanly on the first run — no implementation bug this trial.

## Result

**Gate 1 (dev, 2020-01-01 → 2023-12-31, n=1,032)**: r=−0.3717, p=0.0000, CI=[−0.4275, −0.3110]. **PASS** —
strongly significant, correctly signed (more negative dealer gamma → wider forward RTH range, exactly the
predicted amplification-via-forced-hedging mechanism).

**Gate 2 (validation, 2024-01-01 → 2024-12-31, genuinely blind, n=259)**: r=−0.2752, p=0.0000, CI=[−0.4160,
−0.1272]. **PASS** — strongly significant, correctly signed. Some attenuation from the dev-block magnitude
(−0.37 → −0.28) is present but the relationship remains decisively robust and independently significant on
data GEX had never touched before this trial.

**Overall: ★ SUPPORTED ★.**

## Why this candidate cleared the freeze document's own bar (recap, full detail in the pre-registration §0)

1. **Genuinely different information source**: GEX is derived from SPX/SPY options-market open interest and
   dealer positioning — an entirely different market and data type from every price-geometry construction
   already closed this session on MNQ's own 1-minute tape.
2. **A named, specific, verifiable structural mechanism**: dealer delta-hedging flows (documented in the
   academic literature — e.g. Egebjerg & Kokholm 2024 — and in CBOE's own working papers on 0DTE gamma
   squeezes) mechanically amplify realized volatility when aggregate dealer gamma is negative, and dampen it
   when positive. This is real institutional order flow, not a fitted narrative.
3. **Free Discovery-phase due diligence performed before spending the trial**: the dev-block correlation
   (r=−0.3716, p=0.0000) and a joint-regression incrementality check against VIX (GEX remained independently
   significant, coef=−29.69, t=−8.38, p<0.0001, net of VIX's own coef=+37.42, t=10.56, p<0.0001; joint
   R²=0.223) were both computed for free before this hypothesis was pre-registered.
4. **A genuinely fresh, walk-forward-blind test was possible**: GEX had never touched any MNQ (or XAU/USD, or
   FX) hypothesis before this trial — the standard dev/validation split remained fully blind.
5. **Not spent reflexively**: found via directed research (a literature search into options-market-structure
   mechanisms, per the owner's own explicit "read papers" instruction), and earned its place on the free
   due-diligence evidence alone before any trial was committed.

## Disclosed nuance, stated honestly

This is explicitly a **raw EDGE-layer magnitude finding** (RESEARCH_RULES.md 0.2) — it predicts how LARGE MNQ's own
forward range is likely to be, not which direction price will move. It does not, by itself, resolve the
freeze document's own stated priority gap (a genuine DIRECTIONAL signal) — two directional constructions
using the same GEX data (a signed morning-to-afternoon trend-continuation score, and an unsigned trend/chop
efficiency-ratio measure) were free-checked during Discovery and came back weak/null (r=−0.0079, p=0.906 and
r=−0.0460, p=0.098 respectively), disclosed in the pre-registration rather than pursued as this trial. This
result joins, and is genuinely incremental to, the already-validated magnitude-forecasting family
(H_XXXX/AAAAA/BBBBB/NNNNNN/OOOOOO/PPPPPP) — the freeze document's own §2(b)-(d) discussion of what can
realistically be done with a magnitude-only edge (a volatility instrument, contingent on options data this
project does not own; session/risk-planning context; or a risk-management overlay, four of which have already
failed for the existing magnitude family) applies to this finding too, not a claim of a new tradable strategy.

A natural next step, not pursued in this same trial (RESEARCH_RULES.md 0.7): a joint GEX+VIX+MNQ's-own-trailing-range
model, extending the already-established BBBBB-style joint-model family with this newly-validated, genuinely
incremental predictor.

## MNQ variant budget

Logged as trial `RRRRRR_gex_forward_range_mnq` (trial_id 178 in the raw append-only log; the 173rd genuine
trial per this track's own `cumulative_trial_count`, excluding already-disclosed superseded/duplicate entries)
in `reports/variant_budget_log.jsonl`. **MNQ variant budget: 173 of 175 used, 2 remaining.**
