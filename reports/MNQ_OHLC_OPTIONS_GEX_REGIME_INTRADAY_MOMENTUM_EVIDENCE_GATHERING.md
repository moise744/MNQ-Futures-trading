# MNQ — GEX Regime × Intraday Momentum (OHLC+options) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Data layer:** `OHLC+options` (Part I §3)
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget.
**Script:** `scripts/mnq_gex_regime_intraday_momentum_evidence_gathering.py`

## 1. Motivation

The first screen combining two already-investigated pieces: the RTH-only intraday-momentum construction from the GHLZ literature screen (`MNQ_OHLC_LITERATURE_INTRADAY_MOMENTUM_GHLZ_EVIDENCE_GATHERING.md`, RESEARCH_RULES.md v19.18 — NULL unconditionally and under realized-volatility-regime conditioning) and dealer Gamma Exposure (GEX, SqueezeMetrics), already owned and already validated on this exact instrument as a *magnitude* predictor in the archived program (Hypothesis RRRRRR, GEX → forward RTH range). Per Part I §3/§19's v20.0 broadening, GEX is now a full primary input, not merely a magnitude-conditioning variable — this screen tests the *direction* question that hasn't yet been asked with this session's own standard two-gate methodology.

**Mechanism / named loser (Part II §II.6):** dealer gamma-hedging theory gives a specific, falsifiable, ex-ante directional prediction. In a **negative-gamma** regime, option dealers are short gamma and must trade *with* the direction of any move to stay hedged (buy as price rises, sell as it falls) — mechanically pro-cyclical, predicted to **amplify** intraday moves (momentum: first-half-hour return predicts a same-signed last-half-hour return). In a **positive-gamma** regime, dealers hedge counter-cyclically — mechanically dampening/mean-reverting, predicted to **weaken or reverse** the same relationship. Uninformed directional traders positioned against dealer-hedging flow are the structurally slow counterparty. Both regimes tested, neither assumed.

## 2. Construction

- Intraday momentum: first-30-min RTH return (09:30–09:59) → last-30-min RTH return (15:30–16:00), block-bootstrap correlation — identical to the GHLZ screen's own construction, reused unchanged.
- GEX regime: prior trading day's own GEX value (strictly causal, `prior_value` reused from the archived program's `ml3_gex_vxn_momentum_direction_evidence_gathering.py`), split at zero (negative vs. positive gamma — the mechanistically meaningful cutoff, not an arbitrary percentile).
- Same dev 2020–2022 / validation 2023–2025 split as the rest of this program's OHLC-only cycle (GEX data covers 2011–2026, well beyond what's needed — no coverage limitation here, unlike the MBO screens).

## 3. Results

| Block | Regime | n | r | Direction | p |
|---|---|---|---|---|---|
| Dev (2020–2022) | Unconditional | 750 | +0.0101 | momentum | 0.9113 |
| Dev | Negative-gamma | 150 | +0.0272 | momentum | 0.8560 |
| Dev | Positive-gamma | 600 | -0.0051 | reversal | 0.8867 |
| Validation (2023–2025) | Unconditional | 744 | +0.0347 | momentum | 0.4673 |
| Validation | Negative-gamma | 33 | +0.4494 | momentum | 0.1340 |
| Validation | Positive-gamma | 711 | -0.0082 | reversal | 0.7760 |

Negative-gamma days are rare on MNQ/Nasdaq-100 over this sample: 183 of 1,494 total days (12%), and only 33 of 744 in the validation block specifically (4.4%) — the underlying regime itself is infrequent, not an artifact of the split.

## 4. Interpretation

**No cell reaches significance anywhere.** However, unlike several other screens this session, the *qualitative pattern* is directionally consistent with the pre-registered mechanism in **both** blocks: negative-gamma leans momentum, positive-gamma leans reversal, in both dev and validation independently — a genuinely different shape from, e.g., the swing-break order-flow screen (which found a significant effect but in the *opposite* direction from its own mechanism). The validation-block negative-gamma point estimate (r=+0.4494) is large, but on only 33 observations with a correspondingly enormous confidence interval ([-0.08, +0.66]) — not distinguishable from noise at this sample size.

**Classification: NULL.** The directionally-consistent-but-underpowered pattern is disclosed honestly, not escalated or treated as encouraging (Part I §12 — no significance to chase, no post-hoc narrowing). The binding constraint here is a genuine power problem (negative-gamma regime is intrinsically rare on this instrument), not evidence against the mechanism. A future test with a longer sample, a less binary regime split (e.g., GEX magnitude decile rather than sign), or pooling across a longer GEX history (available back to 2011, though MNQ's own OHLCV corpus only extends to 2020) could in principle have more power — noted as a possible future direction, not pursued further this session absent a materially different construction.

## 5. Note on data-layer labeling

This is the first screen this session to combine daily options-derived data (GEX) as a *primary* conditioning input on a full-coverage 2020–2025 two-gate split, unlike the two MBO screens (which were limited to 2020/2026 only by the MBO corpus's own coverage gap). Labeled `OHLC+options` per Part I §3.
