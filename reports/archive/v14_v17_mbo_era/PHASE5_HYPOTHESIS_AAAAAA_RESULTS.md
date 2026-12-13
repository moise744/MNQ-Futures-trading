# Phase 5 — Hypothesis AAAAAA Results: H_ZZZZZ's Own Signal, Magnitude-Filtered, With a Genuine Execution Design

**Decision: NOT SUPPORTED** (Gate 3 fails on statistical power, not on sign or magnitude). Construction
frozen in `reports/PHASE5_HYPOTHESIS_AAAAAA_PREREGISTRATION.md`, unmodified.

## A construction bug caught and fixed BEFORE trusting any result (RESEARCH_RULES.md 0.7)

The first run of `scripts/phase5_hypothesis_aaaaaa_zzzzz_magnitude_filtered_execution.py` produced **n=0
qualifying trades** — a self-evidently broken output, since the underlying population (already published in
`reports/PHASE6_ZZZZZ_EXECUTION_DESIGN_CHARACTERIZATION.md`) is known to contain ~150+ dev-block days.
Diagnosed directly: `qualifying["date"]` and `build_daily_atr`'s own Series index are both plain
`datetime.date` objects (verified by direct inspection), but `build_trades` looked them up via
`atr_by_date.get(pd.Timestamp(d))` — wrapping the key in `pd.Timestamp` before a lookup against a
`date`-indexed Series silently returns `None` on every call (a type-mismatch, not a missing-data condition),
so every candidate day was skipped. Fixed by removing the erroneous `pd.Timestamp()` wrap; the self-test's own
synthetic `atr_by_date` construction had the identical latent bug and was fixed the same way. This is a
mechanical implementation error in new, not-yet-trusted code — no dev or validation result had actually been
produced by the buggy run (`n_bets=0`, placeholder `return_series=[0,0,0]`, logged as trial 160 and preserved,
append-only, but excluded from the cumulative trial count as a superseded erroneous run, matching this
project's own established precedent, e.g. `XAUUSD_PHASE5_HYPOTHESIS_H48`). The corrected re-run (trial 161) is
what is reported and counted below.

## Result

**Gate 1 (dev, 2020-2023, n=169)**: mean=+36.3653pt, p=0.0000 — cleanly significant. **PASS.**
**Gate 2 (dev materiality floor, 2.0pt)**: +36.37pt comfortably clears it. **PASS.**
**Gate 3 (validation, 2024, n=34, genuinely blind)**: mean=+24.5882pt (clears the 2.0pt floor comfortably,
and is directionally consistent with — same order of magnitude as — the dev-block estimate), but **p=0.1930
— not significant. FAIL.**

**Overall: NOT SUPPORTED**, per the frozen three-gate rule — a genuine near-miss driven by sample size, not a
sign reversal or a collapse toward zero. The validation-block subset (top-tercile-magnitude AND
low-relative-volume, both conditions applying simultaneously) is a fairly rare combination within a single
calendar year (n=34 out of ~250 trading days in 2024), a real, disclosed statistical-power limitation of this
specific triple-conditioned construction, not evidence the underlying effect has vanished.

## The stop-design finding — directly confirms the characterization work's own prediction

**Stop-hit rate: 0.6% (dev), 0.0% (validation).** Mean stop distance: ≈430-465pt (1.5×ATR(20), reused
unchanged from this project's own established convention). This is the single most important operational
finding of this trial: **the ATR-scaled stop essentially never binds** — a dramatic contrast with the
already-characterized 10-25pt fixed-stop scenario, which would have triggered on 68-79% of qualifying
top-tercile days (per `PHASE6_ZZZZZ_EXECUTION_DESIGN_CHARACTERIZATION.md`'s own MAE table). This directly
confirms the pre-registration's own stated rationale (§0): a mechanism-derived, sufficiently wide stop lets
the position ride out its own natural intraday drawdown rather than being cut short by it — the execution
design worked exactly as intended on the stop-width dimension specifically.

## Interpretation, disclosed honestly, not chased further this round (RESEARCH_RULES.md 0.7/0.21)

This is a materially more encouraging shape than a clean rejection: the dev-block result is decisively
significant, the validation-block point estimate is large and correctly signed, and the stop-design
innovation (a wide ATR-scaled stop replacing an untenable tight one) is now empirically confirmed to work as
designed. The shortfall is specifically statistical power on a small (n=34), triple-conditioned validation
subset — not a reversal, not a collapse, and not a stop-design failure. Two honest, disclosed paths forward,
neither pursued in this same trial: (1) a budget-free CPCV/robustness diagnostic on the pooled dev+validation
series, matching this project's own established precedent for near-misses; (2) a genuinely fresh,
independently pre-registered follow-up using a longer or differently-split validation window, should the
owner authorize one. **XXXXX remains the genuinely independent alternative track, per the owner's own explicit
instruction, and is not deprioritized by this result.**

## What does not change

H_ZZZZZ's, H_UUUUU's, H_YYYYY's, and H_XXXXX's own frozen dispositions are unaffected (RESEARCH_RULES.md 0.7/0.22 —
this is a new, distinct execution-layer hypothesis, not a re-test of any of them). No threshold, stop
multiple, or exit rule was adjusted after seeing the dev or validation result. **MNQ variant budget: 156 of
175 used, 19 remaining** (the buggy trial 160 is excluded from this count; only the corrected trial 161 is
counted, per this project's own established convention).
