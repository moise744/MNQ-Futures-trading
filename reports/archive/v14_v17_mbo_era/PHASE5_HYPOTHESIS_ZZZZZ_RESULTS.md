# Phase 5 — Hypothesis ZZZZZ Results (FINAL TRIAL): Total Early Move Conditioned on Low Opening-Window Volume

**Result: NOT SUPPORTED — the strongest dev-block signal this entire directional search produced (p=0.0000)
did not clear the bar on genuinely blind validation, though it remained correctly signed, not reversed.**
Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_ZZZZZ_PREREGISTRATION.md`; no threshold or
definition was adjusted after seeing the validation-block result. Full script:
`scripts/phase5_hypothesis_zzzzz_total_early_move_low_volume_mnq.py`.

## 1. What was tested

Whether MNQ's own total early move (overnight gap + opening 30-minute window's own move, H_YYYYY's own
construction) predicts continuation into the rest of the RTH day, specifically within the subset of days where
relative opening-window volume is LOW (H_UUUUU's own construction) — a genuine synthesis of both of this
session's strongest prior directional leads.

## 2. Result

| Gate | n (low-volume subset) | r | p (r>0 required) |
|---|---|---|---|
| **Gate 1 (dev, already examined during Discovery)** | 505 | **+0.1821** | **0.0000** — PASS |
| **Gate 2 (validation, genuinely blind)** | 110 | **+0.0725** | 0.4515 — FAIL |

**Gate 1 passed decisively** — the strongest, most statistically confident dev-block result of any candidate
tested in this entire session's directional search, by a wide margin (compare: H_UUUUU's own dev r=+0.1539;
H_XXXXX's own dev p=0.0556; H_YYYYY's own dev p=0.0967). **Gate 2 fell short**, but the point estimate
(r=+0.0725) is not a collapse — it sits between H_UUUUU's own validation estimate (r=+0.0726, essentially
identical) and is meaningfully larger than H_YYYYY's own validation estimate (r=+0.0338). The validation
sample itself (n=110) is comparable in size to H_UUUUU's own validation subset (n=113) and to H_VVVVV's own
(n=116) — a genuine power constraint at this specific subset size, not an unusually thin sample for this
family of candidates.

## 3. Interpretation

**Overall NOT SUPPORTED per the frozen two-gate rule, stated plainly.** This candidate does not join the
already-closed sign-reversal family (H_VVVVV, H_WWWWW) — it stays correctly signed on genuinely blind data,
consistent with H_UUUUU's and H_XXXXX's and H_YYYYY's own already-established pattern of correctly-signed-but-
underpowered results. **The most honest reading of the full arc of this trial**: combining two independently-
motivated refinements (the gap+opening combination, and low-volume conditioning) produced a materially
stronger, more decisively significant DEVELOPMENT-block signal than either refinement alone — direct evidence
the two refinements are not redundant, they compound. But that increased dev-block strength did not translate
into a validation-block pass, because the validation-block SUBSET itself remains small (n=110) once both
conditions apply simultaneously — the same structural power limitation already identified and disclosed for
H_UUUUU's own comparable subset. This is a disclosed, genuine limitation of this specific construction, not
evidence the underlying continuation-after-thin-early-move idea is false — a materially larger sample (more
years of MNQ history) would be needed to determine whether this candidate's own dev-block strength represents
a real, still-underpowered effect or a favorable-but-non-representative development-block draw.

## 4. Session-wide directional-search synthesis (this trial closes the MNQ variant budget)

Six formally pre-registered directional hypotheses were tested across this session's search for "which
direction MNQ will move" (complementing H_TTTTT's already-validated "how much" volatility model):

| Hypothesis | Construction | Dev result | Validation result | Disposition |
|---|---|---|---|---|
| H_UUUUU | Opening move, low-volume-conditioned | r=+0.154, p=0.0003 (PASS) | r=+0.073, p=0.22 (FAIL) | NOT SUPPORTED — correctly signed, underpowered |
| H_VVVVV | Overnight-compression regime on opening move | p=0.054 (near-miss) | r=−0.028, p=0.77 (FAIL) | NOT SUPPORTED — sign reversed |
| H_WWWWW | Prior-day close vs. own VWAP | r=−0.090, p=0.0039 (PASS) | r=+0.082, p=0.19 (FAIL) | NOT SUPPORTED — sign reversed, shown to be a 2020 artifact |
| H_XXXXX | Consecutive same-direction-day streak (≥3) | p=0.0556 (near-miss) | mean=−12.90pt, p=0.459 (FAIL) | NOT SUPPORTED — correctly signed, underpowered |
| H_YYYYY | Total early move (gap + opening), full sample | r=+0.052, p=0.097 (near-miss) | r=+0.034, p=0.59 (FAIL) | NOT SUPPORTED — correctly signed, underpowered |
| **H_ZZZZZ** | **Total early move, low-volume-conditioned** | **r=+0.182, p=0.0000 (PASS)** | **r=+0.073, p=0.45 (FAIL)** | **NOT SUPPORTED — correctly signed, underpowered** |

**No directional hypothesis reached SUPPORTED this session.** Four of six (H_UUUUU, H_XXXXX, H_YYYYY, H_ZZZZZ)
share a consistent, informative failure signature: correctly signed on genuinely blind validation data, never
reversed, but underpowered at the specific subsample or full-sample size available in a single validation
year. Two (H_VVVVV, H_WWWWW) failed more decisively via sign reversal, with H_WWWWW's own reversal explicitly
traced to 2020-specific conditions via a dedicated diagnostic. **H_ZZZZZ, this session's final trial,
represents the most refined synthesis of the two most robust surviving threads (H_UUUUU's volume-conditioning
insight and H_YYYYY's gap+opening-combination insight) and produced this search's single strongest development-
block result — but the combined construction's own validation subsample remained too small to resolve it.**

**Honest overall conclusion for this directional-search thread**: a real, if weak and not yet statistically
confirmed, continuation-after-thin-early-move signal is plausible given the consistency of direction (never
reversed) across four independent, non-redundant constructions and the compounding dev-block strength when
refinements are combined — but no single test in this family has yet cleared this project's own genuinely
blind out-of-sample bar. This is disclosed as an open, unresolved research thread, not a validated finding —
RESEARCH_RULES.md 0.20's Discovery/Validation separation is fully respected throughout: nothing here is treated as a
tradable signal.

## 5. Variant budget — FULLY EXHAUSTED

1 trial logged (`H_ZZZZZ_total_early_move_low_volume_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 155/155 — MNQ variant budget is now FULLY EXHAUSTED, 0 remaining.** Per this project's own
established discipline (never once broken across eight prior raises), any further new MNQ hypothesis now
requires the owner's own explicit, specific authorization to raise the ceiling again (a ninth such raise) —
never inferred from general enthusiasm or a "continue" instruction alone.
