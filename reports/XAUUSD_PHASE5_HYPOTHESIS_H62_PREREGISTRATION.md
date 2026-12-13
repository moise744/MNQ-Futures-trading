# XAU/USD Phase 5 — Hypothesis H62 Pre-Registration: S&P 500 Sell-Off (Forward-Lagged) vs. Gold's Own Next-Day Return

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** With this track's own variant
budget down to its final 2 trials, this candidate was chosen deliberately, not reflexively — a genuinely new
instrument (a direct equity-index price series, not an options-implied volatility index) and a genuinely
different design (forward-lagged, not contemporaneous) from the closest existing test, H16.

## 1. Novelty check (RESEARCH_RULES.md 0.22)

H16 (Safe-Haven Co-Movement with Risk-Off Stress) explicitly tested VIX (options-implied volatility), and its
own pre-registration explicitly named, as a legitimate, distinct future variant not itself tested there: *"a
different risk proxy (e.g., an equity index directly)"* — this trial is exactly that named variant, made
concrete for the first time. H16's own construction was also explicitly **contemporaneous** (same-day
co-movement, by its own stated design, since a same-period safe-haven reallocation was the specific claim
being tested there). This trial is deliberately **forward-lagged** instead — a materially different design,
applying the H19 lesson (this track's own standing discipline: any claim of genuine forward-predictive content
must be tested in its lagged form as the primary test, not an afterthought) to a mechanism H16 never tested in
this form. Searched every prior XAU/USD hypothesis (H1-H61) for "S&P 500," "GSPC," or "equity index return" as
a direct predictor — no match; genuinely new.

## 2. Data-access confirmation (RESEARCH_RULES.md 0.18)

**S&P 500 (^GSPC)** daily close, Yahoo Finance's public, no-auth chart API — the exact download method already
established and verified this session for BTC-USD (and, in the MNQ track's own prior work, for DXY),
RESEARCH_RULES.md 0.11. `scripts/download_sp500_full_history.py`, `data/external_macro/sp500_daily_full_history.csv`,
14,286 daily observations, 1970-01-02 to 2026-08-28. **Boundary-case check performed and passed**: the
well-documented 2009-H1 financial-crisis trough (676.53, within the expected [600, 800] range) and the
post-2022 bull-market high (7,798.99, well above the expected 4,000 floor) are both present in the fetched
series.

## 3. Mechanism (RESEARCH_RULES.md 0.6)

A sharp decline in a broad, liquid US equity index is a direct, unambiguous signal of a risk-off event —
distinct from VIX, which measures *option-implied forward-looking* volatility expectations, not the realized
equity move itself. The classic "flight to safety" thesis proposes that a broad equity sell-off triggers
subsequent portfolio reallocation toward safe-haven assets, including gold — but this reallocation is
proposed here to occur with a **short lag** (institutional rebalancing, margin-driven forced-selling
liquidity dynamics settling out, and cross-asset reallocation decisions typically taking at least a session to
execute at scale), rather than instantaneously within the same trading session — directly testing H16's own
Phase-1-flagged caveat that acute, liquidity-driven crises can show gold initially selling off *alongside*
risk assets (same-day), with "any safe-haven bid emerging only later." **Predicted sign: NEGATIVE** — a
negative S&P 500 return on day *t* predicts a positive gold return on day *t+1*.

**Named loser**: an investor who reacts to a broad equity sell-off by immediately, same-day, reallocating into
gold — H16's own already-tested contemporaneous relationship found no clean same-day pattern in this form
(gold vs. VIX specifically); this trial's own named loser is instead someone who assumes gold offers no
forward-predictive reaction at all to a realized equity shock, missing a next-session drift.

## 4. Construction

- **Predictor**: S&P 500's own daily return on day *t* (simple percentage return, close-to-close).
- **Target**: gold's own return on the FOLLOWING trading day, *t+1* (from the canonical Dukascopy M1 corpus,
  resampled to daily) — genuinely forward-lagged, never contemporaneous.
- **Date alignment**: S&P 500 trades on the NYSE calendar; gold trades nearly continuously (Sunday evening
  through Friday evening, New York time). The predictor's own trading day *t* is matched to gold's own next
  available trading day strictly after S&P 500's own date *t* (correctly skipping weekends/holidays on either
  side).
- **Test**: `block_bootstrap_correlation`.

## 5. Decision rule (frozen, two-gate)

- **Gate 1 (dev, 2003-05-05 → 2018-12-31)**: correlation must be negative AND p < 0.05.
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind)**: correlation must be negative AND p < 0.05.
- Both gates required for SUPPORTED. Holdout (2023-01-01 → 2026-08-07) untouched.

## 6. Self-test plan

A synthetic panel with a known exact S&P-return(day t) → gold-return(day t+1) relationship, verifying the
one-day-forward lag and the correct weekend/holiday-skip date alignment before touching real data — this is
the same kind of boundary case H61's own self-test already exercised for a different predictor, reused as a
verified pattern (RESEARCH_RULES.md 0.11).
