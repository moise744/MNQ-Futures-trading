# MNQ Doji-Cluster Breakout — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.272)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **MARGINAL — a real but incompletely-replicated continuation lean, escalated per Part I §10.**

## 1. Motivation

A genuinely fresh candle-based construction: a cluster of consecutive "Doji"-style indecision bars (a small body relative to the bar's own total range, WITHOUT the one-sided-wick requirement of a rejection candle) followed by a breakout. Distinct from the rejection candle (v19.3, NULL, requires a large one-sided wick), range compression (v19.4, MARGINAL, a rolling-percentile range threshold, not per-bar body shape), NR7 (v22.83/84, NULL, range not shape), and the inside day (v22.268/269, NULL, containment not shape).

**Mechanism, both tested equally**: CONTINUATION (a cluster of indecision bars reflects a genuine buyer/seller standoff; the eventual breakout resolves it and momentum carries through) vs. REVERSAL (the breakout is a false resolution on the cluster's own thin liquidity, reverting once absorbed).

## 2. Construction

`scripts/mnq_doji_cluster_breakout_evidence_gathering.py`. RTH-only, pure OHLC. A Doji-style bar: |close−open|/(high−low) ≤ 0.15. A cluster = 3 or more consecutive such bars (same-day only). Breakout = first subsequent bar closing beyond the cluster's own high/low. Forward return signed onto breakout direction, 5/10/15-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Pooled result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 908 | −0.000005 | 0.8527 (ns, reversal) |
| Development | 10m | 908 | −0.000059 | 0.4827 (ns, reversal) |
| Development | 15m | 908 | +0.000101 | 0.3033 (ns, continuation) |
| Validation | 5m | 885 | +0.000024 | 0.3973 (ns, continuation) |
| Validation | 10m | 885 | +0.000095 | **0.0333 (SIG, continuation)** |
| Validation | 15m | 885 | +0.000188 | **0.0100 (SIG, continuation)** |

Development shows no significant cell anywhere (mixed sign across horizons); validation is significant at 10m/15m for CONTINUATION. Per Part I §10, this dev-insignificant/validation-significant asymmetry requires immediate escalation to a year-by-year check before any conclusion is drawn.

## 4. Year-by-year replication (15-minute horizon)

`scripts/mnq_doji_cluster_breakout_replication_by_year.py`:

| Year | n | mean | p |
|---|---|---|---|
| 2020 | 301 | −0.000066 | 0.8033 (ns, reversal) |
| 2021 | 323 | −0.000017 | 0.6840 (ns, reversal) |
| 2022 | 284 | +0.000413 | **0.0000 (SIG, continuation)** |
| 2023 | 241 | −0.000010 | 0.8973 (ns, reversal) |
| 2024 | 333 | +0.000147 | **0.0107 (SIG, continuation)** |
| 2025 | 311 | +0.000386 | **0.0073 (SIG, continuation)** |

3 of 6 years (2022, 2024, 2025) individually significant, all CONTINUATION-signed — no individually significant year contradicts. The other 3 years (2020, 2021, 2023) lean reversal but are far from significant. This is not the "pooled significance traces to one unusual year" pattern (v19.30's own calibration) — the significant years are spread across both the development block (2022) and the validation block (2024, 2025), not concentrated in a single year. It also does not show full 6/6 sign consistency (the earlier 3 years lean the opposite way, non-significantly).

## 5. Realistic-cost check (15-minute horizon), net of the disclosed 1.5-point MNQ round-turn cost

`scripts/mnq_doji_cluster_breakout_cost_check.py`, per the OHLC-refocused-search synthesis's own suggested next step (v22.281):

| Block | n | Gross mean (pts) | Gross p | Net-of-cost mean (pts) | Net-of-cost p | Win rate |
|---|---|---|---|---|---|---|
| Development | 908 | +1.677 | 0.1927 (ns) | +0.177 | 0.9047 (ns) | 45.4% |
| Validation | 885 | +3.963 | **0.0080 (SIG)** | +2.463 | 0.1127 (ns) | 50.1% |

Development does not even clear GROSS significance at the point-value level (weaker here than the log-return test in §3, a reasonable divergence given point returns and log returns weight large/small moves differently). Validation's own gross edge is real and significant, but the disclosed 1.5-point cost consumes over a third of it, and net-of-cost significance is lost (p=0.1127) — a genuine power limitation at this sample size (n=885), not a sign-instability problem, but a materially weaker cost-survivability picture than `MNQ_CAA1`'s own equivalent check (which cleared gross significance in both blocks individually).

## 6. Classification

**MARGINAL** — a real, moderately-replicated continuation effect (3 independently significant years, none contradicting significantly) that nonetheless does not clear the pooled two-gate standard (development pooled is not significant, diluted by the 2020/2021 reversal-leaning years mixing with 2022's own strong continuation signal), and does not clear cost-net significance in either block. Not escalated further this session.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
