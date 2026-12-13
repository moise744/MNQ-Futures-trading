# MNQ — Outside Bar (Engulfing Range): Continuation or Reversal?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.26)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_outside_bar_evidence_gathering.py`

## 1. Motivation

A genuinely fresh candle-structure candidate — the outside bar (engulfing range), the natural structural counterpart to the already-tested inside bar (v19.24, a clean, well-powered NULL). Never tested in this program before. Part I §5's own "candle structure" family, generalized from measurable range geometry rather than a named-pattern library, per that section's own explicit warning.

## 2. Mechanism and named loser (Part II §II.6)

An outside bar (its own high exceeds the prior bar's high AND its own low is below the prior bar's low — fully containing the prior bar's range) reflects a decisive net directional resolution after two bars disagreed on range. Classic technical-analysis teaching reads this as a **reversal** signal (engulfing patterns, e.g. Marshall, Young & Rose 2006's own academic candlestick test) — the bar's own resolved direction against the "contained" prior bar marking exhaustion and a change in control between buyers and sellers. An equally plausible **continuation** account: the range expansion instead reflects genuine acceleration of the already-prevailing pressure, in which case the bar's own directional close simply confirms and extends the move. Both tested with equal seriousness.

## 3. Construction

RTH-only, pure OHLC — deliberately matching the inside-bar screen's own data scope for a clean like-for-like comparison between the two structurally opposite candle geometries. Outside bar = current bar's high > prior bar's high AND current bar's low < prior bar's low. Direction = sign of (close − open). Forward 5/10/15-minute return signed onto that direction. Standard dev 2020-2022 / validation 2023-2025 split from the first run.

## 4. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) |
|---|---|---|---|---|
| Dev | 25,650 | −0.000017 (0.0733) | −0.000023 (0.0580) | −0.000029 (0.0680) |
| Val | 25,383–25,386 | −0.000005 (0.5300) | −0.000000 (0.9960) | +0.000010 (0.4327) |

## 5. Interpretation

**A clean null, on a well-powered sample.** Development leans reversal at all three horizons, consistently, but never clears conventional significance (closest, 10m, p=0.058 — a genuine near-miss, not a pass). Validation shows essentially no effect at 5m/10m (point estimates near exactly zero) and flips to a tiny, non-significant continuation lean at 15m. Unlike the gap-fill screen (v22.26), where development cleared significance at one horizon and every cell stayed sign-consistent, here development itself never clears the bar, and validation's own sign is inconsistent (not a clean fade in one direction).

This mirrors the shape of the already-tested inside bar (v19.24, also NULL) — together, the two structurally opposite single-bar range geometries (contained vs. containing) both show no detectable directional tendency in MNQ's own 2020-2025 RTH data. Neither reversal nor continuation is supported.

**Classified NULL.** Not escalated — no development-block signal to be skeptical about in the first place.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
