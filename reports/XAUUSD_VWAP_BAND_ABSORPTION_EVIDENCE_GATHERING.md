# XAU/USD VWAP-Band Heavy-Volume Absorption — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.244)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

The VWAP-band heavy-volume absorption construction just tested on MNQ (v22.244, NULL) applied fresh to XAU/USD — built and parameterized independently, no assumption of transfer (Part I §2/§22). Labeled `OHLC+volume(broker-specific)` per Part I §3's own disclosure requirement — XAU/USD's own tick-count volume is broker/venue-specific.

**Mechanism, named loser, both tested equally** (mirroring `XAUUSD_ARLB1`'s and `MNQ_CAA1`'s own precedent of testing both fade and continuation): FADE (heavy volume testing the VWAP band without breaking through reflects a successfully defended level, price reverts toward VWAP) vs. CONTINUATION (heavy volume at the band without an immediate break reflects the early stage of an eventual break).

## 2. A real data-quality bug caught and fixed before trusting any result

The first run produced **zero events in both blocks**. Diagnosis: the trailing-std computation used `.rolling(20, min_periods=20)` — requiring ALL 20 days in the window to have a valid daily-std value. XAU/USD's own near-continuous corpus has periodic stale/thin-quote days (already documented, v20.15) that produce scattered NaN daily-std readings (24 of 131 days NaN in a spot-check window) — with `min_periods` equal to the full window size, essentially every 20-day window contains at least one NaN day, so the trailing average never resolves. **Fixed** by lowering `min_periods` to half the window (10 of 20 days required, not all 20) — a disclosed, reasonable adjustment for a rolling average of daily summary statistics, not a lookahead concern. After the fix: 888/877 events per block, a normal event count.

## 3. Construction

`scripts/xauusd_vwap_band_absorption_evidence_gathering.py`. NY-session-only, reusing the causal VWAP infrastructure and the block-own high-volume-tercile/heavy-volume-test-without-break construction from `XAUUSD_ARLB1`'s own sibling screen (continuation-after-absorption, v22.38) verbatim — only the reference level changes (VWAP ± 2 trailing-std bands instead of the prior NY-session day's own high/low). Standard dev 2020-2022/validation 2023-2025 split.

## 4. Result — a decisive null, mirroring MNQ's own result

| Block | Horizon | n | FADE mean | p |
|---|---|---|---|---|
| Development | 5m | 888 | +0.000038 | 0.3120 |
| Development | 10m | 888 | +0.000059 | 0.2273 |
| Development | 15m | 888 | +0.000037 | 0.4940 |
| Validation | 5m | 877 | −0.000047 | 0.2173 |
| Validation | 10m | 877 | −0.000051 | 0.2633 |
| Validation | 15m | 877 | −0.000022 | 0.6947 |

No cell reaches significance; development weakly leans FADE at every horizon, validation weakly leans CONTINUATION at every horizon — a genuine sign flip between blocks, the same qualitative shape found on the MNQ version of this construction.

## 5. Classification

**NULL.** Mirrors MNQ's own already-NULL result for the same idea — two independently-earned nulls on two different instruments, both showing a sign flip rather than a fading real effect.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
