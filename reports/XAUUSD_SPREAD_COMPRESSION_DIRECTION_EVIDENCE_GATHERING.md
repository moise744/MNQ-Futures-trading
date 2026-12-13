# XAU/USD Spread-Compression Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.157)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used).

## 1. Motivation

A symmetric, independently-motivated follow-up to v22.156's own spread-spike screen (REJECTED on cost for a structural reason: the event was defined by an abnormally wide spread, mechanically inflating entry cost) — explicitly NOT a rescue of that rejected hypothesis (Part I §12), but the opposite, equally legitimate question about the same fresh data channel: does an unusually NARROW (compressed) spread show any directional tendency? Critically, if a real effect exists here, entry cost is LOW exactly when the signal fires — the opposite of the spike case's own fatal flaw — so this candidate does not share that structural problem even before running.

## 2. Construction

`scripts/xauusd_spread_compression_direction_evidence_gathering.py`. Identical to v22.156's own causal 500-bar spread z-score, tail flipped: bottom-decile z-score defines a spread-compression event; direction = sign of that bar's own (close − open); forward 5/10/15-minute return signed onto that direction.

## 3. Result

| Block | Horizon | n | mean | p | Lean |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 115,642 | −0.000007 | **0.0007** | **REVERSAL (SIGNIFICANT)** |
| Dev | 10m | 115,642 | −0.000008 | **0.0133** | **REVERSAL (SIGNIFICANT)** |
| Dev | 15m | 115,642 | −0.000010 | **0.0140** | **REVERSAL (SIGNIFICANT)** |
| Validation (2023-2025) | 5m | 116,111 | −0.000002 | 0.2813 | reversal (ns) |
| Validation | 10m | 116,111 | −0.000003 | 0.3360 | reversal (ns) |
| Validation | 15m | 116,111 | +0.000001 | 0.7007 | continuation (ns) |

Development is significant at all 3 horizons (on an enormous sample, n≈115,600); validation fades to non-significance at all 3 horizons, with the sign flipping to weak continuation at 15m — the program's own recurring "real dev effect, validation doesn't confirm" shape. The magnitudes themselves are extremely small even in development (0.0007-0.001%, roughly $0.01-0.02 in price terms) — an order of magnitude smaller than the already-rejected spike candidate's own gross edge — making cost-net tradability implausible even had validation confirmed.

## 4. Classification

**NULL** — development's own significance does not survive validation, and even the development-block magnitude is too small to plausibly matter economically. Combined with v22.156's own spread-spike REJECTED result, this closes out the real bid/ask spread as a standalone unconditioned directional predictor at both tails on XAU/USD — the fresh data channel's own genuine predictive content (confirmed at the spike tail before cost) does not extend usefully to the compression tail.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
