# XAU/USD Volume-Accelerating Momentum Burst — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.285)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **Statistical existence MARGINAL — tradability REJECTED, decisively, net of the corpus's own real spread (§4-5).**

## 1. Motivation

The volume-accelerating-momentum-burst construction just tested on MNQ (v22.275, MARGINAL — a real, well-powered dev effect that fades and mildly flips sign in validation), applied fresh to XAU/USD's own NY session. Built and parameterized entirely independently, no assumption of transfer. Labeled `OHLC+volume(broker-specific)` per Part I §3 — XAU/USD's own Dukascopy tick-count volume, disclosed as broker-specific.

**Mechanism, both tested equally**: CONTINUATION (rising volume alongside a persisting move reflects a genuine, still-building participation surge) vs. EXHAUSTION (an accelerating volume burst reflects a climactic rush that consumes available counterparty liquidity and reverses).

## 2. Construction

`scripts/xauusd_volume_accelerating_momentum_burst_evidence_gathering.py`. NY-session-only, OHLC+volume(broker-specific). Event fires at the first bar where a 3-bar same-direction streak with strictly increasing volume already qualifies — fully causal by construction. Forward return signed onto the streak's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 20,340 | −0.000044 | **0.0000 (SIG, reversal)** |
| Development | 10m | 20,340 | −0.000045 | **0.0007 (SIG, reversal)** |
| Development | 15m | 20,340 | −0.000051 | **0.0007 (SIG, reversal)** |
| Validation | 5m | 20,917 | −0.000010 | 0.1200 (ns, reversal) |
| Validation | 10m | 20,917 | −0.000013 | 0.1267 (ns, reversal) |
| Validation | 15m | 20,916 | −0.000005 | 0.6153 (ns, reversal) |

Development is decisively significant for REVERSAL/EXHAUSTION at ALL 3 horizons — a cleaner, more consistent development-block signature than the MNQ version (which faded by 15m). Validation stays correctly (reversal-)signed at every horizon with no sign flip, but does not clear significance anywhere (closest p=0.12). This is a genuinely cross-instrument-corroborating shape: both MNQ and XAU/USD independently show a decisive development-block reversal effect for this exact construction, both fading (without flipping sign here) in validation — informative context, not escalated into anything stronger since neither instrument's own validation block clears significance.

## 4. Realistic-cost check (5-minute horizon, fade direction), net of the corpus's own real bid/ask spread

`scripts/xauusd_volume_accelerating_momentum_burst_cost_check.py`, per the OHLC-refocused-search synthesis's own suggested next step (v22.281):

| Block | n | Gross mean (price units) | Gross p | Mean entry spread | Net-of-cost mean | Net-of-cost p | Win rate |
|---|---|---|---|---|---|---|---|
| Development | 20,340 | +0.07711 | 0.0000 (SIG) | 0.39622 | **−0.31911** | **0.0000 (SIGNIFICANT NEGATIVE)** | 36.3% |
| Validation | 20,917 | +0.03183 | 0.0800 (ns) | 0.43796 | **−0.40613** | **0.0000 (SIGNIFICANT NEGATIVE)** | 36.5% |

The mean entry-bar spread (0.40-0.44 price units) is roughly 5× LARGER than the gross edge, driving net-of-cost mean significantly NEGATIVE in both blocks (p=0.0000 in both — decisively so even in validation, where the gross effect itself was not significant). **This is a fourth confirmed instance of the same endogenous-cost failure mode already identified in this program** (spread-spike-direction, v22.156; weekend Judas swing, v22.246-247; conviction bar, v22.267): a construction defined by an unusual, "accelerating" burst is mechanically likely to coincide with exactly the fast-moving conditions where the real spread widens too.

## 5. Classification

**Statistical existence (Questions A/B): MARGINAL, unchanged** — a real, decisive development-block effect with full sign consistency across all 6 cells, that does not survive validation. **Tradability (Question C): REJECTED, decisively** — net of the real spread, significantly negative in both blocks. Does not alter MNQ's own MARGINAL classification (v22.275), which stands independently (MNQ has no real-spread cost data to run the equivalent check, only the disclosed flat cost convention).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
