# Phase 5 — Hypothesis WWWWW Pre-Registration: Prior-Day Close-vs-Own-VWAP Predicts Next-Day Direction (Mean Reversion)

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 2 (validation) is run (RESEARCH_RULES.md 0.7/0.20).

## 1. Discovery-phase origin — an honest, disclosed sign reversal (RESEARCH_RULES.md 0.7, 0.20)

The original idea, motivated by standard institutional-execution literature (VWAP-benchmarked order flow):
closing above the day's own volume-weighted average price reflects late buying pressure paying a premium, a
sign of genuine, still-active demand that should CONTINUE into the next session. **Discovery-phase evidence
gathering (`scripts/prior_day_vwap_close_direction_evidence_gathering.py`) found the OPPOSITE**: a strong,
well-powered, correctly-titled-as-such REVERSAL, not continuation — unconditioned dev-block correlation
r=**−0.0897**, p=**0.0039**, n=1030. Closing well above own VWAP (top decile) was followed by a mean
next-day RTH move of **−11.63pt**; closing well below own VWAP (bottom decile) was followed by a mean
next-day RTH move of **+33.24pt**. **This pre-registration adopts the empirically-supported MEAN-REVERSION
direction, disclosed honestly as a reversal of the original hypothesis, exactly matching the precedent already
established for Hypothesis UUUUU this session** — Discovery may evolve (RESEARCH_RULES.md 0.20); what may not change
is the frozen construction once this document is finalized.

**Plausible, revised mechanism (0.6)**: closing well above the day's own volume-weighted average is more
consistent with an overextended, exhaustion-stage rally — buyers chasing price at an increasing premium to
where most of the day's actual volume traded, a classic late-stage-momentum/capitulation-buying signature —
than with sustainable, broadly-distributed demand. The mirror applies below VWAP (panic/capitulation selling).
**Named loser**: a participant extrapolating a day's own net price change without checking whether the closing
level reflects genuine, broadly-distributed conviction (a close near the day's own volume-weighted center) or
an overextended, thinly-participated premium/discount likely to mean-revert once the immediate emotional
pressure fades.

## 2. Novelty check, full log searched (`reports/variant_budget_log.jsonl`, 155 prior entries) — genuinely distinct

- **H_L** (`intraday VWAP-deviation reversion`) is the closest-named prior hypothesis, but tests something
  structurally different: a **SAME-DAY**, intraday mean-reversion trade — price deviating >0.5×ATR from a
  **full-Globex-session** VWAP (23:00 UTC boundary, includes overnight) reverts **back toward that same VWAP
  within the same session**, entered on a fresh-crossing signal. WWWWW is a **ONE-TRADING-DAY-LAGGED**
  predictor — yesterday's own **RTH-only** VWAP (09:30–16:00 ET bars exclusively, no overnight contribution)
  relative to yesterday's own RTH close, predicting **today's entire RTH session's own net move** — a
  different timescale (cross-session lag vs. same-session), a different VWAP definition (RTH-only vs.
  full-session), a different target (tomorrow's whole day vs. reversion back to today's own VWAP), and a
  different mechanism (information carried across a session boundary about the QUALITY of yesterday's own
  close, not mechanical same-day execution-algorithm rebalancing).
- **H_TTT** (`decisive session-VWAP cross momentum`) trades a same-day VWAP-crossing MOMENTUM bet (continuation
  away from VWAP after a decisive cross), 10-minute hold — same-session, momentum-framed, the opposite
  direction of trade logic from WWWWW's own cross-session reversion framing.
- **H_NN** (`overnight gap-fill reversion`) uses the raw close-to-close price gap as its predictor. Checked
  directly (not assumed): `close_vs_vwap` correlates with the **same day's own** `rth_move` at r=+0.87 — a
  real but non-perfect relationship, meaning a day can register very different `close_vs_vwap` readings even
  at similar net price changes, depending on where within the day's own volume-weighted activity the close
  settled. Checked further: the raw **AR(1) daily-return autocorrelation itself** (yesterday's own `rth_move`
  → today's own `rth_move`, unconditioned, never itself formally pre-registered as its own hypothesis in this
  project's 155-trial history) shows r=−0.0645, p=0.0387 — a real but WEAKER pattern than WWWWW's own
  r=−0.0897, p=0.0039. **A joint regression of both predictors together confirms WWWWW's own predictor is the
  more fundamental one, not a redundant restatement of the raw AR(1) pattern**: with both `prior_rth_move` and
  `prior_close_vs_vwap` included, `prior_rth_move`'s own coefficient becomes non-significant (p=0.365), while
  `prior_close_vs_vwap` remains significant (coef=−0.238, p=0.028) net of it — the VWAP-relative measure
  subsumes and explains the simpler daily-reversal pattern, not the reverse. This is a materially stronger,
  more informative claim than a plain "yesterday went up, expect reversion" test, and is not itself present
  anywhere in this project's own hypothesis roster.
- **H_R/H_CC/H_S family** (market-profile value-area breakdown) use a genuinely different construction (value
  area, not VWAP) at a different holding horizon (H_S's own 5-day hold).
- No other hypothesis in the full 155-entry log uses a lagged, cross-session RTH-only close-vs-VWAP predictor.

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month RTH bars (09:30–16:00 ET), dev block 2020-01-01 →
  2023-12-31 (already examined during Discovery per RESEARCH_RULES.md 0.20's explicit allowance), validation block
  2024-01-01 → 2024-12-31 (genuinely blind, untouched until Gate 2 below).
- **Daily RTH-only VWAP**: for each trading day D, `day_vwap = Σ(typical_price × volume) / Σ(volume)` over
  RTH bars only (`typical_price = (high+low+close)/3`), where `typical_price` and `volume` are each bar's own
  values — a purely within-RTH-session measure, no overnight contribution. Implementation:
  `scripts/prior_day_vwap_close_direction_evidence_gathering.py`'s `build_daily_close_vs_vwap`, reused
  verbatim (RESEARCH_RULES.md 0.11 — no logic re-derived after seeing this script's own dev-block output).
- **Predictor**: `prior_close_vs_vwap` = `(day D−1's own RTH close) − (day D−1's own RTH-only VWAP)`, lagged
  exactly one trading day (known well before day D's own RTH open).
- **Target**: `rth_move` = day D's own RTH net move (RTH close − RTH open).
- **Statistical test**: Pearson correlation (`scipy.stats.pearsonr`) between `prior_close_vs_vwap` and
  `rth_move`, across the full sample (no subset/threshold conditioning — a plain, full-sample correlation
  test, unlike H_VVVVV's own regime-conditioned subset construction).

## 4. Decision rule (frozen)

- **Predicted sign: NEGATIVE** (mean reversion — a high `prior_close_vs_vwap` predicts a negative `rth_move`,
  matching the Discovery-phase finding, disclosed honestly above as a reversal of the original hypothesis).
- **Gate 1 (dev block, already examined during Discovery — RESEARCH_RULES.md 0.20's explicit allowance)**: `r < 0`
  **AND** `p < 0.05`. **Already known**: r=−0.0897, p=0.0039 — **PASS**.
- **Gate 2 (validation block, genuinely blind)**: identical construction applied fresh to 2024 data (no
  threshold to freeze — this is a full-sample correlation test, not a subset classifier). `r < 0` **AND**
  `p < 0.05`.
- **Overall SUPPORTED only if both Gate 1 and Gate 2 pass.**

## 5. Variant budget

This is a new Phase 5 trial, to be logged as `H_WWWWW_prior_day_vwap_close_direction_mnq` once run. **MNQ
variant budget before this trial: 151 of 155 used, 4 remaining.**
