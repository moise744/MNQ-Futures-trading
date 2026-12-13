# MNQ — The Leverage Effect: Do Negative Returns Raise Future Volatility More Than Positive Ones of the Same Size?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.38)
**Status:** Discovery-phase screen, **Question A (magnitude) only** (RESEARCH_RULES.md §6). Budget-free (Part II §II.12) — no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used).
**Script:** `scripts/mnq_leverage_effect_evidence_gathering.py`

## 1. Motivation

A direct test, on MNQ, of the book's own "leverage effect" finding (*Trades, Quotes and Prices*, Ch. 2), cited repeatedly in this program's own synthesis (`TQP_SYNTHESIS_AND_RESEARCH_DIRECTIONS.md`, §2 point 6, §3.3) as a reason *not* to build certain volatility-regime direction hypotheses — but never itself directly tested on MNQ as its own standalone screen. The book's full claim: "past returns predict future volatility (negative returns raise it) but past volatility does not predict the sign of future returns." This screen tests the magnitude half specifically.

**Critical design point, stated before any result was seen**: "a large move precedes higher future volatility" is close to trivially true (ordinary volatility clustering, already established via the clustering-ratio work, v22.1) and would be an uninformative confirmation on its own. The genuinely falsifiable claim is the **sign asymmetry specifically**: for a *given magnitude* of past return, does a negative return predict *more* future volatility than an equally-sized positive one? This screen controls for magnitude explicitly (splitting into terciles first) before comparing negative- vs. positive-signed subsets within each tercile — isolating the sign asymmetry from the already-known, uninteresting magnitude-clustering effect.

## 2. Mechanism (the book's own account, not independently re-derived)

Two candidate explanations for the same empirical asymmetry, both cited in the literature: a financial-leverage account (a price decline mechanically raises a firm's or position's effective leverage, raising subsequent volatility) or a volatility-feedback/risk-premium account (bad news raises perceived risk directly). This screen tests whether the asymmetry itself is present on MNQ, not which account explains it.

## 3. Construction

RTH-only, pure OHLC. Past return = signed 30-bar (30-minute) log return, causal. Forward realized volatility = std of the next 5/10/15 one-minute log returns (a pure forward-looking target, no lookahead into the feature). Each block's own |past return| distribution split into terciles (small/medium/large); within each tercile, forward volatility compared between negative- and positive-signed subsets via `block_bootstrap_difference`. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

All 18 cells (3 magnitude terciles × 3 horizons × 2 blocks) are **significant and correctly signed (negative > positive)** — no exceptions.

| Block | Horizon | Small | Medium | Large |
|---|---|---|---|---|
| Dev | 5m | +0.000033 (p=0.0000) | +0.000065 (p=0.0000) | +0.000095 (p=0.0000) |
| Dev | 10m | +0.000038 (p=0.0000) | +0.000069 (p=0.0000) | +0.000089 (p=0.0000) |
| Dev | 15m | +0.000037 (p=0.0000) | +0.000069 (p=0.0000) | +0.000084 (p=0.0000) |
| Val | 5m | +0.000014 (p=0.0110) | +0.000054 (p=0.0000) | +0.000070 (p=0.0000) |
| Val | 10m | +0.000016 (p=0.0120) | +0.000056 (p=0.0000) | +0.000070 (p=0.0000) |
| Val | 15m | +0.000017 (p=0.0100) | +0.000056 (p=0.0000) | +0.000069 (p=0.0000) |

(All figures are forward-volatility difference, negative-signed minus positive-signed, at matched magnitude. Sample sizes per cell range ≈44,000–55,000.)

## 5. Interpretation

**A decisive, fully-replicated confirmation of the book's own finding, on MNQ, at very large sample sizes.** Every cell clears both gates simultaneously; the effect scales monotonically with magnitude in both blocks (small < medium < large); and the pattern is stable across all three forward horizons within each block. This is among the cleanest, most robust results this entire program has produced — comparable to, and arguably exceeding, the clustering-ratio classifier's own magnitude finding (v22.1) in consistency (18 of 18 cells here vs. one soft spot there).

**This is Question A (magnitude) only, and is not — and must never be restated as — directional evidence** (RESEARCH_RULES.md §6). It says nothing about whether MNQ is more likely to go up or down after a decline, only that the *expected size* of subsequent moves is larger. On its own, this finding is not a combinable, signed-return-generating edge of the kind the current portfolio-diversification search needs — it is real, valuable mechanism-inventory knowledge (confirms a specific piece of the book's own theory decisively on this instrument) rather than a tradeable strategy by itself. Two honest, disclosed paths it could feed into later, neither pursued here to avoid conflating this clean magnitude result with an unrelated directional claim: (a) volatility-timing or asymmetric-stop-sizing work on an already-existing directional candidate (which would need its own separate, properly pre-registered test, not an automatic extension of this one); (b) a standalone volatility-focused strategy (e.g., realized/implied-vol relative value), which is out of scope for this program's own current MNQ futures-only toolset.

**Classified PROMISING/EXPLORATORY for the magnitude claim, decisively so — not SUPPORTED** (remains Discovery-phase, no formal Gate-1/Gate-2 pre-registration has consumed variant budget), and explicitly not a directional finding.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
