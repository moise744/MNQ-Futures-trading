# Phase 5 — Hypothesis XX Pre-Registration: Wednesday RTH Effect (Raw Price Action)

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_xx_wednesday_rth.py` is run. **This is the last MNQ trial
before the variant budget requires fresh owner authorization to extend further (74/75 used, 1 remaining) — the
owner explicitly chose to spend it rather than hold it, so this candidate was selected deliberately, not as a
placeholder.**

## 1. Motivation and an explicit multiple-testing caution, stated up front

Hypothesis WW (this session) tested whether H_S's own edge concentrates on Monday signal days and, as a
**purely descriptive, explicitly-flagged-as-not-a-finding** byproduct, found Wednesday as the nominally
strongest weekday sub-group in that specific (H_S-conditioned, n=33) sample — deliberately not pursued at the
time, precisely because it was a same-look, post-hoc observation on an already-mined dataset.

**This hypothesis is a genuinely different, cleaner test, not a rescue of that observation**: it tests the
**raw, unconditional Wednesday RTH effect** — mirroring exactly how Hypothesis PP tested "every Monday"
unconditionally (not H_S-conditioned Mondays) — using the same clean pre-market/RTH decomposition methodology
already validated for Monday (Hypotheses RR/UU). If a real Wednesday RTH pattern exists, it should show up here,
on the full unconditional sample, independent of whether it also showed up in WW's own narrower, already-flagged
look. **Honest caveat, stated before any result is seen**: this candidate's *origin* is still a post-hoc
observation (WW), even though its *construction* here is a fresh, independent, unconditional test — the
appropriate epistemic standard is therefore closer to "a promising lead worth one clean test" than "a fully
independent discovery," and any result here — however clean — should not be treated as more confirmed than a
single trial on a single (if novel) construction can support, especially with the budget now fully committed
after this trial and no capacity for an immediate confirmatory follow-up.

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6)

No single, specific literature-sourced mechanism is claimed for Wednesday specifically (unlike Monday's
weekend-information-accumulation story) — this is treated honestly as an empirically-motivated candidate (RESEARCH_RULES.md
0.15's technical/pattern-sourced claims are neither auto-accepted nor auto-rejected) rather than one with its own
independent theoretical grounding. If a real pattern exists, a plausible post-hoc candidate story is
mid-week positioning normalization (Wednesday sitting at the temporal midpoint between the weekend gap and the
next weekend's risk-reduction, potentially the point where the week's initial directional conviction — right or
wrong — gets most actively expressed by institutional flow) — offered as a hypothesis-generation aid only
(RESEARCH_RULES.md §6 category 5, speculation), not asserted as established.

## 3. Construction, fixed in advance — identical methodology to Hypothesis UU, only the weekday changes

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 through 2024-12-31 (dev + validation combined — the
  full already-established, non-holdout MNQ window, maximizing power for this single remaining trial). 2025
  holdout untouched.
- **Trading-day construction**: identical corrected sequence (`build_corrected_trading_date`), reused directly.
- **Signal**: every Wednesday (`.weekday() == 2`), unconditional — no H_S conditioning, no filter.
- **Decomposition** (matching UU exactly): `premarket_component` = RTH-open − day's-own-open;
  `rth_component` = RTH-close − RTH-open; `session_component` = day's-own-close − day's-own-open.

## 4. Statistical test

- `block_bootstrap_mean` on `rth_component` (primary) and `premarket_component` (secondary, descriptive),
  block_size=1, n_bootstrap=5000, seed=0.
- **Materiality floor**: 2.0 MNQ points.
- **Alpha**: 0.05, one-sided positive (matching the direction that would be economically interesting; a
  negative significant result would be reported as wrong-signed/falsified, not reinterpreted).
- **Decision rule, fixed**: SUPPORTED iff RTH-component `p < 0.05` AND mean `> 2.0`. Otherwise NOT SUPPORTED.
  Pre-market component reported descriptively only, exactly as UU treated it.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Identical to the Monday thread — session/calendar-cadence mechanism, natural timeframe of a single RTH session.
No new data source needed.

## 6. Variant budget

MNQ trial 75 of the 75-trial budget — **the last trial before fresh owner authorization is required to extend
further**. Logged via `log_trial()` regardless of outcome. No further MNQ hypothesis trials will be run after
this one without the owner's own explicit direction, per this session's own standing agreement.
