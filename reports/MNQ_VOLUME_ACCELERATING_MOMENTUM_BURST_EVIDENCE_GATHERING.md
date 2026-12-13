# MNQ Volume-Accelerating Momentum Burst — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.274)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **MARGINAL — a real, well-powered development-block effect that fades in validation.**

## 1. Motivation

A genuinely fresh, OHLC+volume-native combination: a 3-bar same-direction streak in which volume also STRICTLY INCREASES bar-over-bar (a "volume-accelerating momentum burst"). Distinct from plain streak persistence (v19.2, no volume condition), the causal in-progress streak-shape screen (v22.118, NULL, body-size shape not volume), and the already-BLOCKED `MNQ_SMBR1` (v22.76/v22.100, monotonic body SIZE, a confirmed retrospective-lookahead flaw). **This construction is deliberately designed to avoid that exact trap**: it fires at the first bar where the 3-bar pattern (direction AND volume ordering) already fully qualifies, using only that bar and the two bars strictly before it — genuinely causal by construction, the same discipline already verified for v22.118.

**Mechanism, both tested equally**: CONTINUATION (rising volume alongside a persisting move reflects a genuine, still-building participation surge) vs. EXHAUSTION (an accelerating volume burst reflects a climactic, late-stage rush that consumes available counterparty liquidity and reverses).

## 2. Construction

`scripts/mnq_volume_accelerating_momentum_burst_evidence_gathering.py`. RTH-only, OHLC+volume. Event fires at bar i (same trading day only) when sign(close−open) matches at bars i, i−1, i−2 (all nonzero, same sign) AND volume[i] > volume[i−1] > volume[i−2]. Forward return from bar i's own close, signed onto the streak's own direction, 5/10/15-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 16,204 | −0.000048 | **0.0007 (SIG, reversal)** |
| Development | 10m | 16,203 | −0.000052 | **0.0047 (SIG, reversal)** |
| Development | 15m | 16,202 | −0.000015 | 0.5080 (ns, reversal) |
| Validation | 5m | 16,372 | −0.000009 | 0.3547 (ns, reversal) |
| Validation | 10m | 16,372 | +0.000001 | 0.9100 (ns, continuation) |
| Validation | 15m | 16,370 | +0.000007 | 0.7433 (ns, continuation) |

Development is decisively significant for REVERSAL/EXHAUSTION at 5m and 10m on a very large, well-powered sample (n≈16,200), fading to non-significant by 15m. Validation shows no significant cell anywhere, with the point estimate drifting from a weak reversal lean at 5m to a weak continuation lean by 10m/15m — a fade that also mildly changes sign at longer horizons, the classic "real dev effect, doesn't survive validation" shape this program has documented repeatedly.

## 4. Classification

**MARGINAL** — a real, statistically decisive development-block effect (on one of the largest samples in the Track B search so far) that does not survive validation. Not escalated to year-by-year replication (validation shows no near-miss significant cell in the same direction, so the standard escalation trigger, Part I §10, does not apply).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
