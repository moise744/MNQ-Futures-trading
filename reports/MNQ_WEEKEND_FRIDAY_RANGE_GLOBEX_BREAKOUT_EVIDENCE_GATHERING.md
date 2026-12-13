# MNQ Weekend Friday-Range/Globex-Breakout Fade — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.249)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

The "weekend Judas swing" construction just tested on XAU/USD (v22.246-247, MARGINAL statistical existence, REJECTED on realistic cost specifically due to XAU/USD's own structurally wide Monday-reopen spread) — applied fresh to MNQ. Built independently, no assumption of transfer. MNQ lacks real bid/ask spread data in this corpus (OHLCV only) — this sidesteps the exact mechanism that rejected the XAU/USD version (an endogenously elevated entry-bar spread), so this specifically tests the underlying mechanism's own gross statistical existence on a different instrument with a genuinely different (and, per this program's own disclosed 1.5-point convention, much smaller and non-endogenous) cost structure.

**Mechanism, named loser, both tested equally**, the same account as the XAU/USD version: FADE (Sunday evening's own thin Globex reopen sweeps stops resting just beyond Friday's own RTH range before deeper Monday RTH liquidity takes the other side) vs. CONTINUATION (a genuine weekend information move that the market continues pricing in).

## 2. Construction

`scripts/mnq_weekend_friday_range_globex_breakout_evidence_gathering.py`. Friday's own RTH (09:30-16:00 ET) high/low as the reference; breakout = the first bar in the following "weekend Globex" window (Sunday 18:00 ET reopen through Monday's own RTH open 09:30 ET) whose own close breaks that range; forward return signed onto the FADE direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Pooled result — a genuine sign flip between blocks, unlike the XAU/USD version

| Block | Horizon | n | mean_signed_ret (FADE) | p |
|---|---|---|---|---|
| Development | 15m | 113 | −0.000273 | 0.4040 (continuation-leaning, ns) |
| Development | 30m | 113 | −0.000391 | 0.5573 (continuation-leaning, ns) |
| Development | 60m | 113 | −0.000550 | 0.2573 (continuation-leaning, ns) |
| Validation | 15m | 99 | +0.000070 | 0.6340 (fade-leaning, ns) |
| Validation | 30m | 99 | +0.000464 | **0.0000 (SIGNIFICANT, fade)** |
| Validation | 60m | 99 | +0.000535 | **0.0000 (SIGNIFICANT, fade)** |

Unlike the XAU/USD version (both blocks near-miss, same-signed fade), development here leans the OPPOSITE direction (continuation, though not significant) while validation is decisively significant in the fade direction — precisely the dev-insignificant-or-opposite/validation-significant asymmetry Part I §10 flags for immediate escalation before drawing any conclusion.

## 4. Year-by-year replication — confirms genuine instability, not a near-miss

| Year | n | mean | p |
|---|---|---|---|
| 2020 | 38 | −0.001866 | **0.0000 (SIGNIFICANT, CONTINUATION)** |
| 2021 | 42 | −0.000035 | 0.6493 (continuation) |
| 2022 | 33 | +0.000310 | 0.1600 (fade) |
| 2023 | 28 | +0.000070 | 0.4720 (fade) |
| 2024 | 32 | +0.000392 | **0.0187 (SIGNIFICANT, fade)** |
| 2025 | 39 | +0.000986 | **0.0000 (SIGNIFICANT, fade)** |

**2020 is significantly CONTINUATION — the opposite sign from 2024/2025's own significant FADE.** This is not a near-miss with quiet years around it (the XAU/USD version's own shape) — it is genuine sign instability, with the pooled validation-block significance tracing substantially to 2024-2025 specifically (2023 itself is not significant), and the pooled development non-significance masking a real, significant, oppositely-signed effect in 2020. Matches the "pooled significance concentrates in and flips across a subset of years" pattern this program has repeatedly calibrated against (v19.30's own placebo diagnostic).

## 5. Classification

**NULL.** The weekend Judas-swing mechanism does not generalize to MNQ in any stable form — genuine sign instability across years, not merely lower statistical power. Does not alter `XAUUSD_ARLB1`'s own classification or the weekend-XAU screen's own MARGINAL/cost-rejected classification, both of which stand on their own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
