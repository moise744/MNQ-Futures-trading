# OHLC-Based Technical Edge Discovery Program — MNQ Phase D, Second Screen: Volatility-Regime Conditioning on Swing-Structure Break

**RESEARCH_RULES.md v19.14, Part I §25 Phase D (technical setup × volatility-regime interactions). Discovery-phase
screen — NOT a pre-registered hypothesis, no variant budget consumed.** Genuinely distinct base mechanism from
Phase D's own first screen (which conditioned Phase A screen 1's extreme-move z-score mechanism): this
conditions Phase B screen 1's own fractal-swing-point break mechanism (closed MARGINAL after its own
year-by-year replication found the pooled result concentrated in 2020).

## Pre-specified reason, explicitly not a rescue (Part I §12)

If the swing-break reclaim/fade effect is genuinely volatility-driven, it should be concentrated in high-vol
regimes broadly across both dev and validation — a different, independently testable prediction than "it
happened to be strong in 2020" (the specific finding from the earlier replication). Both regimes reported in
full regardless of outcome.

## Construction

`scripts/mnq_phaseD_volatility_regime_swing_break_evidence_gathering.py`. Reuses the identical frozen K=3
fractal-swing-break detection from Phase B screen 1. Adds the same daily-volatility-regime conditioning
variable as Phase D screen 1 (trailing 20-day realized RTH daily-return volatility, causal, median-split within
each block). Same dev 2020-2022 / validation 2023-2025 split.

## Result — the same shape as Phase D screen 1, on a genuinely different base mechanism

| Block | Regime | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|---|
| Dev | HIGH-vol | 5m | 10,280 | -0.000040 | reclaim/fade | **0.0260** |
| Dev | HIGH-vol | 10m | 10,280 | -0.000062 | reclaim/fade | **0.0067** |
| Dev | HIGH-vol | 15m | 10,280 | -0.000109 | reclaim/fade | **0.0007** |
| Dev | LOW-vol | 5m | 9,947 | -0.000022 | reclaim/fade | 0.0567 |
| Dev | LOW-vol | 10m | 9,947 | -0.000022 | reclaim/fade | 0.1513 |
| Dev | LOW-vol | 15m | 9,947 | -0.000025 | reclaim/fade | 0.1880 |
| Val | HIGH-vol | 5m | 9,984 | -0.000023 | reclaim/fade | 0.1507 |
| Val | HIGH-vol | 10m | 9,984 | -0.000045 | reclaim/fade | 0.0500 |
| Val | HIGH-vol | 15m | 9,984 | -0.000031 | reclaim/fade | 0.2573 |
| Val | LOW-vol | 5m | 9,946 | -0.000015 | reclaim/fade | 0.1360 |
| Val | LOW-vol | 10m | 9,946 | -0.000012 | reclaim/fade | 0.4260 |
| Val | LOW-vol | 15m | 9,944 | +0.000004 | continuation | 0.7700 |

**Development's HIGH-vol regime is decisively significant reclaim/fade at all three horizons** (p≤0.026),
materially stronger than LOW-vol (not significant anywhere, though directionally consistent, same sign
throughout). This is the same shape found on Phase D's own first screen, now on a genuinely different base
mechanism — reinforcing evidence that whatever development-block effects this program has found across
multiple screens tend to concentrate specifically in high-volatility conditions. **Validation again shows
neither regime clearing significance**, though HIGH-vol's own 10-minute horizon lands right at the boundary
(p=0.0500) — closer than Phase D screen 1's own best validation result (p=0.375), but still not below the
threshold, and not escalated or re-examined with a looser threshold in pursuit of significance (Part I §12).

## Classification (Part I §23)

**MARGINAL.** No cell in validation clears p<0.05 in either regime (the closest, p=0.0500, does not count as
significant under the pre-specified threshold and is reported exactly as it fell, not rounded or re-tested).
Per this session's own pre-specified rule, no year-by-year replication is triggered since neither regime passes
both gates. The cross-mechanism consistency (both Phase D screens showing the identical "high-vol concentrates
the dev-block effect, doesn't cleanly survive validation" shape, on two structurally unrelated base mechanisms)
is itself a genuinely notable pattern, reported honestly as such — not elevated into a claim of its own.

## What this adds to the program's own record

Two independent base mechanisms (extreme-move z-score, swing-structure break) now both show the same
volatility-regime-dependence shape. This strengthens, without proving, the broader working account already
building across this session's own findings: this program's positive-looking development-block results, where
they occur, appear disproportionately tied to unusually volatile conditions and to the 2020-2022 window's own
elevated-volatility episodes specifically — a genuinely useful piece of context for any future MNQ OHLC work,
even though no individual mechanism here has cleared the bar for a tradable finding.

## Next steps

- This specific regime-conditioning construction, applied to this specific base mechanism, is closed for now.
- Phase D judged reasonably sampled after two screens showing a consistent, reinforcing pattern. A reasonable
  next step is Phase E (multi-timeframe structure) per Part I §25's own research order, or a dedicated
  synthesis of the volatility-regime theme now recurring across Phase A/B/D before continuing further Discovery
  work.
