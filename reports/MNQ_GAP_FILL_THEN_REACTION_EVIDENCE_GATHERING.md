# MNQ Gap-Fill-Then-Reaction — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.269)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL — a sign flip between blocks, not a replicated effect.**

## 1. Motivation

A genuinely fresh, two-stage MARKET STATE → EVENT → REACTION construction (RESEARCH_RULES.md §16) built directly on the already-tested overnight gap-fill screen (v22.26/43, MARGINAL — tested only the unconditional tendency for a gap to fill). This screen asks a different, causally sequenced question: conditional on the gap actually BEING FILLED (price first trades back to touch the prior day's own RTH close) within the RTH session, what happens NEXT, from the fill moment onward? Distinct from every prior gap screen, none of which conditioned on the fill EVENT itself as a fresh market state with its own forward reaction, and distinct from gap-magnitude conditioning (v22.123, NULL).

**Mechanism, both tested equally**: EXHAUSTION-OF-FILL (the fill itself represents a capitulation/completion of the corrective move; price should reassert the ORIGINAL gap's own direction — a bounce off the touched level) vs. FILL-AND-EXTEND (the fill was not resistance at all; price continues PAST the prior close in the same direction the fill move was already traveling, i.e. against the original gap's own direction).

## 2. Construction

`scripts/mnq_gap_fill_then_reaction_evidence_gathering.py`. RTH-only, pure OHLC. Reuses the already-verified `build_daily_gaps` helper (v22.26). Fill event = the first RTH bar (after the open bar) whose own [low, high] touches the prior day's own RTH close, fully causal (the exact real-time moment the touch occurs). Forward return from the fill bar's own close at 5/10/15/30-minute horizons, signed onto the ORIGINAL gap direction (positive = exhaustion-of-fill). Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

944 gap-fill events found out of 1,547 gap days (61% fill rate, consistent with v22.26's own already-reported descriptive fill rate).

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 471 | −0.000092 | 0.3540 (ns, fill-and-extend) |
| Development | 10m | 470 | +0.000040 | 0.5860 (ns, exhaustion) |
| Development | 15m | 469 | +0.000136 | 0.2873 (ns, exhaustion) |
| Development | 30m | 466 | +0.000239 | 0.2373 (ns, exhaustion) |
| Validation | 5m | 470 | −0.000153 | 0.0960 (ns, fill-and-extend) |
| Validation | 10m | 466 | −0.000239 | **0.0113 (SIG, fill-and-extend)** |
| Validation | 15m | 465 | −0.000215 | 0.0773 (ns, fill-and-extend) |
| Validation | 30m | 463 | **−0.000295** | **0.0360 (SIG, fill-and-extend)** |

Development leans (non-significantly) toward EXHAUSTION-OF-FILL at 10/15/30m. Validation leans FILL-AND-EXTEND at every horizon, significant at 10m and 30m. The two blocks lean opposite directions — this is a genuine sign flip, not the same-sign dev-insignificant/validation-significant asymmetry Part I §10 flags for escalation (which requires matching sign). No year-by-year replication check triggered.

## 4. Classification

**NULL** — no stable, replicated directional reaction from the gap-fill event. Does not alter v22.26's own MARGINAL classification for the underlying unconditional fill tendency, which stands on its own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
