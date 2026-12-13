# Phase 5 Pre-Registration — Hypothesis LLLLLL

**CBOE SKEW index day-over-day change predicts next-day MNQ direction — a genuinely new data source and informational channel (tail-hedging demand, not overall implied-volatility level), resolving a candidate flagged three weeks ago as awaiting a decision that was never made.**

Pre-registered 2026-08-28, before the validation block is examined. Gate 1's dev-block figure below was already
observed during budget-free Discovery-phase evidence-gathering (`scripts/skew_index_mnq_directional_evidence_
gathering.py`), explicitly permitted under RESEARCH_RULES.md 0.20 — every rule and threshold below is frozen before the
validation block (2024) is touched by this hypothesis for the first time.

## 1. Mechanism and named loser (RESEARCH_RULES.md 0.6)

CBOE SKEW measures the relative price of far out-of-the-money puts versus calls — the options market's own
priced demand for tail/crash protection, independent of the general implied-volatility level (VIX). Sourced
from `reports/GENUINELY_NEW_MECHANISM_FAMILIES_2026-08-07.md` (Candidate 2), a document that itself cites real
peer-reviewed literature (ScienceDirect: "Skew Index: Descriptive analysis, predictive power, and short-term
forecast"; "The SKEW index: Extracting what has been left") establishing SKEW's own genuine informational
content, distinct from VIX's own already-tested-and-falsified directional signal (a different channel: overall
expected movement vs. specifically-priced tail-hedging demand).

**Disclosed honestly, per RESEARCH_RULES.md 0.20's explicit allowance for Discovery to inform construction**: the
originating literature's own typical framing associates elevated SKEW with an increased probability of a
future *downturn* — a negative relationship. Discovery-phase testing on MNQ's own dev-block data found the
empirical relationship runs the *other* way: a rising SKEW (increasing tail-hedging demand) is followed by a
*positive* next-day MNQ return. A plausible, undecided explanation is offered, not asserted as established:
a sharp rise in priced tail-hedging demand may itself often coincide with, or immediately follow, an
already-realized bout of selling pressure (SKEW mechanically also responds to recent realized volatility and
put-buying flow after a decline has already occurred) — making a rising SKEW reading, on the specific
day-over-day timescale tested here, more a *coincident/lagging* marker of a local capitulation-adjacent
event than a *leading* signal of a downturn still to come, consistent with (though not proof of) the general
"fear-extreme-precedes-a-bounce" family of mechanisms already explored in this project (VIX-spike reversion,
AAII sentiment, credit-spread proxies, Google Trends fear-search — all previously closed NOT SUPPORTED, but
each using a threshold/extreme-percentile construction, not a plain unconditional day-over-day change
correlation, which is what this hypothesis tests). Named loser: a trader who reflexively de-risks or shorts
in response to a fresh spike in priced tail-hedging demand, fighting a next-day bounce this mechanism argues
is the more likely near-term outcome once that specific day's own repricing has already occurred.

## 2. Novelty check (RESEARCH_RULES.md 0.22) — CORRECTED after this pre-registration was first written

**This section originally, incorrectly, claimed "zero hits" for SKEW anywhere in this project's prior
hypothesis history — that claim was false, and was made without actually running the search it described.**
Caught and corrected the same day, before formal escalation was reconsidered, once a broader review of this
project's own dormant-candidate documents surfaced the omission. Disclosed here in full rather than quietly
fixed, per this project's own standing "verify novelty via full report search, not just a config summary"
discipline (already a recorded lesson from two earlier incidents in this project's history).

**What was actually already done with CBOE SKEW, found on proper re-search**: (1) `reports/SKEW_REGIME_
EVIDENCE_GATHERING.md` (2026-08-07, Discovery-phase only, no trial spent) tested SKEW's own trailing 252-day
**percentile rank** (a level/regime classification) against MNQ's forward return at **5/20/60-day** horizons
— found wrong-signed and pooled-significant, but unstable/reversing across individual years (a Simpson's-
paradox-shaped aggregation artifact) — closed without escalation. (2) **Hypothesis YYYY** (formally
pre-registered and tested, 2026-08-23, CLOSED NOT SUPPORTED) tested SKEW's own raw **level** (z-scored)
against MNQ's forward **RTH range** (a magnitude/volatility question, mirroring VIX's own already-SUPPORTED
level-predicts-range framing) — found wrong-signed and significant (`reports/PHASE5_HYPOTHESIS_YYYY_RESULTS.md`).

