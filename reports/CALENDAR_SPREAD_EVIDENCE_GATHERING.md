# Evidence-Gathering: MNQ Calendar Spread (Roll Yield / Basis) — Clean Null, Same Instability Signature

**Not a pre-registered hypothesis test.** A genuinely new data resource for this project — Databento's own
directly-quoted calendar-spread instruments (e.g. `MNQH0-MNQM0`), present in the raw corpus but never
previously extracted or used (`engine/instruments.py`'s own docstring flagged spread instruments only as
something to *filter out* of the outright continuous series, never as a signal in their own right). Extracted
via `scripts/calendar_spread_extraction.py` (944 of 1,243 scheduled days matched, ~76% coverage — some gaps
near roll transitions, not investigated further since the result doesn't hinge on closing that gap).

## 1. The claim and construction

Real, well-documented literature (Erb & Harvey 2006 and the broader commodity/futures term-structure
literature) finds a futures curve's backwardation/contango level can predict subsequent returns in some
markets. Tested for MNQ specifically: the spread normalized as a basis (spread ÷ front price, %), both its
level and its recent 5-day change, against forward MNQ returns at 1/5/20/60-day horizons.

## 2. Results

**Check 1 (basis level)**: r effectively zero at every horizon (1d: p=0.826, 5d: p=0.724, 20d: p=0.918, 60d:
p=0.992) — no pooled relationship at all.

**Check 2 (basis change)**: same — nothing significant at any horizon (p between 0.28 and 1.00).

**Check 3 (regime breakdown, 20d)**: wildly unstable — 2020 r=−0.577 (p<0.0001), 2021 r=−0.076 (p=0.25), 2022
r=+0.253 (p<0.0001), 2023 r=−0.276 (p<0.0001). Sign flips repeatedly across years, each individually
"significant" in a different direction.

## 3. Interpretation

This is the same instability signature — real in isolated sub-periods, absent or reversed pooled, no stable
sign — that closed all nine cross-asset/implied-signal candidates in
`CROSS_ASSET_SIGNAL_FORWARD_PREDICTABILITY_SYNTHESIS_2026-08-07.md`, even though this signal comes from a
completely different source (MNQ's own futures curve, not an external time series) and had never been tested
before. Useful confirmatory evidence for that earlier synthesis, not a contradiction of it.

## 4. Disposition

**Closed at the Discovery stage.** No variant-budget cost. New reusable data asset preserved
(`data/mnq_calendar_spread_2020_2023.csv`, `scripts/calendar_spread_extraction.py`) for any future,
independently-motivated candidate that needs it — e.g. a volatility- or liquidity-based use of the spread,
rather than a directional forward-return signal.
