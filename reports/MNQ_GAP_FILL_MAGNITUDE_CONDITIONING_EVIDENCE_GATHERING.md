# MNQ: Does the Gap-Fill Effect Concentrate in Larger Gaps?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.123)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

The already-tested overnight gap-fill candidate (v22.26, MARGINAL: development significant at 5m only, p=0.0040, reversion-leaning; validation stays correctly signed but never significant) has never been conditioned by the gap's own MAGNITUDE. Motivated by the current search for a candidate whose own gross edge comfortably clears real transaction costs (per v22.122's own cost-rejection lesson): a larger gap would also produce a larger, more economically material per-trade move if the effect concentrates there. `scripts/mnq_gap_fill_magnitude_conditioning_evidence_gathering.py`.

**Mechanism, named loser**: a larger overnight gap plausibly reflects a proportionally larger overreaction in thin overnight liquidity, giving RTH's own deeper liquidity more room to correct (favoring STRONGER reversion in large gaps) — vs. a larger gap more often reflecting genuine, substantial overnight information the RTH session continues pricing in (favoring weaker reversion or continuation in large gaps). Both tested equally.

## 2. Result

| Tercile | Dev (n) | Dev result | Validation (n) | Validation result |
|---|---|---|---|---|
| SMALL (~18pt) | 258 | not sig., gap-fill lean (p=0.061) | 258 | not sig., gap-and-go lean |
| MEDIUM (~64pt) | 255 | not sig., gap-fill lean | 256 | not sig., gap-and-go lean |
| LARGE (~190pt) | 260 | not sig., gap-fill lean | 259 | not sig., gap-fill lean |

Development leans gap-fill in all 3 terciles (consistent with the original pooled effect, but splitting into thirds reduces power below the original pooled significance). Validation is inconsistent — small/medium lean gap-and-go (opposite of the mechanism), large leans gap-fill (matching development's own large-gap cell). No tercile is individually significant in either block.

## 3. Classification

**NULL for the magnitude-discrimination hypothesis** — gap magnitude does not cleanly concentrate or sharpen the effect; splitting the sample into thirds simply reduces power without revealing a clear magnitude-dependent structure. Does not alter v22.26's own MARGINAL classification for the underlying (pooled) gap-fill candidate, which stands unchanged. This closes off gap-magnitude as a promising lever for converting this specific candidate into a larger-per-trade-edge, cost-surviving version.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