**Why LLLLLL is still a genuinely distinct hypothesis, not a duplicate or an undisclosed reopening**, checked
carefully against both: LLLLLL's own predictor is SKEW's **day-over-day change** (a first-difference), not a
level or a percentile-rank regime — the same kind of level-vs-flow distinction this project already treats as
producing independently testable claims elsewhere (e.g., CFTC positioning LEVEL vs. FLOW/CHANGE on the FX
track). LLLLLL's own target is MNQ's **next-day (1-day) return direction**, not a 5/20/60-day horizon (the
Discovery-only check) or forward RANGE (YYYY) — a different outcome variable at a materially shorter horizon
than either prior test. **Directly consistent, not contradictory**: this hypothesis's own Discovery pass
independently checked a level/percentile-rank version of SKEW (`skew_pct_rank`, a trailing 60-day percentile)
against the same next-day-return target and found nothing (r=+0.0124, p=0.71, reported in §5 below) — broadly
compatible with the already-closed finding that SKEW's own *level* is an unstable/uninformative predictor,
while the *change* transform tested here shows something the level-based versions did not. Also distinct from
every fear-extreme/threshold-based reversion candidate already closed this project (III, the HYG/IEF
credit-spread proxy, AAII/MMM, Google Trends/NNN — all conditioned on an extreme percentile or threshold; this
hypothesis is a plain, unconditional correlation with no threshold). The data file itself (`data/skew/skew_
daily_2020_2025.csv`) was fetched on 2026-08-07 and had already been used for both prior SKEW checks above —
not a fresh acquisition, contrary to what this section originally implied.

## 3. Construction — frozen, unchanged from the Discovery-phase script

- **Predictor**: `skew_change[d]` = CBOE SKEW's own daily close on day `d` minus its own close on the prior
  trading day (a plain day-over-day change, no percentile transform, no threshold).
- **Target**: `next_move[d]` = MNQ's own next trading day's RTH open-to-close return.
- **Predicted sign**: **positive** (rising SKEW → higher next-day MNQ return), per the Discovery-phase finding
  disclosed honestly in §1 above — not the originating literature's own typical framing, an empirically-
  informed, disclosed departure from it.
- Both series merged on calendar date; only days with a valid pairing for both series are included.

## 4. Decision gates — frozen before Gate 3 is examined

**Gate 1 (dev block, 2020–2023, already observed during Discovery per RESEARCH_RULES.md 0.20)**: Pearson correlation
between `skew_change` and `next_move` must be correctly signed (positive) and clear p<0.05.
- Already observed: r=+0.0705, p=0.0330, n=916. **PASSES.**

**Gate 2 (dev block, economic materiality)**: restricting to the top tercile of `|skew_change|` (the subset
where the signal is strongest), the mean of the aligned move (`sign(skew_change) × next_move`) must clear this
project's own standard 2.0-point materiality floor and be independently significant (one-sample t-test,
p<0.05) in the predicted (positive/aligned) direction. Computed fresh, not yet examined as of this
pre-registration.

**Gate 3 (validation block, 2024, genuinely blind as of this pre-registration)**: on the frozen construction
above, the Pearson correlation between `skew_change` and `next_move` must be correctly signed (positive) AND
clear p<0.05, independently of the dev-block result.

**Overall disposition**: SUPPORTED only if all three gates pass. Per RESEARCH_RULES.md 0.7, no threshold or
transformation will be adjusted after this pre-registration is written, regardless of the Gate 2/Gate 3
outcome.

## 5. Disclosed context, stated honestly in advance

The Discovery-phase year-by-year breakdown (already observed, per 0.20) shows genuine consistency, a
materially more encouraging pattern than most candidates evaluated this week: all 4 dev years are correctly
signed (2020 r=+0.0325, 2021 r=+0.0702, 2022 r=+0.0844, 2023 r=+0.0974) with a mild *strengthening* trend
across the sample, not the "strong-early-then-decaying-to-a-reversal" pattern that disqualified several other
candidates this week (e.g., the afternoon-move/next-day-reversal candidate). No individual year independently
clears significance (all p>0.13), consistent with a real-but-modest effect requiring the full pooled sample
for power, not evidence of instability. A separate, alternative predictor (SKEW's own trailing 60-day
percentile rank, testing whether an *elevated regime*, not a fresh change, carries information) was also
checked during Discovery and showed nothing (r=+0.0124, p=0.71; a top-vs-bottom-decile comparison also showed
no difference, p=0.92) — this alternative is explicitly NOT used as the predictor for this hypothesis, and is
disclosed here for completeness, not adopted as a fallback if `skew_change` fails.

## 6. Data and script

`scripts/phase5_hypothesis_llllll_skew_change_mnq_direction.py`, reusing `load_daily_skew()` and
`build_panel()` unchanged from the Discovery-phase script (`scripts/skew_index_mnq_directional_evidence_
gathering.py`), which already carries a passing sanity check against the SKEW data file's own plausible value
range, duplicate-date check, and row-count check. Trial to be logged as
`H_LLLLLL_skew_change_mnq_direction` in `reports/variant_budget_log.jsonl`. MNQ variant budget before this
trial: 166 of 175 used, 9 remaining.
