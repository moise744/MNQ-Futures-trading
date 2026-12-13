# XAU/USD Phase 5 — Hypothesis H56 Pre-Registration: "Buy Gold" Google Search Interest and Gold's Own Forward Weekly Return

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** A genuinely new data TYPE
and participant base for this track — retail search-attention behavior — deliberately distinct from every
mechanism class already explored (options-market pricing, futures positioning, cross-asset prices/volatility,
calendar, session structure, macro rates).

## 1. Novelty check (RESEARCH_RULES.md 0.22)

Searched all of H1-H55's own results files for "Google Trends," "search interest," or "search attention" — no
match. No prior XAU/USD hypothesis has used search-behavior data. This track's own COT-positioning family
(H26/H34/H41/H42) captures institutional futures speculators; GVZ (H50) captures options-market pricing; VIX
(H53) captures broad equity sentiment — **none of these observes retail investors' own information-seeking
behavior directly**, a genuinely distinct participant base and data type. The MNQ track's own analogous
attempt (Hypothesis NNN, "stock market crash" search interest, a contrarian-fear-extreme construction on a
different instrument, different query, different presupposed sign) was NOT SUPPORTED — per RESEARCH_RULES.md 0.12,
this is not assumed to predict or transfer to this genuinely different query and instrument; H56 is tested
fresh, on its own evidence.

## 2. Mechanism (RESEARCH_RULES.md 0.6) — deliberately two-sided, sign not presupposed

Unlike MNQ's own Hypothesis NNN (which presupposed a contrarian-fear reading), "buy gold" search interest
admits two directly competing, equally plausible mechanisms, and this hypothesis does not presuppose which
one (if either) dominates — mirroring H2's own explicit "sign not presupposed" design on this same track:

- **(a) Contrarian retail-extreme mechanism**: a spike in "buy gold" search interest reflects retail investors
  piling in only after a rally has already run — a well-documented behavioral pattern (retail tends to chase
  already-realized gains, not anticipate them) — predicting a NEGATIVE relationship (elevated search interest
  → weaker forward returns, the extreme search interest itself marking a local top).
- **(b) Genuine leading-demand mechanism**: rising search interest reflects rising actual retail buying
  activity translating into real demand flow, which itself supports further price appreciation — predicting a
  POSITIVE relationship (elevated search interest → stronger forward returns, a momentum/self-reinforcing
  story).

**Named loser, stated for whichever sign the data supports**: under (a), a retail investor who buys gold
specifically because search/media attention has made it salient, entering after the move that generated the
attention has already happened. Under (b), a trader who dismisses retail search interest as pure noise,
missing a genuine early signal of building demand flow before it is fully reflected in price.

## 3. Construction

- **Predictor**: US Google Trends search interest for the query **"buy gold"**, native weekly resolution
  (Google Trends automatically returns weekly, not daily, buckets for a multi-year query window — the same
  behavior already confirmed and handled by the MNQ track's own Hypothesis NNN).
- **Target**: gold's own return over the FOLLOWING calendar week (Monday's own first available trading day's
  open to Friday's own last available trading day's close), computed from the canonical Dukascopy M1 corpus
  via `engine.xauusd_corpus.resample(df, "1D")` — never the same week as the search-interest reading itself
  (forward-looking only, matching H50's/H53's own already-established lag discipline).
- **Test**: `block_bootstrap_correlation` between search interest and the following week's return. **No sign
  is predicted in advance** — Gate 1 tests only for a non-zero relationship (two-sided significance), and the
  observed sign is reported and interpreted honestly against mechanisms (a) and (b) above, whichever it is.
- **Disclosed data-availability note, found via a direct technical check BEFORE any correlation result was
  computed (RESEARCH_RULES.md 0.7 — this is a data-behavior discovery, not a re-specification after seeing a
  result)**: Google Trends automatically returns coarser resolution for very long single-request windows —
  empirically confirmed a 5-year window (2004-2008) returns native weekly data (7-day spacing, 262 rows), while
  the originally-intended full 15-year dev window (2004-2018) collapsed to monthly resolution (31-day spacing),
  caught by this script's own resolution-verifying assertion before any real data was analyzed. Concatenating
  multiple separately-fetched sub-windows would reintroduce Google Trends' own well-known relative-rescaling
  pitfall (each fetch is independently normalized to its own 0-100 scale) — deliberately not attempted, per
  this project's own preference for the simpler, more robust design (RESEARCH_RULES.md 0.13). **The dev block is
  therefore restricted to a single native-weekly-resolution window, 2014-01-01 → 2018-12-31 (5 years,
  immediately preceding the track's own already-established validation block)** — this track's own
  validation (2019-2022, 4 years) and reserved holdout (2023-2026) boundaries are unchanged.

## 4. Decision rule (frozen, two-gate, two-sided)

- **Gate 1 (dev, 2014-01-01 → 2018-12-31)**: |r| significance at p < 0.05 (two-sided — either sign counts).
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind)**: same sign as Gate 1's own observed sign,
  AND p < 0.05.
- Both gates required for SUPPORTED. Holdout (2023-01-01 → 2026-08-07) untouched.

## 5. Self-test plan

A synthetic panel with a known exact search-interest → next-week-return relationship, verifying the week-lag
is applied correctly (search interest for week S predicts the return of week S+1, never week S itself) before
touching real data — mirroring the already-established H50/H53 lag-verification pattern.
