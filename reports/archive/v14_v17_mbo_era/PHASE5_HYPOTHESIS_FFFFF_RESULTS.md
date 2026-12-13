# MNQ — Phase 5 — Hypothesis FFFFF Results

**Date:** 2026-08-23
**Status:** CLOSED — ★ SUPPORTED ★ — both gates pass decisively. The FIFTH supported hypothesis this session,
and the final trial under the current 135-trial ceiling. **The MNQ variant budget is now fully exhausted:
135 of 135 used, 0 remaining.**

---

## 1. Construction (unchanged from pre-registration)

VIX level (day *t*) predicting MNQ's own cumulative RTH range summed across the next 5 trading days
(matching H_S's own 5-day hold exactly). Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_FFFFF_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **Gate 1 (dev, n=1,018)**: `vix_close_z` coefficient = **+207.60**, **p = 0.0000**. R² = 0.224. Raw Pearson
  r = **+0.473**. **PASS.**
- **Gate 2 (validation, n=254, 2024)**: coefficient = **+436.60**, **p = 0.0000**. R² = 0.180. Raw Pearson
  r = **+0.425**. **PASS.**
- Both gates clear α=0.05 by an overwhelming margin, in the predicted direction, with the relationship's own
  strength staying in a comparable order of magnitude between blocks (R² 0.224 → 0.180, r +0.473 → +0.425) —
  not the dramatic attenuation seen in some of this session's other multi-day extensions (e.g., AAAAA's own
  R² 0.238→0.054).

## 3. Decision and interpretation

**SUPPORTED — VIX's own predictive power for MNQ genuinely extends across a full 5-trading-day window, not
just the single next day.** This directly answers the question this trial was designed to ask: is the
already-validated next-day relationship (Hypothesis XXXX) a short-lived, next-day-specific artifact, or does
it reflect a more persistent, multi-day-relevant assessment of market risk? **The evidence says the latter.**

**Honest, important implication for this session's own closed Stage 2 engineering work**: the three VIX-
engineering trials (Monday-RTH sizing, H_S sizing, H_S stop width) all used XXXX's own next-day-calibrated
model within H_S's own 5-day-hold structure — this result **rules out** "the model was calibrated to the
wrong horizon" as an explanation for why none of them found a significant benefit. The underlying VIX signal
is robust across the relevant 5-day window; whatever prevented the engineering translations from succeeding is
not a horizon mismatch. This is a genuinely useful negative-elimination finding, not merely "another SUPPORTED
result" — it narrows, rather than reopens, the honest explanation for those three earlier nulls (most likely:
translating a real volatility *forecast* into a *risk-management improvement* is simply a harder step than the
forecast itself, independent of horizon calibration).

**Explicitly scoped per RESEARCH_RULES.md 0.2: a raw EDGE-layer finding, not a trading signal.** A genuinely new,
horizon-matched future engineering attempt on H_S (now that this result rules out the horizon-mismatch
explanation, a fresh sizing/stop-width test explicitly calibrated to this 5-day model, rather than the
next-day one, would be the well-motivated next step) is named explicitly as a legitimate future candidate —
**not performed here**, since the MNQ variant budget is now fully exhausted (see below), and would in any case
require its own fresh pre-registration under RESEARCH_RULES.md 0.19.

## 4. Session-closing summary

**MNQ variant budget: 135 of 135 used, 0 remaining.** This was the final, deliberately last trial under the
current ceiling. Per this project's own established discipline (exercised eight times already on this track),
any further new MNQ hypothesis now requires the owner's own explicit decision to raise the ceiling again — not
a default, not inferred from general enthusiasm.

**Final tally for the post-115→135-raise thread: 24 fresh Phase 5 hypotheses, 5 SUPPORTED (21%)** — XXXX (VIX
level → next-day range), AAAAA (MNQ's own range autocorrelation), BBBBB (joint VIX+own-range model), CCCCC
(gold's own realized range → next-day range), and now FFFFF (VIX level → cumulative 5-day range) — all five
concentrated in the single coherent theme of forward-volatility prediction, none a directional trading signal
on its own. `reports/MNQ_VIX_VOLATILITY_FAMILY_CONSOLIDATED_STATUS.md` should be updated to reflect this
final trial and the now-exhausted budget in a future session.
