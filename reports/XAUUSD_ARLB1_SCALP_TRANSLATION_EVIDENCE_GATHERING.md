# XAUUSD_ARLB1 Phase 4: Lower-Timeframe/Scalp Translation — the Mechanism Does NOT Shorten Well

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.106)
**Status:** Phase 4 of the owner's own standing directive. `XAUUSD_ARLB1`'s own registered hypothesis (Trial #1: entry event, fade direction, London-open Asian-range breakout) is entirely UNMODIFIED — this is pure Stage 2 execution engineering (Part II §II.2/§II.9) on the identical frozen entry population, testing shorter holding periods and a horizon-appropriate research-derived stop. No genuinely different mechanism was found, so no new hypothesis is registered.

## 1. The question

Per the owner's own directive: "investigate whether it can be translated into a precise lower-timeframe/intraday execution or scalp implementation, with a research-derived stop and realistic transaction costs."

## 2. Step 1 — the horizon curve

Net-of-real-spread mean return at the SAME frozen entry/fade-direction, sliced at 7 holding periods (`scripts/xauusd_arlb1_scalp_translation_evidence_gathering.py`):

| Horizon (min) | Dev mean | Dev p | Val mean | Val p |
|---|---|---|---|---|
| 5 | −0.2456 | **0.0000** | −0.2961 | **0.0000** |
| 10 | −0.1293 | **0.0150** | −0.2262 | 0.0510 |
| 15 | −0.1274 | **0.0220** | −0.0423 | 0.9040 |
| 20 | −0.0928 | 0.1180 | −0.0780 | 0.6590 |
| 30 | +0.0191 | 0.8940 | +0.0357 | 0.8440 |
| 45 | +0.1290 | 0.2640 | +0.3356 | **0.0280** |
| 60 (registered) | +0.2015 | 0.1280 | +0.5782 | **0.0000** |

**A clean, decisive, and important finding**: exiting early does NOT capture "most of the edge faster" — it captures the OPPOSITE of the edge. At 5-15 minutes, the fade is significantly LOSING money in both blocks (most decisively at 5 minutes, p=0.0000 in both dev and validation). The mean return crosses through zero only around 20-30 minutes, and only becomes positive AND significant near the full registered 60-minute window (validation) or beyond it in magnitude (development, though development's own 60m point estimate does not individually clear significance, consistent with the already-disclosed power limitation from the formal registration, v22.68/v22.69).

**Mechanistic interpretation, consistent with the Judas-swing account**: the initial London-open breakout continues in its OWN direction for the first several minutes (a genuine, if short-lived, momentum/liquidity-sweep phase) BEFORE reversing. A trade entered in the fade direction therefore experiences real, significant adverse movement first — exiting during this phase locks in a loss on what is, on the full horizon, a winning trade. This is the same phenomenon the Stage 2 catastrophic-stop work already flagged in miniature (the standard 75th-percentile stop was found to hurt expectancy for the same reason) — but the horizon curve shows the effect is far larger and more systematic than a stop-tuning question: EXIT TIMING itself, not just stop placement, is the dominant lever, and it points toward HOLDING LONGER, not shortening the hold.

## 3. Step 2 — research-derived stop at candidate shorter horizons (for completeness)

Catastrophic-stop grids (2x-5x the dev-block's own MAE p95, matching the already-validated philosophy for the registered 60-minute version) were tested at 15 and 30 minutes regardless, for completeness. As expected given Step 1's own result, no stop configuration rescues either horizon — the baseline itself is negative (15m) or flat (30m) at every multiple tested, in both blocks. A stop cannot fix an exit-timing problem; it can only cap losses on a construction that is already unprofitable at that horizon.

## 4. Conclusion — Phase 4 answered honestly

**`XAUUSD_ARLB1`'s own mechanism does NOT translate into a precise lower-timeframe/scalp implementation.** The registered 60-minute holding period is not an arbitrary choice sitting on a stable plateau that could be shortened for convenience — it is close to necessary for the fade to resolve favorably at all. Any materially shorter hold captures the adverse continuation phase of the Judas swing rather than its own eventual reversion, turning a real edge into a real (in the shortest cases, significant) loss.

**No new hypothesis is warranted from this exploration** — this characterizes the EXISTING registered mechanism's own execution-timing sensitivity, it does not surface a genuinely different, independently-testable construction. Per the owner's own explicit instruction, `XAUUSD_ARLB1`'s own registration remains completely unmodified; its existing execution design (60-minute time exit with the catastrophic-stop backstop, adopted in Stage 2) remains the correct, evidence-based choice — not a placeholder awaiting a better scalp conversion, but the shape the mechanism itself actually requires.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Stage 2 execution-engineering diagnostic on an already-registered trial, not a new hypothesis test.
