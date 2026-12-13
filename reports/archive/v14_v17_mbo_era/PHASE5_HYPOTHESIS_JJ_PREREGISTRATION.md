# Phase 5 — Hypothesis JJ: Mechanism Development + Pre-Registration
## FOMC Minutes Sentiment → 14:00–14:30 ET Reaction

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any minutes text has been
fetched.** Eighth new MNQ hypothesis under the v17.4-raised 75-trial budget. Reuses Hypothesis EE's own frozen
lexicon and event-window methodology (`PHASE5_HYPOTHESIS_EE_PREREGISTRATION.md`), applied to a **different
primary-source document, on a different set of dates** — not a re-run of EE.

## 0. Why this is a new, genuinely distinct hypothesis, not a re-test of EE

FOMC **minutes** are released three weeks after each meeting (a Wednesday, 14:00 ET, per the Federal Reserve's
own standing publication schedule) and contain substantially more detail than the brief post-meeting
**statement** EE tested — individual participants' own economic assessments, staff forecasts, and the specific
substance of internal debate/dissent, none of which appears in the terse statement. This is genuinely new
information arriving on a genuinely different calendar (32 minutes-release dates, none overlapping with the 31
statement dates EE tested), not a second look at the same event. The mechanism (net-hawkish/dovish language
predicting the release-window reaction) is the same causal story as EE's, applied to a different document —
exactly analogous to how this continuation already tested the same underlying "cross-asset co-movement" idea
across different baskets (DD/II) or the same "earnings reaction" idea across different constituents (GG/HH),
each counted as its own distinct trial per RESEARCH_RULES.md 0.19.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Identical structure to EE §1: minutes reveal genuinely new, more granular policy-stance information beyond what
the statement alone conveyed three weeks earlier. A net-hawkish minutes document should produce a negative MNQ
reaction in the release window; net-dovish, positive. **Named loser**: participants who treat the statement
alone as the complete policy signal and do not update on the minutes' own additional, more detailed content.

## 2. Timeframe justification (RESEARCH_RULES.md 0.16) and one explicit, disclosed deviation from EE

**Signal timeframe**: the minutes' own fixed release time, 14:00 ET. **Target/reaction window**: **14:00–14:30
ET, identical to EE's own window** — disclosed explicitly as a deliberate choice for direct comparability with
EE (this project's own already-validated FOMC-document-reaction convention), **not** because a press conference
follows minutes releases the way one follows statement releases (it does not — there is no equivalent
structural boundary event at 14:30 ET on a minutes day). This is the one point where this hypothesis reuses an
existing window rather than deriving a fresh one from first principles; stated openly rather than implied to
be as tightly mechanism-derived as EE's own statement-to-press-conference boundary was.

## 3. Construction (frozen)

- **Corpus**: full verbatim text of every FOMC minutes release, 2020-01-01 through 2023-12-31 (~32 releases,
  matching the meeting count), fetched fresh via `curl` against federalreserve.gov (same primary-source,
  verbatim-text-preserving method already used for EE's statements).
- **Sentiment score**: **identical frozen lexicon to EE** (13 hawkish terms, 13 dovish terms, net score
  normalized by document word count) — reused verbatim, not re-tuned for minutes' longer document length (the
  word-count normalization already handles length differences).
- **Reaction target**: MNQ's 14:00–14:30 ET close-to-close move on each minutes-release date, using the
  now-canonical corrected trading-day construction.
- **Direction-aligned test statistic**: `aligned = sign(-sentiment) × reaction`, identical to EE.
- **Materiality floor**: 2.0 MNQ points. **Alpha**: 0.05. **Significance test**: `block_bootstrap_mean`,
  block_size=1, n_bootstrap=5000, seed=0.

## 4. Decision rule (frozen)

**SUPPORTED** if `p < 0.05` AND `point_estimate > 0` AND `point_estimate > 2.0`. **NOT SUPPORTED** otherwise.

## 5. Variant budget

Eighth trial under the v17.4-raised 75-trial ceiling (60/75 used before this trial, 15 remaining). Logged as
`hypothesis_id="H_JJ_fomc_minutes_sentiment"`, phase 5, once results are computed.
