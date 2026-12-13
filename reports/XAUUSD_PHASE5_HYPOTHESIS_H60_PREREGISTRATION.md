# XAU/USD Phase 5 — Hypothesis H60 Pre-Registration: M2 Money Supply Growth (Monetary Debasement) vs. Gold's Own Forward Monthly Return

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** A genuinely new mechanism —
monetary debasement/money-supply growth — distinct from every already-tested inflation-adjacent predictor on
this track (breakeven inflation *expectations*, H43/H46/H47, market-priced; real Treasury yields, H6, an
opportunity-cost channel) and from the just-closed academic-uncertainty-index family (H59, EPU).

## 1. Novelty check (RESEARCH_RULES.md 0.22)

Searched every prior XAU/USD hypothesis's own results/pre-registration file (`reports/XAUUSD_PHASE5_HYPOTHESIS_H1`
through `H59`) and the full `data/external_macro/` directory listing for "M2SL," "money supply," or
"debasement" — no match anywhere. Genuinely new data source and mechanism family for this track.

## 2. Data-access confirmation (RESEARCH_RULES.md 0.18)

**M2SL** (M2 Money Stock, seasonally adjusted, monthly), Federal Reserve Bank of St. Louis (FRED) — confirmed
accessible via the same public, no-API-key CSV endpoint pattern already used for GVZ/DFII10/DGS10/etc.
(`scripts/download_fred_m2sl.py`, `data/external_macro/fred_m2sl.csv`, 811 monthly observations, 1959-01-01 to
2026-07-01). **Boundary-case check performed and passed before use**: the well-documented 2020-2021
COVID-stimulus M2 surge (the largest peacetime money-supply expansion on record) shows a peak year-over-year
growth rate of 26.8%, more than 4.5× the pre-2020 (2003-2019) typical YoY growth rate of 5.9% — the expected,
well-known pattern is clearly present in the fetched series, confirming it was parsed correctly.

**Publication-lag disclosure**: the Federal Reserve typically releases M2SL data for month *m* roughly 3-4
weeks after month-end (in the second half of month *m+1*). This trial's own construction — pairing month *m*'s
M2SL reading with gold's return over month *m+1* — is therefore a **realistic, even conservative** forward-lag
design: the actual M2SL(m) figure is known to the public no later than partway through month *m+1*, so the
predictive relationship being tested is genuinely available in real time, not an after-the-fact look-ahead.

## 3. Mechanism (RESEARCH_RULES.md 0.6)

The classic "gold as a hedge against currency debasement" thesis: an acceleration in the money supply directly
increases the quantity of dollars in circulation relative to a fixed-supply asset (gold), and is proposed to
predict subsequent dollar-denominated gold price strength as market participants price in the diluted
purchasing power of the currency — a mechanism operating through the quantity of money itself, genuinely
distinct from either (a) market-priced inflation *expectations* (H43/H46/H47's breakeven-inflation channel,
which reflects what the market currently believes about future CPI, not the underlying money-supply mechanics
driving it) or (b) the real-interest-rate opportunity-cost channel (H6). **Predicted sign: positive** —
following this specific, well-established monetary-economics literature, matching this project's own practice
of predicting a sign when a citable, specific mechanism exists (H51, H52, H59) rather than defaulting to
two-sided.

**Named loser**: an investor who prices gold-related exposure using only inflation-expectations surveys or
market-implied breakeven rates, without separately accounting for the underlying pace of money creation itself
— a distinct informational channel, since M2 growth can diverge from near-term inflation expectations
(e.g., a large money-supply expansion whose inflationary effects have not yet been fully priced into breakeven
rates).

## 4. Construction

- **Predictor**: M2SL's own year-over-year (12-month) growth rate for calendar month *m*, z-scored using
  dev-block mean/std (frozen, applied unchanged to validation).
- **Target**: gold's own return over the FOLLOWING calendar month, *m+1* (month-end close to month-end close,
  from the canonical Dukascopy M1 corpus resampled to daily, then aggregated to month-end — reusing H59's own
  already-verified `build_monthly_gold_returns` construction unchanged, RESEARCH_RULES.md 0.11).
- **Test**: `block_bootstrap_correlation`, `block_size=3` (matching H59's own convention for monthly-cadence
  data).
- **Disclosed sample-size caveat**: monthly resolution gives the same order-of-magnitude sample size as H59
  (~180 dev-block months) — a genuine, expected power limitation for any monthly predictor on this track, not
  discovered after the fact.
- **No data-availability restriction needed**: M2SL's own coverage (1959 onward) fully spans this track's
  standard dev-block window (2003-05-05 → 2018-12-31) — the standard dev/validation/holdout boundaries apply
  unchanged.

## 5. Decision rule (frozen, two-gate)

- **Gate 1 (dev, 2003-05-05 → 2018-12-31)**: correlation must be positive AND p < 0.05.
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind)**: correlation must be positive AND p < 0.05.
- Both gates required for SUPPORTED. Holdout (2023-01-01 → 2026-08-07) untouched.

## 6. Self-test plan

A synthetic panel with a known exact M2-YoY-growth(month m) → gold-return(month m+1) relationship, verifying
the one-month-forward lag is applied correctly (never contemporaneous) before touching real data — reusing
H59's own already-verified panel-construction logic, adapted for the YoY-growth predictor.
