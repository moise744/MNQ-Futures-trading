# MNQ — "Sell in May and Go Away" (Winter vs. Summer Calendar-Month Seasonality)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.98)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_sell_in_may_evidence_gathering.py`

## 1. Motivation

A genuinely fresh calendar-seasonality construction never tested in this program: "Sell in May and Go Away" — the well-documented claim that US equity returns are systematically stronger November-April ("winter") than May-October ("summer"). Distinct from the already-tested turn-of-month (month boundaries) and day-of-week (weekdays) screens — this tests calendar-month-GROUP seasonality specifically.

## 2. Mechanism (named loser, Part II §II.6)

The classic account: reduced institutional trading activity and thinner summer liquidity produces weaker genuine price discovery and lower realized returns May-October, with winter's own fuller participation producing stronger returns. Per the staleness gate (Part II §II.7): one of the most widely-cited calendar anomalies in all of finance, decades old and heavily publicized — a strong prior expectation of a null applies, disclosed here before any result was seen.

## 3. Construction

RTH-only, pure OHLC. Full-session (open-to-close) daily return; WINTER group = November-April, SUMMER group = May-October; block-bootstrap difference test. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Group | n | mean | p |
|---|---|---|---|---|
| Dev | Winter (Nov-Apr) | 383 | −0.000443 | 0.3767 |
| Dev | Summer (May-Oct) | 392 | +0.000524 | 0.2680 |
| Dev | **Difference (winter−summer)** | | **−0.000966** | 0.1747 |
| Val | Winter (Nov-Apr) | 377 | +0.000695 | 0.1407 |
| Val | Summer (May-Oct) | 396 | +0.000097 | 0.6820 |
| Val | **Difference (winter−summer)** | | **+0.000598** | 0.3287 |

## 5. Interpretation

**A clean null.** No cell is significant, and the difference's own sign flips between blocks — development actually leans the OPPOSITE direction from the classic "Sell in May" prediction (summer outperforms winter, though not significantly), while validation leans the classic direction (also not significantly). Consistent with the staleness gate's own expectation for one of finance's most widely-cited calendar anomalies.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
