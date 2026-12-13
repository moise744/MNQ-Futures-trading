# Phase 5 — Hypothesis JJ Results: FOMC Minutes Sentiment → 14:00–14:30 ET Reaction — FALSIFIED

**Result: NOT SUPPORTED — a clean null**, similar in shape to Hypothesis FF's (roll-pressure reversal), not the
"correctly-signed-but-underpowered" pattern of CC/DD/EE/GG. Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_JJ_PREREGISTRATION.md` — the lexicon (identical to EE's, reused verbatim) and window
were never altered after seeing output. Full console output and script:
`scripts/phase5_hypothesis_jj_fomc_minutes_sentiment.py`. Data: `data/external_macro/fomc_minutes_2020_2023.jsonl`
(32 verbatim minutes documents, average 8,865 words, fetched via direct `curl`; one genuine release-date error
caught and corrected via cross-check against the Fed's own official calendar before this test ran).

## 1. What was tested

31 FOMC minutes releases with a valid 14:00–14:30 ET MNQ reaction (32 fetched; the December 2023 meeting's
minutes released 2024-01-03 fell outside the 2020-2023 development block and was correctly excluded). Primary
test: does `sign(-minutes_sentiment) × reaction` average significantly positive?

## 2. Result

n=31, mean **+3.19 pts**, p=**0.7748**, 95% CI **[−16.43, +22.58]** — a narrow, unremarkable interval centered
near zero. Materially clears the 2.0pt floor only barely, and not significantly.

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.7748 ≥ 0.05).

## 3. Interpretation

**A genuine face-validity check, worth noting even though not part of the frozen decision rule**: minutes
sentiment scores track real Fed history sensibly, exactly as EE's statement-based scores did — consistently
negative (dovish-leaning) through 2020-2021, flipping positive starting with the 2022-04-06 minutes release
(covering the March 2022 meeting, the actual start of the hiking cycle) and staying mixed-to-positive through
2023. The lexicon is measuring something real about the documents' own language; the 14:00-14:30 ET reaction
window simply does not show a detectable directional relationship to it.

**Why this, unlike EE, comes back a genuinely clean (not just underpowered) null**: minutes releases are not
followed by a press conference, so the disclosed rationale for reusing EE's 30-minute window (§2 of the
pre-registration) was explicitly weaker than EE's own mechanism-derived boundary — this may itself partly
explain the flatter result, an honest limitation of this specific test's own window choice, not necessarily
proof the underlying minutes-content-matters idea is false at every possible horizon.

## 4. Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** Not queued for a different reaction window without
independent new justification (0.21) — a materially different, freshly-motivated horizon (e.g., end-of-day
rather than 30 minutes, given no press-conference boundary exists to justify the shorter window as tightly as
it did for EE) would be a new, separately-pre-registered variant, not a post-hoc rescue of this one.

## 5. Variant budget

Trial logged: `hypothesis_id="H_JJ_fomc_minutes_sentiment"`, trial_id 64, phase 5. Genuine MNQ trial count now
**61 of 75, 14 remaining.**
