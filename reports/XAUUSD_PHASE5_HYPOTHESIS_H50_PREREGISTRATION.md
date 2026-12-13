# XAU/USD Phase 5 — Hypothesis H50 Pre-Registration: GVZ (Gold VIX) Level Predicts Gold's Own Forward Realized Range

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20). Nothing below may be adjusted
after seeing the dev-block or validation-block result.** Owner-authorized budget raise, 2026-08-29 (`declared`
50→65, `xauusd_track.variant_budget`), explicitly scoped to XAU/USD only — the three FX pairs (USD/JPY,
EUR/USD, GBP/USD) remain at their own separate 40/40, unaffected and not to be touched without a further,
separate authorization.

## 1. Novelty check (RESEARCH_RULES.md 0.22), performed before proposing this candidate

Searched every existing XAU/USD results file (`reports/XAUUSD_PHASE*_HYPOTHESIS_*RESULTS.md`, H1 through H49)
and the track's own consolidated synthesis documents for any prior use of GVZ, "gold VIX," gold's own implied
volatility, or a realized-volatility-forecasting (as opposed to return-direction) construction. **No match —
genuinely new.** The track's two prior volatility-related findings (H12: pre/post-FOMC realized-volatility
compression/expansion; H30: the same, generalized to NFP) are both **descriptive-only, event-conditioned**
studies with no forecasting predictor at all, explicitly disclosed in both results files as unable to become a
tradable finding "without options data this project doesn't own." H50 is the first hypothesis on this track to
actually use options-market-implied information (GVZ) as a predictor, closing exactly the gap H12/H30 both
flagged as blocking further progress.

## 2. Mechanism (RESEARCH_RULES.md 0.6)

**GVZ (CBOE Gold ETF Volatility Index, ticker GVZ, "the gold VIX")** is a real-time index of the market's own
30-day forward-looking expected volatility for GLD (the largest physically-backed gold ETF), derived from GLD
option prices via the same VIX-style methodology CBOE uses for equity-index volatility. It is a genuinely new
information source for this track — every prior XAU/USD hypothesis measured either gold's own price/volume
history or a related cash-market series (yields, other currencies, other commodities, CFTC futures
positioning); none used a derivatives market's own priced expectation of gold's future volatility.

**This is the direct options-market analogue of the single most successful research direction on this
project's MNQ track** (Hypotheses XXXX/AAAAA/BBBBB/NNNNNN/PPPPPP/OOOOOO — VIX and MNQ's own microstructure
jointly forecasting MNQ's own forward realized range, several of them among the most robust, best-replicating
findings this entire project has produced) — never previously attempted on XAU/USD, despite XAU/USD's own
already-established, decisive H12/H30 findings that its realized volatility genuinely, predictably clusters
around known information events. GVZ is the natural next step: instead of a purely descriptive "volatility
compresses/expands around scheduled events" finding, GVZ asks whether the options market's own PRICED level of
expected volatility — reflecting the aggregate of every known event, positioning consideration, and
macro concern priced into GLD options at any given moment, not merely a handful of scheduled dates — carries
genuine forward-predictive content for gold's own realized range.

**Named loser (RESEARCH_RULES.md 0.6)**: a trader or risk manager who prices gold-related exposure (a stop distance, a
position size, a hedge ratio) using a "typical" or historically-averaged volatility assumption, ignoring that
the options market has already, at that moment, priced in elevated or depressed expected volatility via GVZ —
systematically under- or over-estimating near-term risk relative to information already publicly available
and priced.

## 3. Construction — the raw edge test (RESEARCH_RULES.md 0.2), no entry/execution layer

- **Predictor**: GVZ's own daily close on trading day *t* (source: FRED series `GVZCLS`, public CSV endpoint,
  no API key — `data/external_macro/fred_gvzcls.csv`, fetched 2026-08-29, coverage 2008-06-03 → present).
- **Target**: gold's own realized RANGE (high − low) over the FOLLOWING calendar day, *t+1*, computed from the
  canonical Dukascopy M1 corpus resampled to daily bars (`engine.xauusd_corpus.resample(df, "1D")`, the
  identical, already-established convention used by H21/H37 for this track's own prior daily/weekly work).
- **Causality (no lookahead)**: GVZ's own day-*t* close reflects the US options market's close (~16:15 ET,
  i.e. mid-to-late afternoon UTC on day *t*) — well before gold's own day-*t+1* UTC calendar day begins at
  00:00 UTC. GVZ_t is therefore fully known and public before the target window opens.
- **Test**: `block_bootstrap_correlation` (Pearson correlation between GVZ_t and range_{t+1}), matching the
  correlation-based methodology already used throughout this track (H5, H6, H7, H8, and others) and the
  block-bootstrap tool this project's own standards require over a naive t-test/correlation p-value.
- **Predicted sign: positive** (higher priced-in expected volatility → wider realized forward range).
- **Disclosed sample-coverage note (RESEARCH_RULES.md 0.18/0.19, stated up front, not discovered mid-analysis)**: GVZ
  data begins 2008-06-03, materially after this track's own established dev-block start (2003-05-05). The
  dev-block gate for this hypothesis is therefore run on the GVZ-available subset of the dev block
  (2008-06-03 → 2018-12-31) — a data-availability-driven restriction of the existing dev-block boundary, not a
  new or differently-chosen boundary. The validation block (2019-01-01 → 2022-12-31) is used in full, since
  GVZ fully covers it. **The track's own holdout (2023-01-01 → 2026-08-07) remains untouched — reserved
  exactly as this track's own standing discipline requires, not spent on this or any first-authorized trial.**

## 4. Decision rule (frozen, two-gate — dev and validation; holdout untouched)

- **Gate 1 (dev, 2008-06-03 → 2018-12-31)**: correlation must be positive AND p < 0.05.
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind)**: correlation must be positive AND p < 0.05.
- **Both gates required for SUPPORTED.** If Gate 1 fails, Gate 2 is not run (matching this project's own
  standing convention throughout both tracks).
- No materiality-floor gate is specified for this trial — this is explicitly a raw-edge/forecasting-content
  test (RESEARCH_RULES.md 0.2), not yet a trading design; no stop, target, cost, or execution assumption is made here.

## 5. What this trial does and does not license (RESEARCH_RULES.md 0.2, 0.17)

If SUPPORTED, this establishes a validated raw EDGE (magnitude-forecasting) finding only — it does not by
itself constitute a trading strategy, and does not license any specific execution design without further,
separately-logged Stage 2 work (0.14). It would, however, directly answer H12/H30's own long-standing,
explicitly disclosed limitation ("cannot become a tradable edge without options data this project doesn't
own") for the first time on this track.

## 6. Self-test plan (run before touching real data, RESEARCH_RULES.md 0.7)

A synthetic 4-day panel with a known, exact GVZ-t → range-(t+1) relationship, verifying: (a) the join is
correctly offset by exactly one day (GVZ_t paired with range_{t+1}, never range_t); (b) the correlation
recovers the exact synthetic relationship; (c) no row uses a GVZ value from the same or a later date than its
own paired range.
