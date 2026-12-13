# XAU/USD Doji-Cluster Breakout — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.273)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

The Doji-cluster-breakout construction just tested on MNQ (v22.273, MARGINAL — a moderately-replicated continuation effect after escalation), applied fresh to XAU/USD's own NY session. Built and parameterized entirely independently, no assumption of transfer.

**Mechanism, both tested equally**: CONTINUATION (a cluster of indecision bars reflects a genuine buyer/seller standoff; the breakout resolves it and momentum carries through) vs. REVERSAL (the breakout is a false resolution on the cluster's own thin liquidity, reverting once absorbed).

## 2. Construction

`scripts/xauusd_doji_cluster_breakout_evidence_gathering.py`. NY-session-only, pure OHLC. Doji bar: |close−open|/(high−low) ≤ 0.15. Cluster = 3+ consecutive such bars (same-day only). Breakout = first subsequent bar closing beyond the cluster's own high/low. Forward return signed onto breakout direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 1,092 | −0.000030 | 0.3193 (ns, reversal) |
| Development | 10m | 1,092 | −0.000040 | 0.2513 (ns, reversal) |
| Development | 15m | 1,092 | −0.000031 | 0.4693 (ns, reversal) |
| Validation | 5m | 949 | +0.000027 | 0.3727 (ns, continuation) |
| Validation | 10m | 949 | +0.000055 | 0.0980 (ns, continuation) |
| Validation | 15m | 949 | +0.000080 | 0.0693 (ns, continuation) |

No cell approaches significance in either block. Development leans reversal at every horizon; validation leans continuation at every horizon (two near-misses at 10/15m) — a sign flip, not the same-sign dev-insignificant/validation-significant asymmetry that would trigger escalation. Does not mirror MNQ's own moderately-replicated continuation finding.

## 4. Classification

**NULL** — no significant, replicated directional tendency on XAU/USD. Does not alter MNQ's own MARGINAL classification (v22.273), which stands on its own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
