> **⚠ SUPERSEDED, same day**: this report's own figures use the `pine_fixed` (blanket `nyHour>=16`) exit
> convention. A further refinement, `pine_precise`, was found shortly after — see `reports/
> PHASE10_MONDAY_RTH_PRECISE_EXIT_REFINEMENT.md` §3 for the currently authoritative, slightly cleaner
> re-derivation of this same characterization (excluding the 29 holiday trades restores DSR to 0.9382/PSR to
> 0.9965, both essentially matching the original pre-fix figures, and CPCV to an exact 96.4% match). The core
> qualitative finding here (mean/win-rate driven, not tail-shape driven; excluding the trades restores the
> original figures; this does NOT license live exclusion) is unchanged and reconfirmed, not overturned.

# MNQ — Phase 10 — Monday-RTH Effect: Characterizing the 29 Holiday-Monday Trades (and a Correction to the Prior Report)

**Date:** 2026-08-23
**Status:** Budget-free Stage 2/Phase 10 diagnostic work on an already-validated mechanism — not a new Stage 1
hypothesis, not logged against the (already exhausted) MNQ variant budget.

---

## 1. Purpose

`reports/PHASE10_MONDAY_RTH_CORRECTED_FULL_VALIDATION.md` found that fixing the deployment-blocking
stuck-position bug (v17.304) left thread-level DSR and CPCV *weaker*, not stronger, despite the corrected
sample's own higher mean P&L, and offered a **plausible, explicitly unproven** explanation — that the 29
recovered holiday-Monday trades carry different, less favorable statistical properties than the rest. This
report directly tests that explanation rather than leaving it as speculation, using
`scripts/monday_rth_holiday_trade_characterization.py`.

## 2. A correction to the prior report, found in the course of this check

The prior report's own stated evidence for its explanation — "skew −0.35, excess kurtosis +2.70" — was, on
direct re-check, a **misattribution**: those are the **full 309-trade corrected sample's** own skew/kurtosis
figures (correctly reported as such in the original validation script's PSR output), not the 29-trade holiday
subset's own. This report corrects that error rather than letting it stand. The actual per-group figures:

| Group | n | Win% | Mean | Std | Skew | Excess kurtosis | Min | Max |
|---|---|---|---|---|---|---|---|---|
| **Holiday Mondays (recovered)** | 29 | 51.7% | **−4.888pt** | 136.67 | +0.115 | +0.415 | −327.75 | +329.25 |
| Normal Mondays | 280 | 59.3% | +25.448pt | 147.86 | −0.392 | +2.836 | −536.25 | +677.75 |
| Full corrected sample | 309 | 58.6% | +22.601pt | 146.90 | −0.345 | +2.633 | −536.25 | +677.75 |

The holiday subset, in isolation, is actually **less** skewed and **less** fat-tailed than normal Mondays — the
fat-left-tail/high-kurtosis character of the full corrected sample is a property of the (much larger) normal-
Monday population, not something the holiday trades specifically add. The genuine, confirmed distinguishing
property of the holiday trades is their **mean and win rate**, not their tail shape.

## 3. The confirmed, quantified difference

- **Mean(holiday) − Mean(normal) = −30.34pt.** Bootstrap two-sided test (5,000 resamples): **p=0.2528** — a
  real-looking gap, but **not itself statistically significant** at n=29 (a small sample; individually
  expected given this project's own repeated observation that thin subsets are underpowered).
- **Win-rate gap: −7.6 percentage points** (51.7% vs. 59.3%).
- Full per-trade breakdown of all 29 holiday-Monday dates and outcomes is in
  `scripts/monday_rth_holiday_trade_characterization.py`'s own printed output (16 wins, 13 losses; outcomes
  range from −327.75pt on 2025-02-24 to +329.25pt on 2022-01-24 — genuinely mixed, not uniformly bad).

## 4. Decisive confirmation: excluding the holiday trades restores the original DSR/CPCV figures

Recomputing PSR/thread-level-DSR/CPCV on the corrected 280 *normal*-Monday trades only (same fixed fill-timing
convention throughout, so this isolates the holiday-subset's own effect cleanly, not a fill-timing artifact):

| Scope | n | PSR | Thread-level DSR | CPCV: fraction paths mean>0 |
|---|---|---|---|---|
| Original (documented, pre-fix construction) | 280 | 0.9970 | 0.9378 | 96.4% |
| **Corrected (fixed), all 309 trades** | 309 | 0.9955 | **0.9156** | **92.9%** |
| **Corrected (fixed), holiday trades EXCLUDED** | 280 | 0.9971 | **0.9440** | **96.4%** |

**Excluding the 29 holiday trades does not merely restore the original figures — DSR (0.9440) and PSR (0.9971)
both come back slightly *above* the original pre-fix numbers, and CPCV's fraction-positive matches exactly
(96.4%).** This directly, quantitatively confirms the holiday-Monday subset is the specific driver of the
DSR/CPCV weakening documented in the prior report — not some other artifact of the fill-timing fix itself, and
not a diffuse effect spread evenly across the whole corrected sample.

## 5. What this does — and explicitly does NOT — license

**This is a genuine, confirmed, useful characterization finding.** It closes the "why did DSR get worse"
question with real evidence rather than leaving the prior report's speculation unchecked, and corrects a real
misattribution error along the way (§2).

**What it explicitly does not do**: license adopting an "exclude holiday Mondays" rule for the deployed
strategy. Two disciplined reasons, stated directly per RESEARCH_RULES.md 0.7:

1. **The mean difference is not itself statistically significant** (p=0.2528, n=29) — a real-looking gap at
   this sample size is exactly the kind of thing that can be genuine noise, not a stable property.
2. **Proposing and adopting a subset-exclusion rule *after* seeing that the subset looks worse** is precisely
   the post-hoc curve-fitting pattern this project's own standards exist to prevent — a materially different
   epistemic act from *discovering why an already-implemented, mechanism-motivated fix changed a metric*, which
   is what this report does. Excluding holiday Mondays from the live strategy is a **distinct, new hypothesis**
   that would need its own independent, forward-looking pre-registration and, ideally, a mechanistic
   justification beyond "it scored worse in this specific sample" (e.g., a stated reason why halted/thin
   holiday-session liquidity should structurally produce worse Monday-RTH outcomes, not just an empirical
   observation that it happened to).

**Named as a legitimate, distinct future step, not performed here**: a properly pre-registered test of whether
holiday Mondays are a genuinely different, worse population for this specific mechanism (ideally with an
independently-motivated causal story for *why*, before looking at the outcome data) — ONLY if the owner or a
future session judges this worth pursuing given the small sample size involved.

## 6. What was and was not changed

**Corrected**: the skew/kurtosis misattribution in `PHASE10_MONDAY_RTH_CORRECTED_FULL_VALIDATION.md` §4,
`STRATEGY_DETAILS.md` §3d, the deployed `.pine` script's own header comment, and both memory files — all
updated to cite this report's own correctly-attributed figures instead.

**Not changed**: the Monday-RTH strategy's own actual rules (§2 of `STRATEGY_DETAILS.md`) — no holiday-Monday
exclusion has been implemented; the strategy continues to trade every Monday unconditionally, exactly as
already validated. No hypothesis reopened (RESEARCH_RULES.md 0.7/0.22); nothing here changes any prior finding's
frozen disposition, only its own supporting explanation.
