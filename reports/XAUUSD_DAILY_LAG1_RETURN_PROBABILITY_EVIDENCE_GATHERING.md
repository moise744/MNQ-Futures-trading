# XAU/USD Daily Lag-1 Return Continuation — Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.393)
**Track:** Track B, autonomous continuation, under the owner's own v22.385 refined objective (conditional directional probability as primary output, no thresholds/entries/stops/filters).
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC ledger, 1/60 used, unaffected). `XAUUSD_ARLB1` remains ARTIFACT, entirely untouched.

## 1. Motivation

The simplest possible daily-resolution construction never yet tested on gold: yesterday's own NY-session return predicting today's own NY-session return (a plain lag-1 daily autocorrelation). Distinct from the already-tested week-over-week return persistence screen (v22.243, NULL, weekly not daily resolution). Mirrors MNQ's own already-tested daily lag-1 screen (v22.364, MARGINAL for REVERSAL) as an independent cross-instrument test — no assumption of transfer (Part I §2/§22).

Uses only the already-established, causally-uncomplicated NY-session infrastructure (`build_ny_session`) — no tokyo/london same-date pairing of any kind, so the v22.373 causal-safety concern does not apply.

## 2. Construction

NY-session-only. `yesterday_direction` = sign of the prior NY trading day's own full-session (open-to-close) return; target = sign of today's own NY full-session return. Primary output: P(today's direction matches yesterday's direction) tested against a null of 0.5 via block-bootstrap on the binary match indicator. CONTINUATION vs. REVERSAL tested with equal seriousness, no direction assumed in advance.

## 3. Result

| Block | n | P(continuation) | 95% CI | p (vs 0.5) | mean signed return | p (return) |
|---|---|---|---|---|---|---|
| Dev (2020-2022) | 775 | 0.506 | [0.471, 0.541] | 0.7147 | +0.000227 | 0.4013 |
| Val (2023-2025) | 774 | 0.491 | [0.456, 0.526] | 0.6153 | -0.000367 | 0.1607 |

**Year-by-year:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 259 | 0.541 | 0.1960 |
| 2021 | 258 | 0.488 | 0.6620 |
| 2022 | 258 | 0.488 | 0.8207 |
| 2023 | 257 | 0.498 | 0.8887 |
| 2024 | 259 | 0.486 | 0.6140 |
| 2025 | 258 | 0.488 | 0.7200 |

## 4. Classification

**NULL.** P(continuation) sits within a percentage point or two of exactly 50% in both blocks and in every individual year (range 0.486-0.541) — no cell approaches significance, no sign consistency across years, no dev/validation asymmetry to escalate.

## 5. Interpretation

Contrasts with MNQ's own already-tested identical construction (v22.364, MARGINAL, decisive development-block REVERSAL at p=0.0067 that faded but stayed correctly signed in validation). XAU/USD shows no comparable lean in either direction at daily resolution — a genuinely informative cross-instrument non-replication, not merely a weaker version of MNQ's own finding (MNQ's dev p=0.0067 vs. XAU's dev p=0.7147, an order of magnitude apart). Gold's own daily-close-to-close return structure appears close to a pure random walk at this simplest possible lag-1 framing, unlike MNQ's own mild mean-reverting texture (v22.31).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
