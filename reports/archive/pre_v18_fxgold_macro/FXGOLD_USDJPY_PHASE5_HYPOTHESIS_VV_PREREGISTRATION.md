# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis VV Pre-Registration: Extreme-Move Reversal, Conditioned on High-VIX Regime — "Can a Validated Volatility Regime Tell Us When a Directional Mechanism Becomes Tradable?"

**Status: PRE-REGISTERED. The development-block result for THIS EXACT CONSTRUCTION has already been examined
via a dedicated Discovery-phase screen (`scripts/usdjpy_extreme_move_vix_regime_devonly_screen.py`), fully
permitted under RESEARCH_RULES.md 0.20's explicit allowance for pre-registration-informing dev-block analysis. The
validation block has NOT been touched — verified by direct inspection of the screening script, which never
loads or references the 2022-2024 window.** Fixed before `scripts/phase5_hypothesis_fxgold_usdjpy_vv_
extreme_move_vix_regime_reversal.py` is run past Gate 1/2.

## Background — a direct, owner-directed follow-through on the VIX-forward-range finding (Hypothesis UU, ★ SUPPORTED ★)

Per the owner's own explicit direction: "Can a validated volatility regime tell us when an independent
directional mechanism becomes tradable?" — not a further standalone macro-to-direction sweep. This trial
tests whether Hypothesis L's own already-closed extreme-single-day-move-reversal near-miss (dev r=−0.2503,
p=0.0876, NOT SUPPORTED per its own frozen decision rule, unaffected and not reopened by this trial per
RESEARCH_RULES.md 0.22) becomes materially more reliable specifically within the high-VIX regime already validated as
a genuine forward-volatility signal by Hypothesis UU.

## Full, honest disclosure of the screening process (RESEARCH_RULES.md 0.7's transparency requirement)

Three other interaction candidates were screened this same session, dev-block-only (validation never
touched), and correctly NOT escalated:
- **Oil (Hypothesis D) × VIX regime**: both regimes wrong-signed, no differentiation (high-VIX r=−0.0311
  p=0.2024; low-VIX r=−0.0425 p=0.0802). Closed, not pursued.
- **Opening-window (09:30-10:00 ET) directional persistence × VIX regime**: unconditioned essentially zero
  (r=+0.0118, p=0.4357); a weak, non-significant lean split by regime (high-VIX r=+0.0360 p=0.0939; low-VIX
  r=−0.0275 p=0.1974). Not compelling enough to escalate. Closed.
- **Turnaround Tuesday (Hypothesis R) × VIX regime**: a genuinely INTERESTING split was found in the
  validation block (high-VIX r=−0.2548 p=0.0217; low-VIX r=+0.1658 p=0.1523) — but this was discovered by a
  screening script that computed BOTH the dev and validation splits together
  (`scripts/usdjpy_vix_regime_directional_interaction_evidence_gathering.py`), meaning validation is no longer
  genuinely blind for this exact construction. **This candidate is explicitly disclosed as an informative but
  UNCONFIRMABLE Discovery-phase finding** (matching this project's own established precedent, e.g. the
  MNQ-track VXN full-range discovery) — it is NOT pre-registered or tested as a formal hypothesis here, and
  must not be treated as validated evidence. The dev-block split itself, notably, showed only weak
  differentiation (high-VIX r=−0.0904 p=0.0855; low-VIX r=−0.0808 p=0.1258 — both near-identical to R's own
  original pooled dev result), meaning the striking validation-block split may well be a smaller-sample
  artifact rather than a genuine regime effect — disclosed honestly, not chased further.

**This trial (extreme-move-reversal × VIX) is the one candidate whose validation block remains genuinely
untouched, and whose dev-block result is both strong and mechanistically coherent — the only one meeting the
bar for formal pre-registration.**

## Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

An extreme single-day USD/JPY move occurring during a genuinely elevated-VIX (stress/risk-off) regime is more
likely driven by forced, non-fundamental flow — stop cascades, thin-liquidity air pockets, correlated
cross-asset deleveraging — that mechanically overshoots and partially reverts once the forced flow exhausts.
The identical-magnitude move occurring during a calm (low-VIX) regime is more likely to reflect genuine new
information (a surprise data print, an unexpected policy shift) that should NOT be expected to reverse — if
anything, it may be more likely to persist. Named loser: a trader treating every extreme move identically,
regardless of the prevailing volatility regime, who is structurally more likely to fight a genuine
information-driven move (in the low-VIX case) or fail to capture a genuine forced-flow reversal (in the
high-VIX case).

**Empirically checked, not assumed**: of the 44 dev-block extreme-move days, 34 (77%) occur in the high-VIX
regime and only 10 (23%) in the low-VIX regime — confirming the expected real-world correlation between
extreme moves and elevated VIX, while still leaving a genuinely distinct, analyzable low-VIX subset (extreme
JPY-specific moves that occur even when broad market volatility is calm).

## Construction

Reuses Hypothesis L's own frozen threshold and construction exactly (top 1.0th percentile of |daily_ret|,
5-day forward return, `daily_ret` predictor sign) — RESEARCH_RULES.md 0.11 reuse — restricted to days where the
same-day-or-prior VIX close is at or above the dev-block median (17.36, frozen from dev-block VIX data only,
the identical median already used and frozen in Hypothesis UU's own construction and this session's other
screens, never recomputed per-candidate).

## Decision Rule (frozen, two gates)

- **Gate 1** (dev block, 2008-2021, high-VIX extreme-move days only): correlation NEGATIVE (reversal) and
  p < 0.05. Already known from the Discovery screen: r=−0.4809, p=0.0040 — PASS.
- **Gate 2** (validation block, 2022-2024, same frozen thresholds — genuinely blind, not yet examined):
  correlation NEGATIVE and p < 0.05.
- **Overall**: SUPPORTED only if both gates pass.

## Novelty (RESEARCH_RULES.md 0.19/0.22)

A genuinely new hypothesis — a regime-conditioned variant of Hypothesis L, not a re-test (0.19: a conceptual/
structural change, here adding a VIX-regime condition, is a new hypothesis variant). Does not reopen L's own
frozen NOT SUPPORTED disposition.
