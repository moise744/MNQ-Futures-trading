# MNQ Point-of-Control Multi-Day Migration Trend — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.174)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A genuinely different question about the already-built daily Point of Control (POC, v22.47, NULL for the level-*crossing* hypothesis): whether the POC's own multi-day *migration trend* — the volume-weighted "fair value" anchor drifting consistently in one direction — predicts the next day's return, independent of whether price crosses any specific level at all.

**Mechanism, named loser, both tested equally**: GENUINE VALUE-SHIFT/CONTINUATION (a POC migrating consistently for several days reflects a real, gradual consensus shift that should continue, with participants anchored to the stale old consensus the losing side) vs. SNAP-BACK/MEAN-REVERSION (a multi-day drift represents value stretched away from a more durable equilibrium, due to snap back, with late trend-chasers the losing side).

## 2. Construction

`scripts/mnq_poc_migration_trend_evidence_gathering.py`. Reuses the identical coarse volume-profile POC computation from v22.47 verbatim. A 3-day-consistent migration event = the last 3 consecutive daily POC changes all share the same sign; target = the following day's own close-to-close return, signed onto the migration's own direction.

## 3. Result

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 201 | −0.002248 | **0.0173** | Snap-back/mean-reversion (SIG) |
| Validation (2023-2025) | 219 | +0.000428 | 0.454 | Continuation (ns) |

A real, significant development-block effect (mean-reversion) that fades and flips sign in validation — the program's own recurring shape (not the suspicious same-sign-asymmetry pattern requiring escalation, since here development is the significant block).

## 4. Classification

**MARGINAL.** Real development evidence (snap-back), insufficient for SUPPORTED/PROMISING once validation is honestly checked (Part I §10) — validation does not confirm, and even leans the opposite direction, though not significantly. Not escalated by adjusting the migration-streak length after seeing the result.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
