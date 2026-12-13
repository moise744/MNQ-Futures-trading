# MNQ VWAP-Band Heavy-Volume Absorption — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.243)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A genuinely fresh application of the only mechanism family that has produced real successes in this program — heavy-volume absorption-test at an objectively-defined level, per `MNQ_CAA1`'s own discovery arc (v22.6-v22.11) — applied here to a DYNAMIC level (the session VWAP's own N-std deviation band) never tested for absorption before. Distinct from every prior VWAP construction already tested (deviation magnitude, v22.25/114, both NULL; rejection wick at plain VWAP with no volume condition, v22.113, NULL) — this is the first screen combining VWAP with the specific heavy-volume-test-without-break construction that produced `MNQ_CAA1` itself.

**Mechanism, named loser, both tested with equal seriousness** (mirroring `MNQ_CAA1`'s own original two-hypothesis journey — the fade version was REJECTED, v22.6; the continuation mirror was PROMISING/EXPLORATORY, v22.7-11): FADE (heavy volume testing the VWAP band without breaking through reflects a successfully defended level, price reverts toward VWAP) vs. CONTINUATION (heavy volume at the band without an immediate break reflects the early stage of an eventual break, price continues away from VWAP).

## 2. Construction

`scripts/mnq_vwap_band_absorption_evidence_gathering.py`. Reuses the causal VWAP/trailing-deviation-std infrastructure from v22.25 verbatim and the block-own high-volume-tercile / heavy-volume-test-without-break construction from `MNQ_CAA1`'s own original screen (v22.6) verbatim — only the reference level changes (VWAP ± 2 trailing-std bands instead of the static prior-day high/low, tolerance = 10% of the band's own current width). Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a decisive null, sign flips between blocks at every horizon

| Block | Horizon | n | FADE mean | p |
|---|---|---|---|---|
| Development | 5m | 803 | −0.000013 | 0.7547 (contradicts fade, i.e. weakly continuation) |
| Development | 10m | 803 | −0.000042 | 0.5827 |
| Development | 15m | 803 | −0.000073 | 0.4800 |
| Validation | 5m | 846 | +0.000086 | 0.0953 (confirms fade, near-miss) |
| Validation | 10m | 846 | +0.000053 | 0.4427 |
| Validation | 15m | 846 | +0.000045 | 0.6040 |

(CONTINUATION is the exact mirror of FADE at every cell by construction.) No cell reaches significance; the sign flips outright at every horizon between blocks — development weakly leans continuation, validation weakly leans fade — a genuine inconsistency, not a fading real effect.

## 4. Classification

**NULL.** Unlike the static prior-RTH-day-high/low level that produced `MNQ_CAA1`, the dynamic VWAP band shows no detectable directional tendency in either the fade or continuation direction. Further narrows the interpretation of `MNQ_CAA1`'s own edge as specific to the prior-day level's own particular salience (consistent with the already-established level-generalization findings, v22.23/24) rather than a generic property of any heavy-volume-tested reference level.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
