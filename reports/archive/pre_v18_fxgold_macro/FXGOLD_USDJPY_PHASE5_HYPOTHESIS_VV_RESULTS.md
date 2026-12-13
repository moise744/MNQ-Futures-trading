# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis VV Results: NOT SUPPORTED — Gate 1 Decisive, Gate 2 a Genuine Power Limitation, Not a Contradiction

**Frozen pre-registration**: `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_VV_PREREGISTRATION.md`. Nothing in this
construction was adjusted after seeing the validation-block result (RESEARCH_RULES.md 0.7/0.20). Gate 1's own result
had already been examined during Discovery (explicitly disclosed in the pre-registration, per 0.20's own
allowance); Gate 2 was genuinely blind until this run.

## Result

`scripts/phase5_hypothesis_fxgold_usdjpy_vv_extreme_move_vix_regime_reversal.py`. Trial 48, `FXGOLD_USDJPY_VV_
extreme_move_vix_regime_reversal`.

| Gate | Block | n | r | p | Outcome |
|---|---|---|---|---|---|
| 1 | Dev (2008-2021), high-VIX extreme-move days | 34 | −0.4809 | **0.0012** | correctly signed, **decisive** — **PASS** |
| 2 | Validation (2022-2024), same conditions | **4** | — | — | too few observations — **FAIL** |

**Overall: NOT SUPPORTED**, per the frozen two-gate rule.

## Interpretation — a genuine power limitation, not a contradicting result

This is a materially different failure shape from every other USD/JPY hypothesis this stretch. Gate 1 is not
merely a near-miss — using the project's own standard `block_bootstrap_correlation` tool (which properly
accounts for autocorrelation, unlike the naive Pearson test used during Discovery screening), the dev-block
effect is *stronger* than the Discovery-phase preview suggested (p=0.0012 vs. the naive p=0.0040), with a
substantively large effect size (r=−0.48, CI=[−0.71,−0.21] entirely negative) on 34 well-identified events.

**Gate 2 did not fail because the effect reversed or weakened — it failed because the joint condition (an
extreme single-day USD/JPY move AND a same-day-or-prior VIX close at/above the dev-block median) occurred on
only 4 days across the entire 2022-2024 validation window.** This is too few to test meaningfully by any
standard, and is itself a genuinely informative fact about the 2022-2024 regime: this project's own
already-established regime-characterization work (`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`)
found 2022-2024 to be an unusually strong-trending, high-volatility period **for USD/JPY specifically** (driven
by BoJ-divergence/yen-carry dynamics) — but this did NOT coincide with elevated broad-market VIX to the same
degree; 2023-2024 in particular was a comparatively calm period for US equity-index volatility even as USD/JPY
itself saw sizable, sometimes intervention-driven single-day moves. In other words, **USD/JPY's own recent
"extreme move" days have increasingly been driven by pair-specific dynamics (BoJ policy, intervention) rather
than broad cross-asset risk-off episodes** — the exact opposite of what a high-VIX-conditioned regime filter
is built to capture. This is a plausible, disclosed, not-independently-verified explanation, not a proven fact.

## Answering the owner's own question directly

