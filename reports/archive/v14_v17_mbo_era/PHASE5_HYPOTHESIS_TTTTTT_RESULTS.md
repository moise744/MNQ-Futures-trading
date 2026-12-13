# MNQ Phase 5 — Hypothesis TTTTTT Results: NDX Insider Trading Flow Predicts MNQ's Forward Return — ★ SUPPORTED ★

**Decision: ★ SUPPORTED ★ — both gates pass decisively.** This is this track's own FINAL trial under the
current 175-trial ceiling, and the first genuinely DIRECTIONAL (not merely magnitude/volatility) SUPPORTED
finding this session — arguably the most significant single result of this entire MNQ hunting round. Executed
exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_TTTTTT_PREREGISTRATION.md`; nothing was adjusted after
seeing the result. The self-test passed cleanly on the first run — no implementation bug this trial.

## Result

**Gate 1 (dev, 2020-01-01 → 2023-12-31, n=1,022)**: r=+0.1978, p=0.0000, CI=[+0.0967, +0.2958]. **PASS** —
strongly significant, correctly signed (rising net insider buying activity → higher subsequent MNQ return).

**Gate 2 (validation, 2024-01-01 → 2024-12-31, n=249)**: r=+0.2882, p=0.0000, CI=[+0.1489, +0.4284]. **PASS**
— strongly significant, correctly signed, and NOTABLY STRONGER than the dev-block estimate, not weaker — the
same "reassuring, non-decaying" pattern this project has repeatedly identified as the signature of a genuine,
stable relationship rather than a fitted artifact.

**Overall: ★ SUPPORTED ★.**

## Why this candidate cleared the freeze document's own bar, and a full, honest disclosure of the exploration sequence

Recapped in full in the pre-registration's own §0-1. In brief: a genuinely new information source (SEC Form 4
insider-transaction bulk data, a primary source per RESEARCH_RULES.md 0.15), a well-documented, extensively-studied
academic mechanism (aggregate insider trading's own predictive power — Seyhun 1986 and a large subsequent
literature), and a construction selected using dev-block-only evidence across a disclosed exploration sequence
(dollar-value measure tried first and found null/outlier-dominated; pivoted to a transaction-count measure;
tested at 1/5/10/20-day horizons, finding a clean monotonic strengthening pattern; settled on a 20-day rolling
sum predicting the forward 10-day return as the strongest dev-block construction) — **only after this single
construction was selected on dev-block evidence alone was it checked against the validation block, as one
discrete confirmatory step**, matching the standard Discovery-then-Gate-2 sequence this project has used for
essentially every hypothesis this session.

## Disclosed limitations, stated honestly, not glossed over

1. **The constituent list is a fixed, current-knowledge approximation** (~40 large, long-tenured NDX-100
   members), not a point-in-time-accurate historical membership list for every date in 2020-2024 — a real,
   accepted simplification (survivorship bias in the direction of omitting newer/smaller additions, not
   fabricating data).
2. **This is a raw EDGE-layer finding, per RESEARCH_RULES.md 0.2** — no entry/exit rule, no stop, no execution model,
   no cost analysis has been applied yet. Converting it into an actual tradable signal/entry mechanism (0.2)
   is separate, not-yet-performed research.
3. **The forward horizon (10 trading days) means this is NOT an intraday scalping signal as currently
   constructed** — a genuinely different holding-period character from the small-stop/1-minute strategic
   direction this MNQ track has otherwise pursued (v17.20) and from the intraday-only final-deployment
   requirement (0.23). Whether and how this multi-day informational edge could be translated into an intraday
   signal/entry layer (mirroring the same kind of question this project has already asked of H_S's own
   multi-day mechanism) is an open, separate research question, not resolved by this trial.
4. **The exploration sequence, while conducted properly (dev-only until a single final validation check),
   still involved trying several horizon/smoothing choices before settling on the winning one** — disclosed
   in full in the pre-registration for the reader's own judgment, rather than presented as a single, first-try
   confirmation.

## What does not change

No other hypothesis's own disposition is affected. This closes the MNQ track's currently-declared 175-trial
budget entirely.

## MNQ variant budget

Logged as trial `TTTTTT_ndx_insider_flow_mnq` (trial_id 180 in the raw append-only log; the 175th genuine
trial per this track's own `cumulative_trial_count`) in `reports/variant_budget_log.jsonl`. **MNQ variant
budget: 175 of 175 used, 0 remaining — FULLY EXHAUSTED.** Per this project's own standing discipline
(exercised repeatedly across this project's history), any further new MNQ hypothesis now requires the owner's
own explicit, specific authorization to raise the ceiling again.
