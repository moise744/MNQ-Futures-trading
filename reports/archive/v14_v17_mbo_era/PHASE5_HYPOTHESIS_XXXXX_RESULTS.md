# Phase 5 — Hypothesis XXXXX Results: Consecutive Same-Direction-Day Streak Length Predicting Reversal

**Result: NOT SUPPORTED — a genuine near-miss on both gates, correctly signed throughout, not a sign reversal
like the two immediately preceding directional hypotheses this session.** Executed exactly as pre-registered
in `reports/PHASE5_HYPOTHESIS_XXXXX_PREREGISTRATION.md`; no threshold or definition was adjusted after seeing
the validation-block result. Full script:
`scripts/phase5_hypothesis_xxxxx_streak_length_reversal_mnq.py`.

## 1. What was tested

Whether a sustained (≥3 consecutive trading days) same-direction streak predicts a reversal (a negative
aligned move, measured against the streak's own direction) the following day, using
`engine.features.significance.block_bootstrap_mean` (the project's own standard tool, block_size=1,
n_bootstrap=5000).

## 2. Result

| Gate | n (long-streak subset) | mean aligned_move | 95% CI | p |
|---|---|---|---|---|
| **Gate 1 (dev, already examined during Discovery)** | 245 | **−19.6949pt** | [−40.33, +0.35] | 0.0556 |
| **Gate 2 (validation, genuinely blind)** | 53 | **−12.8962pt** | [−46.98, +21.02] | 0.4592 |

**Both gates correctly signed** (negative, matching the predicted reversal direction) — **neither reversed
sign**, a materially different and more encouraging failure shape than the two immediately preceding
directional hypotheses this session (VVVVV and WWWWW, both of which flipped sign entirely on validation).
Gate 1 is a near-miss (p=0.0556, essentially identical to the Discovery-phase one-sample t-test's own p=0.0661,
confirming the project's own bootstrap tool and the simpler exploratory test agree). Gate 2 is not close to
significance, but the validation-block long-streak subset is genuinely small (n=53, since a ≥3-day streak is,
by construction, a relatively rare event within a single calendar year) — the wide confidence interval reflects
real sample-size limitation, not a contradicting point estimate.

## 3. Interpretation

**Overall NOT SUPPORTED per the frozen two-gate rule — stated plainly, not softened by the more encouraging
failure shape.** The mechanism (streak-length-driven exhaustion) is not confirmed by this test. But this is
genuinely distinguishable from VVVVV's and WWWWW's own results, both of which actively reversed sign on
validation — here, the same directional lean persists in both blocks, at a magnitude that is actually similar
in scale (−19.7pt dev vs. −12.9pt validation, the same order of magnitude, not a collapse toward zero or a
flip). The most honest reading: this looks more like a real-but-underpowered effect than either a spurious
dev-block artifact (VVVVV) or a regime-specific 2020 artifact (WWWWW, independently confirmed via its own
year-breakdown diagnostic this session).

**This is consistent with, though does not itself prove, the Discovery-phase due-diligence check performed
before pre-registering** (`reports/PHASE5_HYPOTHESIS_XXXXX_PREREGISTRATION.md` §2): a year-by-year breakdown of
the dev-block long-streak subset found 3 of 4 years correctly signed, with the strongest single year being
2022 (not 2020) — direct evidence this candidate was not simply another COVID-crash-whipsaw artifact before it
was ever formally tested. That check does not guarantee out-of-sample success (and did not, here) but appears
to have correctly screened out the kind of spurious, single-year-driven pattern that closed WWWWW.

**Per RESEARCH_RULES.md 0.7/0.21, not chased with a different streak-length threshold (e.g., ≥2 or ≥4) in this same
round** — the ≥3 cutoff was fixed a priori and disclosed as such before this result was seen; adjusting it now
would be exactly the kind of post-hoc threshold-shopping RESEARCH_RULES.md 0.7 exists to prevent. A genuinely fresh,
independently-motivated future attempt at a different threshold, or a longer sample once more MNQ history
becomes available (the validation-block subsample's own thinness is a real, disclosed power limitation this
specific construction cannot escape without more history), would be a legitimate, distinct future candidate —
not pursued here.

## 4. Variant budget

1 trial logged (`H_XXXXX_streak_length_reversal_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 153/155 — 2 remaining.**
