# MNQ Body-Gap Run — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.257)
**Status:** Track B, refocused on genuinely fresh OHLC-native price-structure mechanisms per owner redirect (2026-09-10: "Find new mechanisms that could produce a small, short-horizon directional imbalance on MNQ, gold/USD, using OHLC... why are you using macro?"). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A genuinely novel, OHLC-native construction never tested in this program: a "body-gap run" — consecutive 1-minute bars whose own candle BODIES (not wicks) do not overlap at all, a materially stricter momentum-quality signal than every prior streak construction (which only required same-direction closes, or in `MNQ_SMBR1`'s own case — now BLOCKED for a confirmed retrospective-lookahead flaw, v22.100 — monotonic body SIZE within a streak, a different property from body LOCATION/overlap).

**Critical causality design, learned directly from the SMBR1 lesson**: this construction fires the first time a run reaches exactly 4 consecutive body-gap bars — at the 4th bar's own close, using only that bar and prior bars. This never requires knowing whether the next bar continues or breaks the pattern (SMBR1's own fatal flaw was firing at the streak's own retrospective final bar). A live trader observing bars one at a time would see this exact same event at this exact same moment.

**Mechanism, named loser, both tested equally**: EXHAUSTION (a run this uninterrupted reflects a one-sided, urgent order-flow burst that has consumed readily-available liquidity — the next participants disproportionately fade a move that already fully priced in the imbalance) vs. CONTINUATION (the total absence of give-back reflects sustained, still-unfolding informed pressure).

## 2. Construction

`scripts/mnq_body_gap_run_evidence_gathering.py`. Body-gap-up bar: min(open,close) of bar i strictly above max(open,close) of bar i−1 (the bar's own real body sits entirely above the prior bar's own real body). Run length = 4 bars. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a clean null, sign-inconsistent between blocks

| Block | Horizon | n | EXHAUSTION mean | p |
|---|---|---|---|---|
| Development | 5m | 315 | −0.000021 | 0.8773 |
| Development | 10m | 315 | +0.000063 | 0.5213 |
| Development | 15m | 315 | +0.000208 | 0.0967 (near-miss) |
| Validation | 5m | 288 | +0.000084 | 0.2680 |
| Validation | 10m | 288 | +0.000055 | 0.4047 |
| Validation | 15m | 288 | +0.000054 | 0.5960 |

(CONTINUATION is the exact mirror of EXHAUSTION at every cell by construction.) No cell reaches significance. The sign is inconsistent at 5m/10m between blocks; development's own 15m near-miss (exhaustion-leaning) has no corresponding signal in validation (p=0.596, much smaller point estimate).

## 4. Classification

**NULL.** No detectable directional tendency following a strict body-gap run, in either direction.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
