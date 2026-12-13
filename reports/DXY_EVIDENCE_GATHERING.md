# Evidence-Gathering: US Dollar Index (DXY) as a Cross-Asset Risk Signal — Premise Confirmed, Forward Claim Unstable

**Not a pre-registered hypothesis test.** A genuinely new mechanism family, confirmed by grep before testing to
be untouched anywhere in this project's prior research history — not implied-vol-based (VIX/SKEW/VRP), not
COT-positioning-based, not a calendar/scheduled event, not a technical price pattern.

## 1. The claim and construction

Nasdaq-100 constituents carry meaningful foreign-revenue exposure, and USD is the world's dominant funding/
reserve currency — a rapidly strengthening dollar is a well-documented signature of tightening global USD
liquidity and deleveraging pressure (BIS literature on the dollar as a global risk-appetite barometer; the
widely-reported negative DXY-vs-equity relationship, especially in risk-off episodes). Named loser: participants
trading MNQ without reference to the prevailing global USD liquidity regime. Data: DXY (ICE cash index, Yahoo
Finance, this session, boundary-verified against the documented 2021 low ~89.4 / 2022 high ~114.1) + MNQ's own
already-owned OHLCV. Zero new data cost.

## 2. Results

**Check 1 (premise — same-day co-movement)**: r=**−0.137**, p=**0.0004** (block-bootstrap) — confirmed, correct
sign, matches the documented literature. DXY and MNQ genuinely move opposite each other.

**Check 2 (the actual claim — does DXY's trailing change predict MNQ's forward return)**:

| Horizon | n | r | p (block-bootstrap) |
|---|---|---|---|
| 1d | 1004 | −0.273 | **0.0000** |
| 5d | 996 | −0.015 | 0.783 |
| 20d | 966 | −0.030 | 0.950 |
| 60d | 886 | −0.341 | **0.0024** |

Significant at 1d and 60d, flat null at 5d and 20d in between — not the smooth, monotonically-decaying pattern a
real leading relationship should produce. A signal genuine at 1 day should not vanish at 5 and 20 days only to
reappear at 60.

**Check 3 (extreme DXY-strengthening days only — where the funding-stress mechanism should be strongest)**:
r=+0.021, p=0.754 — no effect at all, and directionally the weakest result of any check. A real mechanism should
sharpen here, not disappear.

**Check 4 (regime breakdown, 20d horizon)**: 2020 naive r=−0.155 (p=0.018), 2021 naive r=**+0.198** (p=0.0016),
2022 naive r=+0.128 (p=0.043), 2023 r=−0.087 (p=0.191) — sign flips between 2020 and 2021, both nominally
significant in opposite directions.

## 3. Interpretation

Same disposition as VIX, SKEW, and the BTC-MNQ spillover candidate this session: the premise (contemporaneous
co-movement) holds, matching real, well-documented cross-asset literature — but the *forward-predictive* claim
does not survive scrutiny. Three independent red flags: horizon-inconsistency (significant-null-null-significant
rather than smooth decay), the extreme-subset check failing to strengthen when the mechanism's own story says it
should, and a year-over-year sign flip. This is the same pattern that has now disconfirmed every implied-signal
or cross-asset candidate tested this session — a strong, real contemporaneous relationship does not imply a
tradeable forward-looking one.

## 4. Disposition

**Closed at the Discovery stage.** No variant-budget cost. New reusable data asset preserved
(`data/dxy/dxy_daily_2020_2023.csv`, `scripts/build_dxy_dataset.py`) for any future, independently-motivated
candidate that needs it.
