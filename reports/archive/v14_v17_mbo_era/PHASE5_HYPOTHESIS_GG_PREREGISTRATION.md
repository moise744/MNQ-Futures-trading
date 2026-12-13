# Phase 5 — Hypothesis GG: Mechanism Development + Pre-Registration
## Mega-Cap Constituent Earnings-Reaction Predicts MNQ Index-Level Continuation

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed** — written
while the underlying AAPL/MSFT price and earnings-date data is still being fetched, matching this session's
established practice of freezing the design before the data that will test it is even in hand. Fifth new MNQ
hypothesis under the v17.4-raised 75-trial budget.

## 0. Why this candidate, and why it is not a near-duplicate of anything already closed

**Directly checked against Hypothesis AA** (`PHASE5_HYPOTHESIS_AA_RESULTS.md`, NVIDIA earnings), the one
obviously adjacent prior result: AA tested a **volatility difference-in-differences** around NVDA's own
after-hours earnings release (16:00-17:30 ET realized vol vs. ordinary days) — SUPPORTED, but explicitly
**descriptive only**, no directional claim, not tradable without options data AA itself never owned. AA's own
disposition explicitly flagged "extending this specific construction to other mega-cap constituents... a
legitimate future candidate but not pursued immediately... each would need its own justification." **This
candidate is not that extension** — it is a structurally different construction: not a volatility-regime
question, but a **directional continuation** question (does the reporting stock's own reaction direction
predict the *index's* forward direction), the post-earnings-announcement-drift (PEAD) literature's own
mechanism (Bernard & Thomas 1989 and the substantial subsequent literature) applied at the
single-constituent-to-index level, which — unlike a second vol-regime test — has genuine potential to produce
an actionable (Category B/C), not merely descriptive, finding if real.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

NDX-100 is a modified market-cap-weighted index; a small number of mega-cap constituents (AAPL, MSFT among the
largest) comprise a large fraction of total index weight. When one of these dominant constituents reports
earnings and its own stock shows a clear directional reaction on its first post-release trading session, this
is genuine new information relevant to the broader index's own aggregate value — but full information
diffusion into the *index-level* price may lag the *single-stock* reaction, since the index's moment-to-moment
price discovery is dominated by the combined order flow of hundreds of other constituents, and passive/
index-linked trading incorporates single-name news gradually across a trading session rather than
instantaneously. **Named loser**: participants trading the broader index without accounting for a dominant
constituent's own just-realized earnings reaction, information that continues diffusing into the index's own
price over the following sessions.

## 2. Timeframe justification (RESEARCH_RULES.md 0.16 compatibility check)

- **Signal timeframe**: the reporting company's own first full reaction session (same-day close-to-close return
  for a before-market-open release, next-day return for an after-market-close release) — a primary-source-
  grounded (SEC EDGAR 8-K filing timing, 0.15), objectively determined event.
- **Target timeframe**: 5 trading days forward from the *end* of that reaction session (the signal is fully
  realized before the target's own clock starts — no look-ahead), matching this project's established H_S/H_CC
  convention for direct comparability, not a fresh, untested number.

## 3. Construction (frozen)

- **Constituents**: AAPL and MSFT — the two largest NDX-100 weights after NVDA (already used for AA), chosen
  for genuine diversification from AA's own single-name test, not an arbitrary or exhaustive list. Pooled, not
  tested separately, to build one reasonably-powered sample rather than two small ones.
- **Earnings dates**: sourced directly from SEC EDGAR's own 8-K filing history (Item 2.02, "Results of
  Operations and Financial Condition"), the same primary-source, ground-truth methodology AA already
  established and validated for NVDA — not a third-party earnings-calendar site.
- **Signal**: `sign(reaction_session_return)` for the reporting stock — same-day return if BMO, next-day return
  if AMC; events with unknown timing are handled by using the same-day-through-next-day cumulative return as a
  conservative fallback that captures the reaction regardless of exact timing, disclosed explicitly if used.
- **Target**: MNQ's 5-trading-day-forward return (using the now-canonical `build_fully_corrected_profile` daily
  close series), starting from the trading day the reaction session's return is fully realized.
- **Direction-aligned test statistic**: `aligned = sign(reaction_session_return) × MNQ_fwd_ret_5d`.
- **Non-overlap handling**: AAPL and MSFT sometimes report in the same week during earnings season; events are
  pooled and sorted chronologically, and a minimum-gap filter (matching H_S/H_CC's own non-overlapping-bet
  convention) keeps only the first event of any pair whose 5-day forward windows would otherwise overlap —
  disclosed explicitly, not silently allowing correlated double-counting.
- **Significance test**: `block_bootstrap_mean`, block_size=1, n_bootstrap=5000, seed=0.
- **Materiality floor**: 2.0 MNQ points. **Alpha**: 0.05.

## 4. Decision rule (frozen)

**SUPPORTED** if `p < 0.05` AND `point_estimate > 0` AND `point_estimate > 2.0`. **NOT SUPPORTED** otherwise.
No constituent list, window, or threshold will be altered after results are seen.

## 5. Variant budget

Fifth trial under the v17.4-raised 75-trial ceiling (57/75 used before this trial, 18 remaining). Logged as
`hypothesis_id="H_GG_megacap_earnings_index_continuation"`, phase 5, once results are computed.
