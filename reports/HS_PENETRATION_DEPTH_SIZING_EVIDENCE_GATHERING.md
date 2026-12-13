# H_S — Penetration-Depth Position Sizing (Discovery-Phase Note)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.421).
**Status:** Owner-directed continuation of the risk-management focus. Stage 2 sizing-side
diagnostic on top of H_S's own current combined standing design (volatility-regime FILTER,
v22.419, + breakeven-stop-ratchet @ 1.0x ATR, v22.420). H_S's own entry signal entirely
unmodified. Not logged against any variant budget.

## 1. Motivation

A genuinely fresh dimension never tested as a SIZING variable: how far below the prior
session's own Value Area Low the breakdown close sits, normalized by entry-time ATR
("penetration depth"). Distinct from the already-tested (and never-improved-on) penetration-
scaled STOP width in `PHASE8_...md`, which used this same observable for a different purpose.
Both a "deeper penetration = stronger, more informative dislocation" account and a "deeper
penetration = more genuine, sustained breakdown, less reliable reversion" account tested with
equal seriousness.

## 2. Construction

Causal trailing rolling median of penetration depth (60-signal window, matching the same
discipline already used for the volatility filter) classifies each FILTER-population signal as
DEEP or SHALLOW penetration relative to its own recent history, never a whole-sample statistic.
Verified via a hand-built boundary case before trusting real data.

## 3. Result

| Group | n | Win rate | Mean $/trade | Total $ | Max drawdown | Significance |
|---|---|---|---|---|---|---|
| DEEP penetration | 35 | 62.9% | +$255.53 | +$8,943.43 | −$4,217.79 | p=0.0560 |
| SHALLOW penetration | 51 | 58.8% | +$264.22 | +$13,475.45 | **−$2,418.93** | p=0.0150 |

Mean $/trade is essentially identical between the two groups (+$255.53 vs. +$264.22) — this is
**not** a clean discrimination like the volatility filter, where HIGH-vol trades were themselves
mildly losing on average. Both groups are individually real, profitable populations. The real
difference is in the tail: DEEP penetration carries meaningfully worse drawdown, concentrated in
2022 (H_S's own only losing year: DEEP=−$3,971.29 vs. SHALLOW=+$686.07 that same year).

**Testing this as a risk lever (SIZE-DOWN 0.5x or SKIP on DEEP-penetration trades, on top of the
already-adopted combined design)**:

| Variant | n | Total $ | Max drawdown | Losing months |
|---|---|---|---|---|
| BASELINE (combined design, no penetration adjustment) | 86 | +$22,418.88 | −$5,342.16 | 24.3% |
| SIZE-DOWN 0.5x on DEEP | 86 | +$17,947.16 (−20%) | −$3,541.83 (−34%) | 21.6% |
| SKIP DEEP entirely | 51 | +$13,475.45 (−40%) | −$2,418.93 (−55%) | 24.1% |

## 4. Interpretation

**Unlike the volatility-regime filter and the breakeven stop, this is a genuine risk/return
TRADE-OFF, not a free improvement on both axes.** Both size-down and skip variants meaningfully
reduce drawdown but give up proportionally more total return doing it — the opposite of what the
prior two levers achieved (higher return AND lower risk simultaneously). This does not clear the
bar this session's own two adopted levers set.

**Classified as a disclosed, honest non-recommendation** — not escalated into a third standing
design change. Preserved as valid research: an owner who specifically wants to reduce 2022-style
stress-year tail risk further, even at some cost to total return, has this as a documented,
optional additional lever, but it is not adopted as part of H_S's own standing execution design.
The much cleaner risk-management gains from the volatility filter and breakeven stop already
account for most of the achievable improvement on this specific strategy.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget.
