# FX Macro Nowcasting Program — First Signed-Surprise (Directional) Pilot: Germany's ifo Index

**RESEARCH_RULES.md Part I. Discovery-phase exploratory screen — NOT a pre-registered hypothesis, NOT a formal test.**
Directly addresses the second untested angle named in the Sessions 1-9 synthesis: every prior release-
reaction test in this program (JPY Session 3, Germany/France Sessions 6/9) asked whether **|2-day reaction|**
is elevated on release days — a magnitude, direction-blind construction. This tests Part I §5.5's own
"consensus/surprise problem" directly for the first time: does the **signed** surprise (actual print minus
market consensus, not the raw level) predict the **signed** subsequent EUR/USD return?

## A real, disclosed data-comparability catch: the ifo series was rebased in October 2024

While gathering dated (actual, consensus) pairs from FXStreet/investingLive news headlines — the only source
found for historical consensus figures, since no single bulk archive of historical forecasts was located —
one search result flagged that **the ifo Institute rebased and recalibrated the entire Business Climate
series in October 2024** (base year 2000 → 2005). Several earlier dated headlines (2023, 2019, 2018) were
found during the same search pass but **deliberately excluded**: mixing pre- and post-rebase print/consensus
levels would corrupt any surprise-magnitude comparison, since the two eras are not on the same numerical
scale. **This restricts the usable sample to a single, internally consistent regime — nine release dates, all
October 2024 onward** — a real, disclosed cost of the catch, not glossed over.

## Construction

`scripts/eurusd_ifo_signed_surprise_evidence_gathering.py`, `data/eur_germany_ifo/
ifo_surprise_calendar_confirmed.csv`. Nine release dates individually verified from dated FXStreet/
investingLive headlines, each explicitly stating both the actual print and market consensus:

| Release | Actual | Consensus | Surprise |
|---|---|---|---|
| 2024-10-25 | 86.5 | 85.6 | +0.9 |
| 2024-12-17 | 84.7 | 85.6 | -0.9 |
| 2025-02-24 | 85.2 | 85.8 | -0.6 |
| 2025-03-25 | 86.7 | 86.8 | -0.1 |
| 2025-12-17 | 87.6 | 88.2 | -0.6 |
| 2026-03-25 | 86.4 | 86.1 | +0.3 |
| 2026-04-24 | 84.4 | 85.5 | -1.1 |
| 2026-05-22 | 84.9 | 84.2 | +0.7 |
| 2026-08-25 | 88.8 | 87.2 | +1.6 |

Predicted sign: **positive** (positive surprise → EUR/USD rises), the mechanism being that a surprise is
genuinely new information forcing consensus-anchored positioning to reprice.

## Result — technically works, but far too small to mean anything

| Horizon | n | r | Sign | p | Sign-agreement |
|---|---|---|---|---|---|
| 1d | 8 | +0.1229 | correct | 0.909 | 4/8 (50%) |
| 2d | 8 | +0.1427 | correct | 0.938 | 4/8 (50%) |
| 5d | 8 | +0.4020 | correct | 0.573 | 4/8 (50%) |

**Every horizon happens to be correctly signed on the correlation coefficient, but the p-values are
essentially uninformative (0.57–0.94) and, most tellingly, the sign-agreement rate is exactly 50% at every
horizon** — the sign of the surprise matches the sign of the subsequent return no more often than a coin
flip. The correctly-signed correlation is being driven by one or two large-magnitude points, not a genuine
directional pattern.

## Honest interpretation — proof of construction, not a result

**This pilot establishes that the data type is sourceable and the construction runs correctly** — a genuine,
useful methodological step, since no prior work in this program had ever built a signed-surprise predictor.
**It does not establish, and should not be read as suggesting, anything about whether signed surprises predict
EUR/USD** — n=8 is nowhere near sufficient to distinguish a real effect from noise, and 50% sign-agreement is
about as uninformative a result as this construction could produce. This is neither a null finding nor a
positive one; it is an honest "not enough data yet."

## What would be needed to make this a real test

An exhaustive, or at least substantially larger, consensus calendar — matching JPY's own 107-release standard
(Session 3) rather than nine individually-search-harvested dates. No single bulk archive of historical
consensus/forecast figures was found this session (unlike actual-value archives, which several statistical
agencies publish directly) — a genuinely harder data problem than sourcing actuals, and the real reason this
angle has not been tried anywhere in this program before now. Two live options, neither pursued this session:
continue individually harvesting dated headlines across more years (slow, but the only method found to work
so far), or search specifically for a structured historical-consensus data provider (Bloomberg/Refinitiv-style
services are the professional standard but plausibly paywalled).

## Addendum (same session) — the calendar nearly doubled (9 → 16 dates): still inconclusive, but a genuinely different shape

Following the plan named above (continue individually harvesting dated headlines — the only method found to
work), the calendar was expanded from 9 to **16** verified post-rebase (actual, consensus) pairs via three
further targeted searches, all read directly from dated FXStreet headlines, still entirely within the same
October-2024-onward regime (no further scale-mixing risk introduced).

**Result, re-run**:

| Horizon | n | r | Sign | p | Sign-agreement |
|---|---|---|---|---|---|
| 1d | 15 | +0.2461 | correct | 0.244 | 9/15 (60%) |
| 2d | 15 | +0.2424 | correct | 0.307 | 8/15 (53%) |
| 5d | 15 | +0.1925 | correct | 0.355 | 6/15 (40%) |

**Still not significant at any horizon, but a genuinely different, somewhat less degenerate shape than the
first pass**: the 1-day sign-agreement rate rose from a flat 50% (coin-flip) to 60% (9 of 15 correct), and
every horizon's own correlation coefficient is now consistently correctly signed in the 0.19–0.25 range,
rather than being driven by one or two outsized points as in the n=8 pass. **This remains explicitly
inconclusive, not a finding** — p≈0.24 at the best horizon is still well short of conventional significance,
and a genuinely larger sample (nearer JPY's own 107-release standard) would be needed before this could
support any real claim. Disclosed honestly as a modest, directionally-consistent improvement, not treated as
approaching significance in any meaningful sense.

## Next steps

- Not escalated, not chased with a different statistical treatment in this session (Part II §15) — the
  improvement came from more data, the only legitimate lever pulled.
- Continuing to expand this specific calendar has diminishing returns via one-at-a-time search harvesting;
  the realistic path to a genuinely decisive sample is either a structured historical-consensus data provider
  (not yet found, free) or accepting this remains a modest, suggestive-only Discovery-phase data point.
- The same construction could, in principle, be built for France's INSEE or Italy's ISTAT releases too, once
  (and only once) a comparably-sized consensus calendar exists for either.
