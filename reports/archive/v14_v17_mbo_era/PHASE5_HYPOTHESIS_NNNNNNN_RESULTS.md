# Phase 5 — Hypothesis NNNNNNN Results: NOT SUPPORTED — Dev Gates Passed, Validation Decisively Reversed

**Frozen pre-registration**: `reports/PHASE5_HYPOTHESIS_NNNNNNN_PREREGISTRATION.md`. Nothing in this
construction was adjusted after seeing any result (RESEARCH_RULES.md 0.7/0.20). The pre-registration disclosed a
genuine year-instability concern (2 of 4 dev years correctly signed and significant, 2 wrong-signed but not
significant) BEFORE this result was computed.

## Result

`scripts/phase5_hypothesis_nnnnnnn_xxx_19min_hold.py`. Trial 200, `H_NNNNNNN_xxx_19min_hold_mnq`.

| Gate | Block | n | mean pts | p | Outcome |
|---|---|---|---|---|---|
| 1 | Dev (2020-2023) | 5,990 | +0.9058 | 0.0220 | **PASS** |
| 2 | Dev materiality floor (0.5pt) | 5,990 | +0.9058 | — | **PASS** (clears comfortably) |
| 3 | Validation (2024, genuinely blind) | 1,686 | **−0.8808** | 0.2268 | **FAIL** |

**Overall: NOT SUPPORTED.**

## Interpretation — a decisive reversal, not a power-limited near-miss

Gate 3 did not merely fall short of significance on a thin sample — the validation-block point estimate is
**wrong-signed and comparable in magnitude to the dev-block estimate in the opposite direction** (−0.88pt vs.
+0.91pt dev), on a reasonably sized sample (n=1,686). This is a materially more decisive rejection than
MMMMMMM's own materiality-floor shortfall (which never even reached Gate 3) and is the single clearest
confirmation of the year-instability concern already disclosed in the pre-registration before this result was
seen: the 2021/2022 correctly-signed-and-significant years and the 2020/2023 wrong-signed-but-not-significant
years within the dev block were not two isolated noisy years bracketing a real effect — they were an early
warning that this specific 19-minute-hold construction's own sign is genuinely unstable across time, and 2024
landed squarely on the "wrong" side of that instability, decisively rather than marginally.

**A methodological note, matching MMMMMMM's own already-disclosed pattern**: this formal test's own dev-block
population (n=5,990) again differs from the Discovery-phase sweep's own preliminary population (n=4,702) at
the identical 19-minute hold, for the identical reason — the sweep used a uniform 30-minute lockout for
cross-hold comparability, while this formal test correctly uses a hold-matched (19-minute) lockout. Both are
legitimate constructions for their own stated purposes; this is disclosed explicitly rather than treated as a
discrepancy.

## What this closes

This closes the 18-23-minute cluster identified by the full 1-to-30-minute grid sweep on XXX's own
construction (`XXX_HOLDPERIOD_SWEEP_EVIDENCE_GATHERING` — no separate report was written for that Discovery
pass; its full results table is reproduced in the NNNNNNN pre-registration itself). Per RESEARCH_RULES.md 0.7, having
now formally tested this cluster's own single best point and found a decisive reversal — not merely an
underpowered miss — **no further point within this already-examined cluster is pursued**. Testing 18, 20, 21,
22, or 23 minutes next, having just seen 19 fail this way, would be exactly the post-hoc parameter-chasing this
discipline exists to prevent, especially given the year-instability signature already flagged the whole cluster
as a higher-risk candidate before any of it was tested.

## Where this leaves the Bollinger speed-of-approach investigation, in full

Both branches of the KKKKKKK-family hold-period search initiated per the owner's own explicit "search below 30
minutes, not fixed at 1 minute, go on until we found something powerful" instruction are now closed:

- **WWW/KKKKKKK (tight touch-bar-extreme stop)**: full 1-30 minute grid searched. Global optimum (9 minutes,
  Hypothesis MMMMMMM) passed significance decisively but fell short of the materiality floor by a real margin.
  **KKKKKKK's own original 10-minute construction remains the strongest, most representative result** — the
  only one in this entire hold-period search to clear both dev gates AND retain a correctly-signed (if
  non-significant) validation result, with independently-confirmed 100% leave-one-month-out robustness on the
  pooled series.
- **XXX (wider, ATR-scaled stop)**: full 1-30 minute grid searched. Global optimum (19 minutes, this trial)
  passed both dev gates cleanly but reversed decisively on validation — the weakest, least trustworthy result
  of the entire investigation, exactly as its own disclosed year-instability concern predicted.

**Honest overall conclusion**: across two independently-searched full grids (60 hold-period/construction
combinations total, 1-30 minutes on each of WWW's and XXX's own stop designs), no hold period below 30 minutes
converts this signal family into a candidate that clears all three gates. The mechanism's own underlying
information (a fast approach to a Bollinger extreme predicting reversion) is real and has now been
demonstrated multiple times at the 10-minute KKKKKKK construction specifically — but this investigation has
not found a way to execute it meaningfully faster than that original 10-minute hold, despite an exhaustive,
honestly-disclosed search of every integer value from 1 to 30 minutes on two structurally different stop
designs.

## Disposition

NOT SUPPORTED. Does not reopen KKKKKKK's, XXX's, or MMMMMMM's own frozen dispositions (RESEARCH_RULES.md 0.22).

**MNQ variant budget: 195 of 205 used, 10 remaining.**
