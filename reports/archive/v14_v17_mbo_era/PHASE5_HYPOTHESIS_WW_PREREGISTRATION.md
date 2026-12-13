# Phase 5 — Hypothesis WW Pre-Registration: Does H_S's Own Edge Concentrate on Monday Signal Days?

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_ww_hs_monday_interaction.py` is run.

## 1. Motivation and an explicit multiple-testing caution, stated up front

This session independently found two things on the same MNQ 2020–2023 corpus: (1) H_S's own validated (if
marginal — corrected p=0.0560) Value-Area-breakdown reversion signal, and (2) a real, RTH-session-specific
Monday effect (Hypotheses PP→QQ→RR→UU). This hypothesis asks whether they interact: **does H_S's own edge
concentrate on signal days that happen to fall on a Monday** (the one weekday this session found to carry an
independent positive RTH bias)?

**Honest disclosure before proceeding**: both patterns were discovered on the same underlying data this same
session. Testing their interaction carries a real risk of appearing to confirm a connection that is really just
two independently-mined patterns coincidentally overlapping — this is explicitly NOT a fresh, independently-
motivated mechanism in the way most of this session's other hypotheses were, and any result here should be read
with that caveat, not treated as independent confirmation of either underlying pattern. It is tested anyway
because it is operationally useful for Stage 2 strategy refinement regardless of its Discovery-phase-only status
(0.20) — if H_S's edge is stronger on Mondays, that is worth knowing when eventually designing entry rules, even
without being elevated to a validated finding.

## 2. Construction, fixed in advance

- **Sample**: H_S's own fully-corrected 141-event sample, reused directly and exactly from
  `scripts/phase8_hypothesis_s_full_correction_retest.py` (`eff_sample`, `MIN_GAP`-filtered non-overlapping
  bets, `fwd_ret_5d` target) — no re-derivation, no parameter changes.
- **Split**: each event's `date_only` weekday — Monday (`.weekday() == 0`) vs. all other weekdays.

## 3. Statistical test

- `block_bootstrap_mean` on `fwd_ret_5d` within each group (Monday-signal-day events vs. non-Monday), block_size=1,
  n_bootstrap=2000, seed=0.
- **Materiality floor**: 2.0 MNQ points (session standard; H_S's own target has historically used the same
  floor).
- **Decision rule, fixed**: does the Monday-signal-day group show a mean **materially and significantly larger**
  than the non-Monday group (both individually assessed, plus the raw difference reported descriptively — this
  is a regime-conditioning/concentration check, following this session's own H35-on-H27-style precedent from the
  XAU/USD track, not a fresh two-sided test)? Three possible findings, stated in advance: (a) genuine
  concentration (Monday group significant and materially larger than non-Monday); (b) no meaningful
  concentration; (c) Monday group is smaller/negative (interaction runs the opposite direction).

## 4. Variant budget

MNQ trial 74 of the 75-trial budget (2 remaining before this trial; 1 after). This is very likely the last MNQ
trial this session — logged via `log_trial()` regardless of outcome.
