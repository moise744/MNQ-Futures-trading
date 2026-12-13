# MNQ — Fair Value Gap Fill: Bounce or Pass-Through?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.55)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_fair_value_gap_fill_evidence_gathering.py`

## 1. Motivation

A genuinely creative, never-before-tested candidate: the "Fair Value Gap" (FVG), a specific 3-candle liquidity-void pattern from the "Smart Money Concepts"/ICT retail trading methodology that has become widely popular only in roughly the last 3–5 years — recent enough to plausibly not yet be as thoroughly arbitraged away as this program's own decades-old candidates (round numbers, day-of-week, turn-of-month), all of which showed the expected staleness-gate null. This is a genuinely different mechanism family: a discrete three-bar range-discontinuity event, not a level, a candle-body geometry, or a volume construct.

## 2. Definition

A **bullish FVG** forms at bar *i* when bar *i−2*'s own high is strictly below bar *i*'s own low — the middle bar traded entirely through a price zone neither neighbor touched, leaving a gap in `[high(i−2), low(i)]` that no bar has yet traded back into. A **bearish FVG** is the mirror: `low(i−2) > high(i)`, gap zone `[high(i), low(i−2)]`.

## 3. Mechanism and named loser (Part II §II.6)

The popular "magnet" account holds that a gap zone represents a region of inefficient price discovery that price is later drawn back to as the market "seeks liquidity" left behind. Once price returns and fills the gap, two further, competing accounts are tested with equal seriousness: **bounce** (the gap zone acts as support/resistance once revisited — resting orders originally unable to transact finally get filled, an "order block" reading) vs. **pass-through** (the gap gets filled and price simply continues past it, the popular belief having no genuine predictive content).

## 4. Construction

RTH-only, pure OHLC. FVGs tracked only within the same trading day (no overnight carry). The first bar that trades back into a still-unfilled gap zone defines the "fill" event; forward return from the fill bar's own close, signed onto the gap's own direction (positive = bounce confirmed, negative = pass-through). Standard dev 2020-2022 / validation 2023-2025 split.

## 5. Results

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Dev | 55,129 | −0.000006 (0.34) | −0.000009 (0.29) | −0.000010 (0.33) |
| Val | 52,382–52,385 | −0.000004 (0.50) | −0.000001 (0.92) | −0.000005 (0.58) |

## 6. Interpretation

**A decisive, well-powered null.** With over 52,000 events per block — among the largest samples this program has produced — no cell approaches significance at any horizon in either block. All six cells lean toward pass-through (a negative point estimate), a mild sign consistency worth noting but not escalating, given the enormous sample size makes even this consistent-but-tiny lean unable to reach significance — a materially decisive absence of effect, not an underpowered one.

**Classified NULL.** The popular Fair Value Gap "magnet"/bounce belief does not show a detectable predictive edge on MNQ. Being a recently-popularized concept did not spare it from the same staleness-gate outcome as this program's own decades-old candidates — if anything, this suggests either the concept never had genuine predictive content beyond ordinary price noise, or that a large, fast-moving population of algorithmic/retail participants adopted and neutralized it very quickly once popularized.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
