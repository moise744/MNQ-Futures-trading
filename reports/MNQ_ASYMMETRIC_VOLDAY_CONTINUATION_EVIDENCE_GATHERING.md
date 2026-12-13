# MNQ Asymmetric Volatility-Day × Direction Interaction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.203)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

An asymmetric volatility-regime × direction interaction: does yesterday's own realized volatility (a different metric from range) combined with yesterday's own net direction predict today's own continuation or reversal — asking specifically whether a HIGH-VOLATILITY DOWN day behaves differently from a HIGH-VOLATILITY UP day. Distinct from the already-tested symmetric leverage effect (v22.39, magnitude-only) and skewness-regime conditioning (v19.23, contradicted).

**Mechanism, named loser, all four cells tested with equal seriousness, no asymmetry assumed in advance**: HIGH-VOL-DOWN could predict CONTINUATION (forced deleveraging begets further selling) or REVERSAL (capitulation low, oversold bounce). HIGH-VOL-UP could predict CONTINUATION (genuine momentum/FOMO) or REVERSAL (blow-off top, exhaustion).

## 2. Construction

`scripts/mnq_asymmetric_volday_continuation_evidence_gathering.py`. RTH-only, pure OHLC. Yesterday's own realized volatility (std of 1-min RTH log returns) causally terciled; yesterday's own full-session direction; four groups (HIGH/LOW-VOL × UP/DOWN); target = today's own full-session return, signed onto yesterday's own direction.

## 3. Pooled result

| Block | Group | n | mean | p | Lean |
|---|---|---|---|---|---|
| Development | High-vol up | 122 | −0.001685 | 0.072 | Reversal (ns) |
| Development | High-vol down | 136 | −0.001540 | 0.083 | Reversal (ns) |
| Development | Low-vol up | 168 | −0.000168 | 0.877 | Reversal (ns) |
| Development | Low-vol down | 90 | −0.001246 | 0.166 | Reversal (ns) |
| Validation | High-vol up | 125 | +0.001225 | 0.161 | Continuation (ns) |
| Validation | High-vol down | 133 | **−0.002059** | **0.0413** | **Reversal (SIG)** |
| Validation | Low-vol up | 163 | −0.000534 | 0.285 | Reversal (ns) |
| Validation | Low-vol down | 95 | +0.000755 | 0.241 | Continuation (ns) |

The HIGH-VOL-DOWN cell shows the exact dev-insignificant/validation-significant same-sign asymmetry Part I §10 flags as suspicious (dev p=0.083, validation p=0.0413, both reversal-leaning) — escalated immediately to a year-by-year check before any conclusion, per that section's own standing requirement. The HIGH-VOL-UP cell shows no consistency (dev reversal-leaning ns, validation continuation-leaning ns) and is not pursued further.

## 4. Year-by-year replication (HIGH-VOL-DOWN cell)

| Year | n | mean_signed | p | Lean |
|---|---|---|---|---|
| 2020 | 42 | −0.004766 | **0.0033** | Reversal (SIG) |
| 2021 | 40 | −0.001914 | 0.065 | Reversal |
| 2022 | 51 | +0.001443 | 0.490 | Continuation (dissent) |
| 2023 | 41 | −0.001494 | 0.266 | Reversal |
| 2024 | 47 | −0.000472 | 0.675 | Reversal |
| 2025 | 46 | −0.004630 | **0.0367** | Reversal (SIG) |

**5 of 6 years lean reversal (capitulation-bounce), only 2022 dissents (weakly, ns), 2 of 6 individually significant** — a reasonably good replication, not concentrated in a single unusual year, though not as clean as this program's own best (6/6-year) candidates.

## 5. Classification

**MARGINAL for the HIGH-VOL-DOWN capitulation-bounce account.** A mechanistically sensible, moderately-replicated finding (5/6 years same-signed) — but does not clear the full two-gate standard on its own (development's own pooled cell is a near-miss, not significant), and is consistent with the staleness gate's own caution (Part II §II.7) that a widely-known "buy the capitulation low" pattern should be expected to carry limited edge in a modern, competitive market. **NULL for HIGH-VOL-UP** — no consistency between blocks.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
