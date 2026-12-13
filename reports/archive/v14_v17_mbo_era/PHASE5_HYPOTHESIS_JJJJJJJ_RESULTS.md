# Phase 5 Results — Hypothesis JJJJJJJ: 1-Minute EMA Pullback Trend Continuation

**Disposition: NOT SUPPORTED — dev block passed both gates cleanly, but the 2024 validation block failed
decisively, collapsing to essentially zero.**

Executed exactly as specified in `reports/PHASE5_HYPOTHESIS_JJJJJJJ_PREREGISTRATION.md`; no definition,
threshold, or decision rule was changed after seeing output (the dev-block numbers were already known from
the Discovery-phase free screen and disclosed in the pre-registration itself, per RESEARCH_RULES.md 0.20's explicit
allowance — the materiality floor of 0.5pt was fixed by an already-established project precedent for this
signal-frequency class, not chosen to flatter this result). Full console output and script:
`scripts/phase5_hypothesis_jjjjjjj_ema_pullback_mnq.py`.

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev 2020-2023) | mean, p, n | +0.7379pt, p=0.0136, n=5886 | mean>0.5pt, p<0.05 | **PASS** |
| 2 (dev cost floor) | mean vs. floor | +0.7379pt vs. 0.5pt | > floor | **PASS** |
| 3 (validation 2024) | mean, p, n | +0.0956pt, p=0.9004, n=1467 | mean>0.5pt, p<0.05 | **FAIL** |

**Overall: NOT SUPPORTED.**

## Interpretation

**A genuine, clean out-of-sample collapse, not a construction bug or a marginal near-miss.** The dev-block
signal (statistically real by both a naive t-test and the project's own more rigorous `block_bootstrap_mean`
tool, checked at two different block sizes before pre-registering — p≈0.012–0.014 throughout) simply did not
persist into 2024: the point estimate itself collapsed from +0.74pt to +0.10pt (a ~7x shrinkage, not merely a
loss of statistical power on a similarly-sized effect — validation had a comparably large sample, n=1,467 vs.
dev's n=5,886, roughly a quarter the size but still well-powered enough to detect an effect of the dev
block's own magnitude had it persisted). Win rate stayed essentially identical across both blocks (24.3% dev
vs. 23.2% validation), consistent with the underlying entry/exit MECHANICS working the same way in both
periods — what changed is the average trade's own profitability, not the frequency or character of signals
fired. This is the classic signature of a genuine regime-specific or overfit dev-block artifact, not a
power-limited near-miss this project's own history treats as "worth a closer look" (the FOMC decision-vs-
minutes family, Hypothesis P, or LLLLLL, all of which showed a validation point estimate that stayed close to
or exceeded the dev-block figure — this is the opposite pattern).

## What this does and does not affect

Does not reopen or touch Hypothesis A's, D's, or N's own frozen dispositions (RESEARCH_RULES.md 0.7/0.22 — a
genuinely distinct construction, not a re-test). Per RESEARCH_RULES.md 0.7, no EMA span, structural-exit level, or
materiality floor is adjusted in response to this result — a different structural-exit EMA or a shorter/
longer stack would each require their own independent, freshly-motivated pre-registration and would consume
a further trial from the now-more-scarce variant budget, not a costless "fix and rerun" of this one. The
already-disclosed, not-escalated pre-market box breakout near-miss remains a separate, still-open candidate,
unaffected by this result.

## MNQ variant budget

Logged as trial_id 196 (`JJJJJJJ_ema_pullback_trend_continuation_mnq`) in `reports/variant_budget_log.jsonl`.
**MNQ variant budget: 191 of 205 used, 14 remaining.**
