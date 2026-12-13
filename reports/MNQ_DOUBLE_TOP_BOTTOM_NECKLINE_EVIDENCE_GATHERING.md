# MNQ Double Top/Bottom Neckline Break — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.184)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

The classical double-top/double-bottom reversal pattern and its own neckline break. Genuinely distinct geometric condition from both the converging-triangle (v22.178, NULL) and expanding-wedge (v22.179-183, MARGINAL but economically thin) screens — neither of those required approximately *equal* swing extremes, the defining feature of this classical pattern.

**Mechanism, named loser, both tested equally**: REVERSAL (the classical prediction — a double top reflects a level twice rejected by genuine two-sided interest; the neckline break confirms it) vs. CONTINUATION (a "double top" could reflect genuine, still-strong resistance the market probes twice before finally breaking through it, with neckline-break traders disadvantaged if the level was never a real reversal signal).

## 2. Construction

`scripts/mnq_double_top_bottom_neckline_evidence_gathering.py`. Reuses the identical K=3 fractal swing detection verbatim. A double-top candidate = the two most recently confirmed swing highs within 0.15% of price of each other (a threshold chosen fresh, independent of any result); neckline = the most recently confirmed swing low before the second high. Event fires on the first close beyond the neckline; forward return signed onto the *predicted reversal* direction (positive = classical prediction confirmed).

## 3. Result

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Development (2020-2022) | 17,087 | −0.000023 (p=0.0267, SIG) | −0.000022 (p=0.199) | −0.000037 (p=0.064) |
| Validation (2023-2025) | 17,529 | −0.000003 (p=0.813) | −0.000019 (p=0.202) | −0.000003 (p=0.874) |

Development shows one weak, small-magnitude significant cell (5m) — with the *opposite* sign from the classical reversal prediction (continuation) — that does not hold at 10m/15m within the same block. Validation shows essentially no effect at any horizon.

## 4. Classification

**NULL.** Consistent with the staleness gate (Part II §II.7) for another widely-known classical chart pattern. The classical reversal prediction is not supported; if anything the weak, non-replicating development signal leans the opposite way.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
