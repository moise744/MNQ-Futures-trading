# XAU/USD Phase 5 — Hypothesis H59 Pre-Registration: Economic Policy Uncertainty (EPU) Index and Gold's Own Forward Monthly Return

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** A genuinely new data source
and mechanism family — academic macro-uncertainty indices — distinct from every predictor already tested
(options-market volatility pricing, futures positioning, cross-asset prices, search attention, cryptocurrency).

## 1. Data-access disclosure (RESEARCH_RULES.md 0.18) and novelty check (0.22)

Two candidate academic uncertainty indices were checked for free public access before proceeding: the
**Geopolitical Risk (GPR) Index** (Caldara & Iacoviello, matteoiacoviello.com) — **BLOCKED**, the host
(`www.matteoiacoviello.com`) failed to connect (connection timeout) on two separate attempts with different
timeout settings; and the **Economic Policy Uncertainty (EPU) Index** (Baker, Bloom & Davis,
policyuncertainty.com) — **confirmed accessible** (HTTP 200, a genuine public `.xlsx` download, no API key).
GPR is disclosed as a blocked candidate for a future session, not silently abandoned; EPU is pursued here.
Searched all of H1-H58's own results files for "policy uncertainty," "EPU," or "geopolitical risk" — no
match, genuinely new for this track.

## 2. Mechanism (RESEARCH_RULES.md 0.6)

The US Economic Policy Uncertainty Index (a monthly, newspaper-coverage-based academic measure of the
frequency of policy-related uncertainty discussion — tariffs, fiscal policy, regulation, monetary policy,
etc.) is a narrower, more specific construct than general market volatility (VIX, already tested and found to
show a wrong-signed same-day relationship, H16) or gold's own options-implied volatility (GVZ, already
validated as a magnitude, not direction, predictor, H50). The established academic literature on this index
(Baker/Bloom/Davis's own original work and subsequent gold-specific studies) has previously documented a
positive association between elevated policy uncertainty and gold's own price strength — **predicted sign:
positive**, following this specific, already-established literature (matching this project's own practice of
predicting a sign when a specific, citable mechanism literature exists, e.g. H51/H52, rather than defaulting
to two-sided for every new predictor regardless of context).

**Named loser**: an investor who prices gold-related exposure without accounting for elevated,
newspaper-measurable policy uncertainty — a distinct informational channel from general market-implied
volatility, since EPU is constructed from media coverage of policy debates, not derivative-market pricing.

## 3. Construction

- **Predictor**: EPU's own level (US News-Based Policy Uncertainty Index, monthly, z-scored using dev-block
  mean/std, frozen and applied unchanged to validation) for calendar month *m*.
- **Target**: gold's own return over the FOLLOWING calendar month, *m+1* (month-end close to month-end close,
  from the canonical Dukascopy M1 corpus resampled to daily, then aggregated to month-end).
- **Test**: `block_bootstrap_correlation`. **Disclosed sample-size caveat, stated up front**: monthly
  resolution over this track's own dev-block window gives a genuinely smaller sample (~180 months) than any
  daily/weekly-resolution predictor tested on this track — a real, expected power limitation, not a flaw
  discovered after the fact.
- **No data-availability restriction needed**: EPU's own coverage extends before this track's own dev-block
  start (2003-05-05) — the standard dev (2003-2018) / validation (2019-2022) / holdout (2023-2026, untouched)
  boundaries apply unchanged, the first hypothesis in the H50-H58 external-predictor family not requiring a
  coverage-driven restriction.

## 4. Decision rule (frozen, two-gate)

- **Gate 1 (dev, 2003-05-05 → 2018-12-31, i.e. approximately May 2003 → December 2018 by month)**:
  correlation must be positive AND p < 0.05.
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind)**: correlation must be positive AND p < 0.05.
- Both gates required for SUPPORTED. Holdout untouched.

## 5. Self-test plan

A synthetic panel with a known exact EPU(month m) → gold-return(month m+1) relationship, verifying the
one-month lag is applied correctly before touching real data.
