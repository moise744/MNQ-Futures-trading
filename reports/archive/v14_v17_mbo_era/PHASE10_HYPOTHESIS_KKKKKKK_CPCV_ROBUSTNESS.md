# Phase 10 — Hypothesis KKKKKKK: Budget-Free CPCV + Leave-One-Month-Out Robustness Check

**Not a new hypothesis test. Not logged against the MNQ variant budget.** Reuses KKKKKKK's own already-frozen fast-approach Bollinger-touch construction exactly as specified (RESEARCH_RULES.md 0.7/0.20 — a robustness characterization of an already-closed result, not a re-test). Directly motivated by KKKKKKK's own disclosed validation-block shortfall (Gate 3: mean=+0.3729pt, p=0.3068, n=1,345 — correctly signed, not a collapse) — asks whether the underlying relationship is genuinely stable across the full combined 2020-2024 history, matching the established due-diligence precedent already applied to Hypothesis XXX and to this session's own strongest findings (RRRRRR, TTTTTT, AAAAAAA/BBBBBBB).

## Result

`scripts/phase10_hypothesis_kkkkkkk_cpcv_robustness.py`. Pooled dev+validation (2020-2024), n=6,093 sequential fast-approach trades.

**1. PSR**: per-trade Sharpe +0.0411, PSR (vs. benchmark 0) = 0.9998 — the pooled Sharpe is strongly distinguishable from zero. Full-sample pooled mean=+0.5635pt, p=0.0008 — the combined 2020-2024 sample **clears both significance and the 0.5pt materiality floor** on its own terms.

**2. CPCV path-stability** (8 chronological groups, all 28 combinatorial 2-group paths): 89.3% of paths land with a positive mean; 42.9% are both independently significant and material. A solid, not fragile, profile — comparable to or better than several other genuine findings elsewhere in this project (e.g. the FX & XAU/USD track's own GBP/USD-U CFTC result).

**3. Leave-one-calendar-month-out** (60 distinct months): **all 60 of 60 (100%) leave-one-month-out estimates stay both positive AND significant** — removing any single month, individually, never flips the sign or destroys significance. The point estimate stays confined to an extraordinarily narrow range ([+0.4892, +0.6053]pt) against the full-sample estimate of +0.5635pt — no single month drives the result.

## Interpretation

This is the "genuinely stable" robustness signature this project has repeatedly used to distinguish a real, broadly-distributed relationship from a fragile or single-period artifact (matching the pattern already found for the FX & XAU/USD track's own CFNAI, RSAFS, and FOMC-decision-vs-minutes families — all showed this same 100%-leave-one-out-stable profile). **This materially strengthens the reading, already offered in KKKKKKK's own results doc, that the validation-block shortfall (p=0.3068 on n=1,345) is a genuine power limitation specific to the smaller 2024-only subsample — not evidence the underlying relationship is fragile, unstable, or a dev-block-only artifact.** On the fuller, better-powered combined sample, the signal is both real and stable.

## What this does not change

**Does not reopen or change KKKKKKK's own frozen NOT SUPPORTED disposition** (RESEARCH_RULES.md 0.7/0.20 — the pre-registered three-gate decision rule was applied exactly as specified, and Gate 3 failed on its own genuinely blind terms; a diagnostic characterizing robustness after the fact does not retroactively pass a gate). This strengthens the case that KKKKKKK's own construction — H_WWW's Bollinger touch, filtered to the top tercile of 5-minute approach speed — is a genuinely promising, well-motivated candidate for a future session with either (a) a longer validation sample (more MNQ history), or (b) an owner-authorized fresh re-test with a materially different validation split, should either become available. Neither pursued here.

## Disposition

Closed. **MNQ variant budget unaffected: 192 of 205 used, 13 remaining.**
