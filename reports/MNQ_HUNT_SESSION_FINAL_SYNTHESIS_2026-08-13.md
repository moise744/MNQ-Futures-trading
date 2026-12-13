# MNQ Hunt — Final Session Synthesis, 2026-08-13

**Purpose**: a single, complete close-out reference for this entire session's MNQ work — spanning the original
CC–WW continuation (`PHASE5_MNQ_HUNT_CONTINUATION_SYNTHESIS_2026-08-13.md` / `_PART2_...md`), the budget raise
to 85, and the final YY–EEE batch. Read this document first for the session's own bottom line; the individual
hypothesis reports and the two prior synthesis documents hold the full statistical detail. Written per the
owner's own explicit choice to hold the final 3 trials in reserve rather than spend them on further-thinning
candidates.

## 1. Headline outcomes — the two things that matter from tonight

### 1a. The Monday-session/RTH effect — this session's one real Discovery-phase finding

Found (PP), confirmed to replicate directionally with growing magnitude on genuinely fresh 2024 data (QQ),
decisively shown to be RTH-session-specific rather than gap-driven (RR), and further shown to live entirely
within regular trading hours rather than the pre-market portion (UU) — the single most operationally important
fact in the whole thread, since it means an intraday-only design (RESEARCH_RULES.md 0.23's own requirement for the
MNQ track's final deployed strategy) isn't leaving value on the table by avoiding overnight exposure, unlike
H_S's own genuine multi-day-hold situation.

Converted into a complete, minimal, non-fitted strategy design (three variants, V1–V3, all frozen before their
own results): unconditional long at the RTH open every Monday, exit at RTH close, **no price stop** — settled by
direct head-to-head testing, not assumed (a tight stop was tried and decisively hurt every metric, including
drawdown). Cost-verified. Capital-sized (worst-historical-trade convention, ≈$52,500–$60,000 for 1 contract).
Descriptive backtest: n=254 trades, 60.2% win rate, **68.3% of months profitable** over 5 years.

Further regime-conditioning work (YY: prior-week trend, CCC: VIX level) found no clean concentration in either
dimension — the effect looks broadly present rather than confined to a specific regime, which is itself
informative (rules out "the pooled effect is secretly one regime's phenomenon"). Follow-through checks (DDD:
Monday→Tuesday, EEE: Friday→Monday) suggest the effect is freshly generated at the week's open, not carried
over from adjacent sessions.

**What remains true and unresolved, stated with the same honesty as every report in this thread**: no single
step in this chain is independently significant at α=0.05 on data not already touched by an earlier step. This
is Discovery-phase research of record — real, well-characterized, cost-viable, and demonstrably convertible into
a coherent trading rule — but not yet a validated Category B/C edge. It has **not** been added to `strategies/`
(that folder is reserved for research-validated edges per its own README). Full reference:
`MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`.

### 1b. H_S's naive-stop correction — the most consequential documentation fix of the session

Regenerating H_S's own monthly-performance data on the already-corrected (n=141) signal construction revealed
the naive-stop design is **net negative overall** (−$939.50 total, 15.6% win rate, a 22-trade losing streak) —
not merely the weaker of two viable designs, an actual money-loser, contrary to how every prior version of
`STRATEGY_DETAILS.md` described it. Corrected in place, including a runtime on-chart warning in the live Pine
Script itself, not just updated documentation. The ATR stop remains H_S's sole viable design, itself reduced
from previously-reported figures and requiring more capital (≈$60,000, was ≈$50,000) than previously stated.
Full reference: `HYPOTHESIS_S_CONSOLIDATED_STATUS.md`'s critical-update banner.

## 2. Full trial roster, this session (CC through EEE)

| Phase | Hypotheses | Count | Real findings |
|---|---|---|---|
| Original continuation | CC–WW | ~23 | Monday-RTH effect (PP/QQ/RR/UU); MBO passive-exit closed (MM); everything else null or dissolved under extension (GG→HH, DD→II) |
| Post-raise batch | XX–EEE | 10 | Wednesday RTH null (XX, validates not chasing WW's aside); Monday regime-conditioning (YY/CCC, no clean concentration); rates-channel family closed (ZZ, completing curve-slope/10yr-real-yield/2yr-nominal); post-closure test underpowered (AAA); RTH-decomposition doesn't generalize to turn-of-month (BBB); day-pair follow-through (DDD borderline, EEE clean null) |

**Roughly 33 MNQ hypotheses tested this single session**, on top of the 56¹ already closed before it — this
project's own full MNQ history now stands at approximately 89 tested candidates. Zero new independently-
validated edges; one strong, well-characterized, not-yet-independently-confirmed Discovery-phase finding
(Monday-RTH); one existing validated finding (H_S) materially corrected for accuracy.

## 3. Why the well ran dry, stated plainly (not a failure, an expected outcome)

By the end of this session, candidate ideas were increasingly: (a) further slices of the same Monday-RTH sample
(degree-of-freedom-limited, per RESEARCH_RULES.md 0.19), (b) already-closed territory rediscovered (round-number levels
were found to already have 15+ report files from the archived MBO era before a trial was spent on them), or (c)
genuinely novel but mechanistically weaker than what had already been tried. This is not a process failure —
it is the expected, honestly-reported end-state of intensively mining a single, already-heavily-researched
instrument, and is the same conclusion that motivated this project's own extension to XAU/USD back at v17.0.

## 4. Budget status and what's preserved

**MNQ**: 82 of the raised 85-trial budget used, **3 held in reserve** per the owner's own explicit choice — not
spent on further-thinning candidates, preserved for a future session with fresh data (2025+ arriving over time)
or a genuinely new angle. **XAU/USD**: 40 of 50 used, 10 remaining, untouched since the owner's own mid-session
redirect back to MNQ — still the track with the most remaining headroom if hunting resumes before new MNQ data
does.

## 5. Recommended next actions, in priority order, for whenever this is picked back up

1. **Independent confirmation of the Monday-RTH effect** — the actual bottleneck. Requires either new data
   (time passing, 2025 becoming a legitimate non-holdout period eventually) or the 2025 one-shot holdout itself,
   reserved for exactly this kind of decision once the owner judges the evidence sufficient to spend it.
2. **Signal/entry refinement for Monday-RTH**, if pursued further — e.g., does a same-day confirmation filter
   improve on the unconditional entry, tested head-to-head per RESEARCH_RULES.md 0.2's own discipline, not assumed.
3. **H_S's own intraday-translation question remains open** (RESEARCH_RULES.md 0.23) — KK/LL already showed the direct
   same-day translation fails; whether any translation exists remains genuinely unresolved.
4. **XAU/USD** has the most immediately available fresh budget (10 of 50) if hunting resumes before new MNQ
   data or ideas materialize.

## 6. Documents this session added or materially corrected

New: `MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`, `MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md`,
`MONDAY_RTH_STRATEGY_FROZEN_DESIGN.md` (V1/V2/V3) and their results, `monday_rth_effect_informal_check.pine`,
this document. Materially corrected: `HYPOTHESIS_S_CONSOLIDATED_STATUS.md`, `STRATEGY_DETAILS.md`,
`hypothesis_s_value_area_breakdown_reversion.pine`, `monthly_performance.csv`. RESEARCH_RULES.md itself: v17.5 → v17.6
(budget raise + synchronized record of both headline findings).