**"Can a validated volatility regime tell us when an independent directional mechanism becomes tradable?"**
For this specific pairing (Hypothesis L's own extreme-move reversal, VIX regime) — **the development-block
evidence says yes, decisively, but the currently available data cannot confirm it out-of-sample**, because the
joint condition has become too rare in the most recent regime to test. This is an honest "not yet resolved,"
not a "no." A genuinely fresh, differently-designed follow-up (e.g., a looser VIX threshold to recover more
validation-block observations, or testing the same interaction on EUR/USD or GBP/USD where the regime dynamics
differ) is named as a legitimate future candidate — **not pursued in this same trial** (RESEARCH_RULES.md 0.7's
discipline against adjusting a threshold after seeing it produces too few observations).

## Disposition

NOT SUPPORTED, per the frozen decision rule, stated plainly despite Gate 1's own strength. Does not reopen
Hypothesis L's own frozen disposition (RESEARCH_RULES.md 0.22 — a regime-conditioned variant, not a re-test).

**USD/JPY variant budget: 48 of 50 used, 2 remaining — the second-to-last trial. Reserve the final trial for a
genuinely well-motivated candidate, not a reflexive spend.**

## Addendum (2026-09-01) — budget-free diagnostic directly testing the speculative explanation above; a genuine, honest correction, not a confirmation

`scripts/usdjpy_vv_intervention_crosscheck_evidence_gathering.py`. The explanation offered above (extreme moves
increasingly trace to pair-specific BoJ/intervention dynamics, not broad VIX-correlated risk-off) was
speculative and *not proven* when originally written. It has now been checked directly against real, primary
intervention data: **FRED's own `JPINTDUSDJPY` series** (Japan Intervention: Japanese Bank purchases of USD
against JPY, daily, 1991-04-01 → present, sourced from Japan's Ministry of Finance's own official operations —
a genuinely obscure, never-before-used-on-this-project primary source, freely downloadable via FRED's own
standard CSV endpoint). Confirmed via direct inspection: only 361 non-zero (genuine intervention) days exist in
the entire 35-year history, and only 15 fall within this track's own 2008-2024 dev+validation window — far too
thin for any standalone formal hypothesis (matching this project's own already-documented Treasury-auction-data
power-limitation precedent), but exactly sized to cross-check an already-disclosed explanation.

**Result — the speculation does NOT hold up as cleanly as originally offered:**
- **Dev block (2008-2021)**: of 44 extreme-move days, only 4 (9.1%) fall within ±2 days of a confirmed MoF
  intervention (all four are the well-known 2010-2011 episodes) — and **all four of those were themselves in
  the HIGH-VIX regime**, not decoupled from broad market stress. The 2010-2011 interventions occurred *during*
  genuine global risk-off periods (the European debt crisis), not as isolated pair-specific events.
- **Validation block (2022-2024)**: of only 7 extreme-move days total, just 1 (14.3%) is intervention-linked
  (2024-07-11/12) — and that single intervention-linked day was in the **LOW-VIX regime** (VIX=12.9), meaning
  it fell **outside** VV's own high-VIX-conditioned test population entirely. The 4 extreme-move days that
  *did* qualify for VV's own high-VIX subset in validation were NOT confirmed intervention days at all —
  whatever drove them (macro data surprises, BoJ policy commentary short of outright intervention, or other
  causes) remains unidentified by this check.

**Honest, corrected interpretation**: the disclosed "pair-specific intervention" explanation for why VV's own
high-VIX extreme-move population thinned out so severely in 2022-2024 is **not well-supported by the primary
intervention data actually checked** — the one confirmed 2024 intervention fell in the opposite (low-VIX)
regime from what the explanation implied, and the dev-block's own intervention episodes were themselves
high-VIX events, undercutting the "intervention = decoupled from broad risk" framing at both ends. The genuine
cause of VV's own validation-block thinness remains **unresolved**, not merely "explained by intervention
dynamics" as originally speculated — this correction is recorded plainly rather than left standing uncorrected.

**Not escalated to a formal trial** (RESEARCH_RULES.md 0.7/0.21): a direct "extreme move × intervention-proximity"
construction (using confirmed MoF dates instead of VIX as the regime filter) is a mechanistically cleaner idea
this diagnostic surfaces, but the qualifying sample is even thinner than VV's own (4 dev-block intervention-
linked extreme days, 1 in validation) — far too underpowered for even Gate 1, so it is named as a legitimate
future candidate contingent on more MNQ-equivalent history, not spent as one of the 2 remaining trials.

Does not reopen Hypothesis L's or VV's own frozen dispositions (RESEARCH_RULES.md 0.7/0.20 — a diagnostic
characterization, not a re-test). Not logged against the variant budget. USD/JPY variant budget unchanged:
48 of 50 used, 2 remaining.
