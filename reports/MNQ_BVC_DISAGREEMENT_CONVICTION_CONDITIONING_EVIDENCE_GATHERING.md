# MNQ BVC Flow-Price Disagreement — Conviction Conditioning

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.371)
**Track:** Track B, autonomous continuation (order-flow-proxy sequence, third fresh angle this segment)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed. `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

Not a rescue of the already-closed v22.369 disagreement screen (NULL) — that screen found essentially no development-block signal at all in either direction, so this asks a genuinely new, independently-motivated question: does the MAGNITUDE ("conviction") of the estimated flow behind a disagreement event discriminate the outcome, mirroring the already-established "a stronger, more decisive underlying reading is more informative" logic already used for the conviction bar (v22.259/267) and the volume-accelerating momentum burst (v22.275-276).

## 2. Mechanism, both tested equally

HIGH-CONVICTION disagreement (a large, decisively one-sided BVC read despite the printed price moving the other way) should carry more of whatever signal either the PRICE-WINS or FLOW-WINS account (v22.369) implies, if either is real at all; LOW-CONVICTION (a barely one-sided flow classification) should show a weaker or absent effect.

## 3. Construction

Reuses v22.369's own exact disagreement-event population and forward-return construction verbatim. Conviction = `|window_signed_vol|` z-scored (as a ratio) against a trailing 60-trading-day rolling mean of daily-average `|window_signed_vol|`, shifted one day (causal), terciled within each block. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Result

| Block | Tercile | n | Best cell | p |
|---|---|---|---|---|
| Dev | LOW | 1,206 | PRICE-WINS 5m, mean=+0.000047 | **0.0493** |
| Dev | MID | 1,206 | — | all ns |
| Dev | HIGH | 1,207 | — | all ns |
| Val | LOW | 1,448 | PRICE-WINS 5m, mean=−0.000031 | 0.255 (opposite sign from dev LOW) |
| Val | MID | 1,448 | — | all ns |
| Val | HIGH | 1,448 | PRICE-WINS 10m, mean=−0.000086 | 0.098 (near-miss, FLOW-WINS direction) |

One isolated borderline-significant cell (dev LOW-conviction, 5m, p=0.0493) does not hold at 10m/15m within the same subset, and validation's own matching LOW-conviction 5m cell flips sign (not merely fades). Validation's own most encouraging cell (HIGH-conviction, 10m/15m, near-misses favoring FLOW-WINS) has no development-block corroboration in the same tercile (dev HIGH leans the opposite way, non-significantly). No coherent monotonic or consistent ordering across terciles in either block.

## 5. Classification

**NULL for the conviction-discrimination hypothesis.** Conviction does not reliably separate a stronger signal from a weaker one within the already-established unconditioned NULL population; the one isolated significant cell is consistent with noise given the number of cells tested. Does not alter v22.369's own NULL classification, which stands unchanged.

## 6. Interpretation

A third consecutive NULL for a genuinely fresh BVC/VPIN order-flow-proxy sequence angle this segment (following v22.369's flow-price disagreement and v22.370's flow-streak reversal, both also NULL). Order-flow-proxy sequences built on the BVC estimation methodology have now been tried in three genuinely distinct shapes this segment without surfacing a directional signal beyond the already-established magnitude classifiers (VPIN toxicity level, v22.160/291/294-295) — a segment-level pattern worth noting before continuing further BVC-sequence variants.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
