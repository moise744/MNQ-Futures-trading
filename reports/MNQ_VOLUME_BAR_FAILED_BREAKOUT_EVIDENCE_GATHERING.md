# MNQ Volume-Bar Failed-Breakout Rejection — Alternative-Sampling Directional Discovery Track

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.309+)
**Status:** Alternative-sampling directional discovery track for MNQ (owner-directed, 2026-09-10). Screen #4. Budget-free Discovery-phase screen, no variant budget consumed. **MARGINAL.**

## 1. Motivation

A "failed move and subsequent response" mechanism (per the owner's own explicitly requested category), sampled in volume-bar space: a rolling 20-volume-bar Donchian-style channel, tested for a FAILED breakout (the channel is intruded upon intrabar but the bar's own close ends back inside it). Genuinely distinct from the already-tested daily-time-bar "Turtle Soup" screen (v22.151, NULL) — identical mechanism shape tested at a materially different (activity-based) sampling granularity.

**Mechanism, both tested equally**: FADE (the failed probe confirms the range still holds, breakout-positioned traders the structurally forced counterparty) vs. CONTINUATION (the probe reflects genuine building pressure resolving shortly after).

## 2. Construction

`scripts/mnq_volume_bar_failed_breakout_evidence_gathering.py`. Reuses `build_volume_bars()` verbatim. Rolling 20-volume-bar high/low channel, shifted 1 bar (strictly prior bars only). Failed-breakout event = a bar's own high/low exceeds the channel but its own close ends back inside it; fade/continuation direction defined relative to the probe's own side. Forward return in volume-bar units (1/3/5 bars forward).

## 3. Result

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Development | 1 vol-bar | 5,414 | +0.000059 | **0.0073 (SIGNIFICANT, fade)** |
| Development | 3 vol-bar | 5,414 | +0.000037 | 0.4440 (ns, fade) |
| Development | 5 vol-bar | 5,414 | +0.000055 | 0.4200 (ns, fade) |
| Validation | 1 vol-bar | 5,585 | −0.000008 | 0.6733 (ns, continuation) |
| Validation | 3 vol-bar | 5,584 | −0.000036 | 0.3353 (ns, continuation) |
| Validation | 5 vol-bar | 5,583 | −0.000046 | 0.3580 (ns, continuation) |

Development leans fade at all 3 horizons, significant at 1-bar. Validation fully sign-flips to continuation at all 3 horizons, none significant.

## 4. Classification

**MARGINAL** — a real, significant development-block fade effect that fully sign-flips (not merely fades) in validation, the same recurring shape already extensively documented across this program at every sampling scale tried (matches the already-NULL daily-time-bar version of the identical mechanism, v22.151). Volume-bar sampling does not resolve the underlying validation-stage instability.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
