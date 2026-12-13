# Phase 5 Pre-Registration — Hypothesis HHHHHHH: Philadelphia Fed Manufacturing Index, Growth Channel on MNQ

**Status: FROZEN before any result is seen (RESEARCH_RULES.md 0.20).** A genuinely new data source and predictor for
this project, sourced per the owner's own "read academic/research sources, be dynamic" direction.

## 1. Candidate and data source

**Philadelphia Fed Manufacturing Business Outlook Survey, General Activity diffusion index** (FRED series
`GACDFSA066MSFRBPHI`) — a real, freely-published, monthly regional Federal Reserve manufacturing survey, in
continuous publication since 1968. A well-documented, closely-watched leading-indicator proxy for the
national ISM Manufacturing PMI specifically because it is released roughly 2-3 weeks BEFORE the corresponding
national ISM figure each month, making it a genuine "early read" on manufacturing-sector momentum.

**Disclosed blocker resolved, not silently worked around (RESEARCH_RULES.md 0.18)**: the national ISM Manufacturing
PMI itself was checked first and found blocked — FRED's own historical mirror (series `NAPM`) no longer
serves data (a direct fetch attempt returned an HTML error page, not a CSV, consistent with ISM's own 2016
licensing change withdrawing free redistribution of its index value). The Philly Fed survey is a genuine,
freely-published substitute serving a closely analogous mechanism, not an approximation adopted without
disclosure.

**Novelty confirmed**: a full-text search of every `PHASE5_HYPOTHESIS_*.md` report and the `data/` folder
confirms this project has never used ISM, PMI, or any regional Fed manufacturing survey as a predictor for
either MNQ or the FX & XAU/USD track.

## 2. Mechanism and predicted sign (RESEARCH_RULES.md 0.6)

Mirrors the already-established growth/earnings-channel reasoning used for Hypothesis MMMMM (CFNAI): rising
manufacturing activity signals stronger economic growth, which plausibly translates into a stronger forward
corporate-earnings outlook for a broad, growth-heavy equity index — predicting a **POSITIVE** relationship,
consistent with (and for direct comparability to) MMMMM's own predicted direction on the same channel, applied
here to a structurally different, sector-specific (rather than broad composite) activity measure. **Named
loser**: a market participant who ignores this freely-available, early-arriving regional survey, missing
genuine information about manufacturing-sector momentum before it is reflected in slower, more widely-watched
national releases.

**Explicitly distinguished from the already-closed MMMMM (CFNAI, broad 85-indicator composite) and from every
already-closed discount-rate-channel predictor (FFF/GGG/HHH/OOO/PPP family, DGS10/DFII10/DGS2-based)** — this
is a genuinely different data source (a real-economy sector survey, not a financial-market or composite
macro series) testing the identical growth-channel logic on a sector-specific measure.

## 3. Construction (frozen)

- **Data**: `data/external_macro/fred_phillyfed_manufacturing.csv` (monthly, boundary-checked against the
  2020 COVID-crash extreme low). MNQ's own monthly RTH close (last trading day of each calendar month),
  reusing `build_monthly_closes` verbatim (RESEARCH_RULES.md 0.11).
- **Predictor**: the Philly Fed index's own level for calendar month m (known well before month m+1 begins,
  released early-to-mid month m itself for that same month's own survey).
- **Target**: MNQ's own forward monthly log return, realized during month m+1.
- **Predicted sign**: POSITIVE.
- **Test**: Pearson correlation (one-tailed, gated on the predicted sign), matching MMMMM's own exact
  methodology for direct comparability.
- **Development block**: 2020-01-01 to 2023-12-31. **Validation block**: 2024-01-01 to 2024-12-31, genuinely
  blind.

## 4. Decision rule (frozen)

- **Gate 1 (dev)**: PASS iff r > 0 AND one-tailed p < 0.05.
- **Gate 2 (validation, reached only if Gate 1 passes)**: PASS iff r > 0 AND one-tailed p < 0.05.
- **Overall SUPPORTED** iff both gates pass. No threshold or construction may be adjusted after seeing any
  result (RESEARCH_RULES.md 0.7/0.20).

## 5. What this does and does not affect

Does not reopen or touch MMMMM's own frozen disposition, nor any predictor in the discount-rate-channel
family (RESEARCH_RULES.md 0.7/0.22 — a genuinely new data source and predictor). Logged against the 205-trial MNQ
variant budget (188 of 205 used before this trial).
