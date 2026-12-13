# MNQ Sweep-Failure-Reclaim: Prior-Day-Range Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.211)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

Applying the newly-consolidated "reference-level activity-regime" filter pattern (v22.210) to a genuinely fresh test: does conditioning the already-NULL liquidity-sweep-failure-reclaim candidate (v21.3, prior-day high/low level) on the prior day's own RTH range — the very period that forms the reference level — reveal a discrimination the unconditioned pooled test missed? Mirrors exactly the structural property both successful filters shared (v22.206, v22.208): the conditioning variable is the activity regime of the period that forms the candidate's own reference level.

**Mechanism, named loser, both tested equally**: NARROW-PRIOR-DAY-RANGE (a tighter RTH range forms a cleaner, more decisively-defended level) vs. WIDE-PRIOR-DAY-RANGE (a wide prior day suggests the level was already tested repeatedly, thinning genuine resting liquidity).

## 2. Construction

`scripts/mnq_sweep_reclaim_priorday_range_conditioning_evidence_gathering.py`. Reuses the identical sweep/reclaim event population from v21.3 verbatim. Prior RTH day's own range causally normalized by a trailing 20-day average, terciled.

## 3. Result — no consistent discrimination

| Block | Group | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Development | Narrow prior-day range | 153 | +0.000022 (p=0.659) | −0.000103 (p=0.734) | −0.000120 (p=0.618) |
| Development | Wide prior-day range | 153 | +0.000129 (p=0.327) | +0.000663 (p=0.215) | +0.000574 (p=0.461) |
| Validation | Narrow prior-day range | 148 | +0.000054 (p=0.125) | **+0.000066 (p=0.0107)** | **+0.000119 (p=0.0040)** |
| Validation | Wide prior-day range | 148 | −0.000031 (p=0.907) | −0.000020 (p=0.829) | −0.000152 (p=0.908) |

Development shows no consistent effect for either group — the narrow-range group even flips sign (contradicting the fade) at 10m/15m, the opposite of the direction validation later shows for the same group. Validation's own narrow-range group clears significance at 10m/15m, but with no supporting development-block signal to corroborate it — a genuine inconsistency, not a replication.

## 4. Classification

**NULL for the discrimination hypothesis.** Unlike the two successful applications of this same conditioning principle (v22.206 `MNQ_CAA1`, v22.208 `XAUUSD_ARLB1`, both sign-consistent across blocks), this candidate shows no coherent cross-block pattern — the "reference-level activity-regime" idea is a productive heuristic to check, not a guarantee, and does not universally resurrect every previously-closed candidate. Does not alter v21.3's own pooled NULL classification.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
