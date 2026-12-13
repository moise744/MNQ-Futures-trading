# MNQ/XAU-USD v22.369-380 Segment Synthesis — Order-Flow-Proxy Sequences, a Critical Bug Discovery, and Fresh Daily-Resolution Mechanisms

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.380+)
**Status:** Framework-only synthesis — no new hypothesis tested, no result altered, not logged against any variant budget. Mirrors the established checkpoint precedent (v20.7, v21.7, v22.14/22/31/48, v22.176, v22.281/289, v22.313/316, v22.320, v22.344, v22.354, v22.361, v22.368).

## 1. Scope

This synthesis consolidates the segment begun at v22.369, following the v22.368 daily/cross-day segment synthesis. Twelve dated entries (v22.369-380) span three distinct sub-phases: order-flow-proxy sequences using the already-validated BVC/VPIN infrastructure (v22.369-371), a critical methodological discovery that overturned the project's own flagship XAU/USD candidate (v22.373-376), and a return to fresh base-mechanism hunting at daily resolution (v22.372, v22.377-380).

## 2. Tally

| Version | Construction | Classification |
|---|---|---|
| v22.369 | BVC flow-price disagreement | NULL |
| v22.370 | BVC flow-streak reversal | NULL |
| v22.371 | BVC disagreement conviction conditioning | NULL |
| v22.372 | Overnight swing-point density (MNQ) | PROMISING/EXPLORATORY (magnitude) — Question B NULL |
| v22.373 | **CRITICAL: `XAUUSD_ARLB1` lookahead-bug discovery** | **RECLASSIFIED ARTIFACT** |
| v22.374 | v22.186 (pre-NY-range magnitude) re-verification | CONFIRMED unaffected |
| v22.375 | XAU/USD swing-density companion, corrected | PROMISING/EXPLORATORY (magnitude) — Question B NULL |
| v22.376 | Bug-discovery audit closure | one further lower-priority NULL screen flagged |
| v22.377 | Daily volume-profile skew | NULL (sign instability) |
| v22.378 | Daily return skewness | NULL (sign inconsistency) |
| v22.379 | Daily RTH range persistence (MNQ) | PROMISING/EXPLORATORY (magnitude) |
| v22.380 | XAU/USD daily range persistence | NULL (non-replication) |

**12 entries this table: 3 PROMISING/EXPLORATORY-for-magnitude (v22.372, v22.375, v22.379), 1 CRITICAL reclassification (ARTIFACT), 1 re-verification CONFIRMED, 7 NULL.**

## 3. Central findings

**The single most consequential finding of this entire program's history occurred this segment (v22.373).** While cross-testing a fresh magnitude classifier on XAU/USD, a suspiciously decisive result led to discovering that `XAUUSD_ARLB1` — the project's only formally-registered XAU/USD candidate, subject to over 20 rounds of increasingly rigorous validation (two-gate pass, 6/6-year replication, CPCV, PBO, a "causal-executability confirmation," live-signals-module parity tests, a 2026 holdout replication, and a full deployment-readiness/capital-scaling program) — traced its entire evidentiary record to a confirmed lookahead/date-alignment bug in `session_label()`'s own overlap-precedence rule, not a real market mechanism. Correcting the single date-alignment defect (mapping `tokyo(D-1)` instead of same-date `tokyo(D)` onto `london(D)`) made the entire two-gate effect vanish. `XAUUSD_ARLB1` is now reclassified ARTIFACT. The related magnitude classifier (v22.186, pre-NY range → NY volatility) was re-verified and survives intact, since its own target (range, order-independent) is structurally less exposed to the defect than ARLB1's own order-dependent direction test. A full-corpus audit found one further, lower-priority already-NULL screen affected and closed the investigation. A new standing construction rule is now in force for this track: any XAU/USD construction combining `tokyo`+`london` session labels grouped by the same UTC date must use the corrected `tokyo(D-1)` offset.

**Order-flow-proxy sequences using the already-validated BVC/VPIN infrastructure, explicitly flagged as "relatively underexplored" going into this segment, were tried in three genuinely distinct shapes (flow-price disagreement, flow-streak reversal, conviction-conditioning of the disagreement) — all three NULL.** This closes the specific recommendation carried over from the v22.368 synthesis; order-flow-proxy sequences built on the BVC methodology have not yet surfaced a directional signal beyond the already-established magnitude classifiers (VPIN toxicity level, v22.160).

**Three genuinely fresh magnitude classifiers were validated or extended this segment, continuing the program's own well-established "coiled spring"/volatility-clustering family**: overnight swing-point density (v22.372, a fractal-complexity/choppiness measure never applied to the overnight session before, decisive two-gate pass, 5/6-year replication, cross-instrument replicated on XAU/USD v22.375 at 7/8 years) and daily-resolution RTH range persistence (v22.379, extending the already-validated 30-minute range-persistence classifier to full-daily resolution, decisive two-gate pass, 6/6-year sign consistency) — though the latter did NOT cross-replicate to XAU/USD (v22.380, a clean non-replication, informatively distinct from the 30-minute version's own successful cross-instrument replication).

**Two fresh daily-resolution directional screens (volume-profile skew v22.377, return skewness v22.378) both closed NULL for sign instability/inconsistency between blocks** — a useful, if unglamorous, confirmation that MNQ's own daily-resolution directional constructions continue to show the program's own well-documented instability pattern, distinct from (and slightly worse than) the more common "real dev effect, fades without flipping" shape.

## 4. Process/methodological lessons

**A causal-executability CLAIM is itself a claim requiring direct empirical timestamp verification, never merely plausible-sounding reasoning about what a data label is presumed to mean.** v22.101's own "causal-executability confirmation" for `XAUUSD_ARLB1` reasoned abstractly ("the Asian range is fully known before London begins") without ever comparing actual bar timestamps — every one of the 20+ subsequent validation rounds inherited this unverified premise without re-deriving it. This is now a standing discipline for any future causality claim on this project: verify with a direct timestamp comparison, not reasoning alone.

**A magnitude (order-independent, e.g. range/max-min) construction is structurally less exposed to a same-date session-labeling defect than a direction (order-dependent, e.g. open-to-close) construction built on the identical buggy grouping** — demonstrated concretely by v22.186's own survival of the same defect that invalidated `XAUUSD_ARLB1`. This does not mean a magnitude construction is automatically safe from any lookahead defect — only that this SPECIFIC defect's own severity differs by construction type, and each affected construction still requires its own individual re-verification.

## 5. `MNQ_CAA1`/`XAUUSD_ARLB1` status

`MNQ_CAA1` remains entirely frozen and untouched throughout this segment. `XAUUSD_ARLB1` is now classified ARTIFACT (v22.373) — not frozen-pending-deployment, but invalid; it is not touched further absent fresh Discovery-phase work under a new hypothesis ID.

## 6. Next steps, offered not decided

- Continue fresh base-mechanism hunting at intraday resolution (the daily-resolution well has produced mixed results this segment — 2 NULL, 2 PROMISING/EXPLORATORY-magnitude, 0 directional passes).
- Consider whether the newly-established magnitude classifiers (overnight swing density, daily range persistence) are worth pairing as conditioning variables on already-tested MARGINAL directional candidates, following the "reference-level activity-regime" precedent — though the v22.344 synthesis already found this general lever largely exhausted for most candidates tried.
- A dedicated, systematic audit of every other MNQ/XAU-USD script for structurally similar (not identical) lookahead risks may be warranted given the severity of the v22.373 discovery, though this is a substantial undertaking not yet begun.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — synthesis, not a hypothesis test.
