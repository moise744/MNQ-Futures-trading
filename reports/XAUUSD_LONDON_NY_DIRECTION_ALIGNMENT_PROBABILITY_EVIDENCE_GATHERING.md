# XAU/USD London/NY Session Direction Alignment — Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.393)
**Track:** Track B, autonomous continuation, under the owner's own v22.385 refined objective (conditional directional probability as primary output, no thresholds/entries/stops/filters). **First XAU/USD screen since the v22.373 critical lookahead-bug discovery.**
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC ledger, 1/60 used, unaffected). `XAUUSD_ARLB1` remains ARTIFACT, entirely untouched and not resurrected by this genuinely new screen.

## 1. Motivation

Built and parameterized entirely fresh, no assumption any MNQ result transfers (Part I §2/§22). A genuinely fresh session-alignment construction: does the London session's own net direction predict the immediately-following New York session's own net direction, on the same UTC calendar date? Distinct from the already-NULL London-range/NY-breakout screen (v22.70, tests a LEVEL BREAK of London's own range, not a plain directional alignment) and the ARTIFACT'd Asian-range/London-breakout mechanism (v22.373, an entirely different session pair with the confirmed lookahead defect).

## 2. Causal-safety verification (per the standing v22.373/374 discipline)

This construction combines `london` and `new_york` labels on the same `utc_date` — the same shape that proved defective for `tokyo`+`london`. Before trusting any result, a direct timestamp-ordering check was run: for every UTC date, London's own last bar must precede New York's own first bar.

**Result: 2,380 dates checked, 0 violations — PASS.** Unlike Tokyo (whose own local-hour definition straddles the UTC date boundary, causing its own residual same-date fragment to occur chronologically after London/NY), London's own non-overlap window (UTC ~08:00-13:00) and New York's own window (UTC ~13:00-22:00) remain in genuine chronological order on the same UTC date. This construction is causally valid.

## 3. Construction

`london_direction` = sign of the log return from London's own first to last bar on a given UTC date; target = sign of the log return from New York's own first to last bar on the same UTC date. Primary output: P(NY direction matches London direction) vs. null 0.5. CONTINUATION vs. EXHAUSTION/REVERSAL tested with equal seriousness.

## 4. Result

| Block | n | P(continuation) | p (vs 0.5) | mean signed return | p (return) |
|---|---|---|---|---|---|
| Dev | 774 | 0.527 | 0.1780 | +0.000319 | 0.2320 |
| Val | 774 | 0.499 | 1.0000 | +0.000195 | 0.4147 |

**Year-by-year:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 258 | 0.488 | 0.6507 |
| 2021 | 258 | 0.539 | 0.3347 |
| 2022 | 258 | 0.554 | 0.1127 |
| 2023 | 257 | 0.494 | 0.7780 |
| 2024 | 259 | 0.510 | 0.8160 |
| 2025 | 258 | 0.492 | 0.9073 |

## 5. Classification

**NULL.** Development leans mildly toward continuation (not significant); validation sits essentially exactly at chance (P=0.499, p=1.0000). All 6 individual years hover within a narrow 0.49–0.55 band, none approaching significance.

## 6. Interpretation

London's own session-net direction on gold does not carry predictive information for the immediately following New York session — the two sessions behave as roughly independent, consistent with a genuinely efficient handoff between the world's two deepest gold trading centers, in contrast to the (now-known-ARTIFACT) Asian-to-London handoff, which involves a materially larger liquidity discontinuity.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
