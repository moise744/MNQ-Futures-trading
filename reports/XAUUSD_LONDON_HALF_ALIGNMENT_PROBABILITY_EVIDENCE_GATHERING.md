# XAU/USD London First-Half/Second-Half Direction Alignment — Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.395)
**Track:** Track B, autonomous continuation, under the owner's own v22.385 refined objective (conditional directional probability as primary output, no thresholds/entries/stops/filters).
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC ledger, 1/60 used, unaffected). `XAUUSD_ARLB1` remains ARTIFACT, entirely untouched.

## 1. Motivation

Mirrors MNQ's own just-tested overnight first-half/second-half alignment screen (v22.395, NULL for sign instability) — built and parameterized entirely fresh on XAU/USD's own data, no assumption of transfer (Part I §2/§22). Does the FIRST HALF of the London session (08:00-11:59 London local) carry directional momentum into the SECOND HALF (12:00-15:59 London local)? Distinct from the ARTIFACT'd Asian-range/London-breakout mechanism (v22.373, a cross-session construction with a confirmed lookahead defect), the already-NULL London/NY alignment (v22.393, cross-session), the already-NULL London efficiency screen (v22.202, tests smoothness not alignment), and the already-NULL London sweep-failure-reclaim (v22.55).

**Causal-safety note**: this construction splits a SINGLE session (London) into two sub-windows on the same calendar day using only London-local clock time — no `session_label()` combination of any kind, so the standing v22.373/374 concern (same-UTC-date tokyo+london pairing) does not apply. Fully forward-only by construction.

## 2. Construction

For each UTC calendar date with a genuine London session: `first_half_direction` = sign of the log return from the first to the last bar in [08:00, 12:00) London local; `second_half_direction` = sign of the log return from the first to the last bar in [12:00, 16:00) London local. Primary output: P(second half matches first half's own direction) tested against a null of 0.5 via block-bootstrap on the binary match indicator. CONTINUATION vs. EXHAUSTION/REVERSAL tested with equal seriousness.

## 3. Result

| Block | n | P(continuation) | 95% CI | p (vs 0.5) | mean signed 2nd-half return | p (return) |
|---|---|---|---|---|---|---|
| Dev (2020-2022) | 773 | 0.495 | [0.462, 0.532] | 0.7993 | +0.000163 | 0.4893 |
| Val (2023-2025) | 774 | 0.494 | [0.459, 0.531] | 0.8413 | +0.000010 | 0.9727 |

**Year-by-year:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 257 | 0.467 | 0.3100 |
| 2021 | 258 | 0.484 | 0.5667 |
| 2022 | 258 | 0.535 | 0.2407 |
| 2023 | 257 | 0.482 | 0.5833 |
| 2024 | 259 | 0.541 | 0.2580 |
| 2025 | 258 | 0.457 | 0.2120 |

## 4. Classification

**NULL, decisively.** Both metrics — the probability of continuation and the mean signed second-half return — sit essentially at chance in both blocks (probability range 0.457-0.541 across all 6 years, no cell approaching significance; mean return validation p=0.9727, essentially exactly zero). Unlike MNQ's own equivalent overnight-half screen (v22.395, NULL for sign instability on the effect-size metric), this XAU/USD version shows no instability at all — a clean, uniform absence of intraday-session self-alignment.

## 5. Interpretation

Contrasts informatively with MNQ's own overnight-half result: MNQ showed a genuine (if unstable) mean-return effect despite a chance-level probability, while London's own morning-to-afternoon transition shows neither. Consistent with London being gold's own deepest, most continuously-liquid session (per the already-established Asian-to-London liquidity-discontinuity account, v22.67-69, now ARTIFACT — but the underlying liquidity-depth reasoning about London itself is independent of that bug) — a session with no comparable internal liquidity discontinuity shows no comparable internal momentum-transfer or reversal tendency either.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
