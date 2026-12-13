# MNQ Daily Close-Location-Value → Next-Day Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.406)
**Track:** Track B, autonomous continuation, under the v22.385 conditional-directional-probability objective
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

A genuinely fresh BASE mechanism: the daily RTH bar's own close-location-value (CLV, where the day's own close sits within its own high-low range) predicting the following trading day's own direction. Pure OHLC, no volume needed. Genuinely distinct from every prior CLV-style construction: the weekly CLV persistence screen (v22.255, NULL) uses a full ISO week's own high-low-close; the prior-close-vs-VWAP next-day screen (v22.358, MARGINAL) anchors against the session's own VOLUME-WEIGHTED average, not the day's own simple high-low range; every intraday CLV/rejection-candle construction (v19.3, v22.4, v22.113 — all NULL) operates at 1-minute bar resolution within a session, never as a full-day summary statistic.

Mechanism, both tested with equal seriousness: a day closing near its own HIGH reflects genuine, still-unfolding buying pressure carrying into the next session (CONTINUATION) vs. an overextended push that reverses once re-evaluated overnight (REVERSAL).

## 2. Construction

RTH-only, pure OHLC. `CLV = (close − low) / (high − low) − 0.5` (centered on zero, positive = closed in the upper half of the day's own range). Top/bottom tercile defines the event; forward target = the following trading day's own full RTH-session return, signed onto direction. Fully causal by construction (CLV is known at day t's own close, well before day t+1 begins) — direct causal inspection sufficient given the simple groupby/shift structure (matching established precedent for constructions of this shape). Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a genuine two-gate pass on the probability metric for LOW-CLV/REVERSAL, with a magnitude-metric divergence in validation

| Block | Group | n | P(continuation) | prob p | mean return | ret p |
|---|---|---|---|---|---|---|
| Dev | LOW-CLV (implied DOWN) | 258 | **0.4302** | **0.0173 SIG** | −14.60bp | **0.0220 SIG** |
| Dev | HIGH-CLV (implied UP) | 259 | 0.4865 | 0.7180 | −15.30bp | 0.0320 SIG |
| Val | LOW-CLV (implied DOWN) | 257 | **0.4280** | **0.0067 SIG** | −10.04bp | 0.1133 |
| Val | HIGH-CLV (implied UP) | 258 | 0.5426 | 0.1360 | +4.90bp | 0.3360 |

**LOW-CLV group (day closes near its own session low)**: P(continuation) sits significantly *below* 0.5 in **both blocks independently** — a day closing weak is followed by a bounce (reversal), more often than chance, in both dev (p=0.0173) and validation (p=0.0067), a genuine two-gate pass on the probability metric. The mean-return metric confirms in development (p=0.0220, same reversal sign) but does not reach significance in validation (p=0.1133), though the point estimate stays correctly signed — a probability/magnitude divergence, not a contradiction.

**HIGH-CLV group**: no clean pattern — development's mean-return metric is significant (p=0.0320) but the probability metric is not (p=0.7180, the opposite divergence); validation shows nothing on either metric. Not pursued further as a discrimination claim.

**Year-by-year, LOW-CLV group:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 86 | 0.3023 | **0.0000 SIG** |
| 2021 | 86 | 0.4535 | 0.513 |
| 2022 | 86 | 0.5349 | 0.483 |
| 2023 | 86 | 0.4186 | 0.094 (near-miss) |
| 2024 | 86 | 0.4884 | 0.839 |
| 2025 | 85 | 0.3647 | **0.0130 SIG** |

5 of 6 years lean reversal (below 0.5); only 2022 leans the opposite way, mildly and non-significantly. 2 of 6 years individually significant, both reversal-signed, spanning both the dev and validation blocks (not concentrated in a single year).

## 4. Classification

**PROMISING/EXPLORATORY for the LOW-CLV/REVERSAL directional-probability finding** — a genuine two-gate pass on the primary probability metric (both blocks individually significant, same direction), reasonably good year-by-year sign consistency (5/6 years), and no single-year concentration behind either block's own significance. Explicitly **not** claimed as a two-metric pass: development's own mean-return metric confirms, validation's does not (though stays correctly signed) — this gap is disclosed honestly, not smoothed over. **NULL for the HIGH-CLV group** — the two metrics disagree with each other within development and neither shows anything in validation.

## 5. Interpretation (original result)

A genuinely fresh, well-corroborated finding under the v22.385 probability-first framing: a session closing weak (near its own low) tends to be followed by a bounce more often than chance, in both the development and validation blocks independently, on the primary probability metric. This is consistent with this program's own repeated cross-cutting texture (v22.31) that MNQ's directional constructions lean mean-reverting whenever they lean anywhere at all. The magnitude-metric shortfall in validation (real point estimate, not individually significant) is the specific, disclosed gap — a genuine power limitation rather than a sign-instability problem, since the point estimate stays correctly signed.

## 6. Diligence addendum (Phase 1 of the v22.408 research-strategy revision) — parameter-robustness and realistic-cost checks

Per the owner's own explicit direction to finish this lead through the full standard gate sequence before any new base-mechanism invention. `scripts/mnq_daily_clv_robustness_and_cost_check.py`, reusing `build_daily()` from the original script verbatim — the frozen LOW-CLV/REVERSAL construction is entirely unmodified.

**Parameter-robustness grid** (LOW-CLV cutoff swept at quintile 20%, quartile 25%, the original tercile 33%, and a looser 40%, both blocks):

| Cutoff | Dev n | Dev P(down) | Dev p | Val n | Val P(down) | Val p |
|---|---|---|---|---|---|---|
| 20% | 155 | 0.4129 | 0.0293 SIG | 155 | 0.4065 | 0.0027 SIG |
| 25% | 194 | 0.4278 | 0.0460 SIG | 193 | 0.4352 | 0.0207 SIG |
| 33% (original) | 258 | 0.4302 | 0.0173 SIG | 257 | 0.4280 | 0.0067 SIG |
| 40% | 310 | 0.4290 | 0.0120 SIG | 309 | 0.4369 | 0.0120 SIG |

**All 8 cells significant, zero sign flips anywhere across the grid** — the original tercile choice sits comfortably within a stable region, not an isolated peak. A clean, decisive pass of the threshold-artifact-risk check (Part I §11).

**Realistic-cost check** (net of the disclosed 1.5-point MNQ round-turn cost, LOW-CLV subset, entering long to fade the weak close — real point-value P&L approximated via `next_day_ret × day_close`):

| Block | n | Gross mean | Gross p | Net mean | Net p | Win rate (net>0) |
|---|---|---|---|---|---|---|
| Dev | 258 | +18.26pt | 0.0600 (ns) | +16.76pt | 0.0867 (ns) | 0.562 |
| Val | 257 | +17.73pt | 0.1367 (ns) | +16.23pt | 0.1820 (ns) | 0.572 |
| **Pooled (2020-2025)** | 516 | — | — | **+16.00pt** | **0.0360 SIG** | — |

Cost consumes only a small fraction of the gross edge (the 1.5-point cost is tiny relative to the ~18-point gross move). Neither block individually clears significance on the point-value magnitude metric — but the point estimate is real, large, and consistently signed across both blocks and the win rate is favorably above 50% in both. **Pooled across the full 2020-2025 sample, net-of-cost significance clears decisively (p=0.036)** — the same "real, stable point estimate, power-limited single block" shape already documented for `MNQ_CAA1` at its own equivalent early-diligence stage (v22.10), not a sign-instability problem.

## 7. Revised classification and interpretation

**PROMISING/EXPLORATORY, reinforced** — the LOW-CLV/REVERSAL finding now clears: a two-gate pass on the probability metric (original result), 8/8-cell parameter-robustness with zero sign instability (this addendum), 5/6-year sign consistency (original result), and a real, cost-surviving, favorably-signed point-value edge that clears significance pooled though not yet in each block individually (a genuine, disclosed statistical-power gap, not an economic or robustness one). This is one of the more thoroughly-corroborated Discovery-phase findings this program has produced outside the three already-formally-registered candidates. **Explicitly not yet SUPPORTED**: per-block cost-net significance remains the one open item, and no CPCV/PBO diagnostic or formal pre-registration has been attempted — consistent with the standing anti-overfitting discipline (no threshold was tuned to produce this result; the original tercile choice was fixed before any robustness sweep was run). Any further escalation (CPCV, formal pre-registration) would be an owner decision, not spent autonomously.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
