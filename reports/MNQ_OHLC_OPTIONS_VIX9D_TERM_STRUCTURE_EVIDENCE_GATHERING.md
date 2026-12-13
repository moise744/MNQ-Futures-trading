# MNQ — VIX9D/VIX Term Structure → Forward Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Data layer:** `OHLC+options` (Part I §3)
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget.
**Script:** `scripts/mnq_vix9d_term_structure_evidence_gathering.py`

## 1. Motivation

Tests the VIX9D/VIX term-structure ratio (near-term vs. standard-tenor implied volatility) as a primary directional predictor — a genuinely distinct construction from every other options-based screen this cycle (GEX = dealer gamma exposure; DIX = dark-pool buying pressure; COT/VIX-futures = speculative positioning; this = the *shape* of the volatility term structure itself, a classic stress/complacency signal: VIX9D > VIX, "inversion," reflects acute near-term uncertainty exceeding medium-term; VIX9D < VIX, the normal "contango" state, reflects routine calm).

**Mechanism / named loser (Part II §II.6):** term-structure inversion could predict continued downside/elevated volatility (investors dismissing the inversion as noise are the losing side) — or, per the volatility risk premium literature, an already-elevated near-term fear reading could instead predict a near-term rebound (fear is often overpriced at peak inversion; panic-sellers at that point are the losing side instead). Both tested, neither assumed.

**Disclosed coverage limitation:** unlike GEX/DIX/COT (full 2020–2025), the VIX9D series covers only 2020-01 through 2023-12, confirmed matching the 30-day VIX series' own identical range. This screen therefore uses a narrower within-window split (dev 2020–2021, validation 2022–2023) rather than this program's usual 2020-2022/2023-2025 convention — explicitly a lower-power test.

## 2. Construction

Prior-day VIX9D/VIX ratio (strictly causal, `prior_value` reused), tested against forward 1/3/5-trading-day log-returns. Block-bootstrap correlation.

**A construction bug caught and fixed before results were trusted**: a timezone mismatch (`daily.index` tz-naive vs. the VIX9D/VIX series' own tz-aware index) raised a comparison error on the first run — fixed by normalizing both to tz-naive before merging, disclosed here per this project's own standing practice.

## 3. Results

| Block | Horizon | n | r | Direction | p |
|---|---|---|---|---|---|
| Dev (2020–2021) | 1d | 516 | -0.0175 | continued weakness | 0.8547 |
| Dev | 3d | 516 | +0.0292 | rebound | 0.7693 |
| Dev | 5d | 516 | +0.0464 | rebound | 0.7187 |
| Validation (2022–2023) | 1d | 514 | +0.0614 | rebound | 0.1867 |
| Validation | 3d | 512 | +0.0814 | rebound | 0.2400 |
| Validation | 5d | 510 | +0.1102 | rebound | 0.1527 |

## 4. Interpretation

No cell reaches significance. Development is mixed-signed (weak continued-weakness at 1d, weak rebound at 3d/5d); validation is internally consistent (rebound-leaning at all three horizons, strengthening with horizon — 5d reaches the closest near-miss, p=0.153) but the sign is not the same as development's own 1-day result, and nothing clears significance regardless.

**Classification: NULL.** The validation-only internal consistency is noted honestly but not escalated — it does not meet the two-gate standard (development does not independently agree), and per this session's own standing discipline, a validation-only pattern without development agreement is not treated as encouraging.

## 5. Session status

This closes out the VIX9D term-structure candidate, the last of the readily identified options/volatility-surface data sources flagged since the v20.7 synthesis. **Nine distinct MBO/options-involving combinations have now been tested this cycle** (v20.1–v20.6, v20.10, v20.11, and this one), with a consistent NULL/MARGINAL/REJECTED record throughout and no candidate reaching SUPPORTED or genuinely replicated PROMISING/EXPLORATORY status. Further MBO/options screening on the currently-available data faces genuine diminishing returns without either new MBO data collection (2021-2025 coverage) or a materially different research angle.
