# Phase 5 — Hypothesis L: Intraday VWAP-Deviation Reversion

**Status: pre-registration fixed BEFORE any result is computed.** A genuinely new candidate, not previously
tested in this project and not part of the Phase 1 book catalog (#1-147) — developed directly from first
principles after Hypotheses A-K exhausted the readily-testable catalog
(`reports/PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §10-14) and Phase 11's broker research reached a blocker
requiring owner action (`reports/PHASE11_BROKER_RESEARCH.md`). Chosen over inventing a hypothesis from an
already-deprioritized, mechanism-unclear catalog item (day-of-week, MA-stretch/Bollinger) specifically because
this one has its own independently-derived, falsifiable mechanism, per RESEARCH_RULES.md §0.6's gate.

## 1. Mechanism and named loser

**Mechanism**: Volume-Weighted Average Price (VWAP) is a standard institutional execution benchmark — asset
managers and execution algorithms are frequently evaluated, and often contractually obligated, against how
closely their fills track the session's VWAP. When intraday price deviates meaningfully from the session's
cumulative VWAP, VWAP-benchmarked execution algorithms mechanically transact *against* the deviation (buying
when price is below VWAP, selling when price is above it) to keep their own average execution price on
track with the benchmark over the remainder of the session. This creates a real, mechanically-grounded
mean-reverting pressure back toward VWAP that is distinct from a generic "prices revert" prior.

**Named loser** (RESEARCH_RULES.md §0.6): momentum-chasing participants (short-horizon directional traders, stop-
triggered forced sellers/buyers) who push price away from VWAP immediately before VWAP-tracking execution
algorithms mechanically absorb the move and revert it — the same "someone crossed the spread and consumed
liquidity" mechanism RESEARCH_RULES.md §0.6 requires, here specifically tied to execution-benchmark-driven order
flow, not price action alone.

**Staleness gate (§0.7), stated honestly before any result**: VWAP-deviation trading is well known among
institutional/professional participants (it is a textbook execution-quality concept), though less
commonly discussed as a standalone retail entry signal than opening-range breakout or basic momentum. A
moderate-to-high staleness prior applies — closer to Hypothesis C (opening range) than to Hypothesis D
(low-ADX breakout timing), and this is stated now, not adjusted after seeing the result.

## 2. Session and VWAP definition

**Session boundary: 23:00:00 UTC**, reusing Phase 2's own already-audited, evidenced finding
(`reports/PHASE2_OHLCV_CORPUS_AUDIT.md` §3: the corpus's daily maintenance-break gap ends exactly at
23:00:00 UTC, CME's documented reopen instant) — not a new timezone assumption, a reuse of existing evidence.
Implemented in `engine/features/session_vwap.py`, verified against a hand-computed synthetic boundary case
(`scripts/validate_session_vwap.py`, all checks passed) before being used in this test, per this project's
"verify via boundary case" discipline.

**VWAP**: cumulative typical-price VWAP within a session — `cumsum((high+low+close)/3 * volume) /
cumsum(volume)`, resetting to zero accumulation at each 23:00 UTC boundary. Causal by construction: a bar's
VWAP value uses only that bar and all earlier bars in the same session.

## 3. Signal definition — fixed, stated before any result

- **Deviation threshold**: `0.5 x ATR(20)`, where ATR(20) is a plain 20-trading-day rolling mean of daily
  true range (`max(high-low, |high-prev_close|, |low-prev_close|)`), computed on **daily** bars and using
  only the **prior completed trading day's** value (causal — held constant through the entire current
  session, never updated intra-session). A volatility-normalized threshold is used instead of a fixed point
  value specifically to avoid the criticism that a single fixed point threshold would fire at a
  regime-dependent, arbitrary rate across 2020's high-volatility COVID crash vs. 2023's calmer conditions.
  `0.5` is a single, round, a priori multiple — not tuned, not searched over alternatives.
- **First 30 minutes of each session are excluded** from signal eligibility (VWAP is numerically unstable
  when accumulated volume is still small right after a session opens).
- **Fresh-crossing rule**: a signal fires only at the first bar where `|close - VWAP|` crosses from at-or-
  under threshold to over threshold (i.e., the immediately preceding eligible bar was within the threshold).
  This avoids re-firing on every bar while price remains extended, keeping signal count closer to genuine
  "bets" (RESEARCH_RULES.md §0.5 v15.2) rather than a single extended excursion inflating the count.
- **Side**: reversion-direction — short when `close - VWAP > threshold`, long when `close - VWAP < -threshold`.

## 4. Horizons and markout

5, 15, 30, and 60 minutes forward, using `engine/features/bar_markout.py` exactly as in every prior intraday
test (C, G) — no new markout infrastructure. **A horizon is excluded (dropped, not fabricated) if its target
bar falls in a different session than the signal bar** (crosses the 23:00 UTC boundary) — the reversion-to-
VWAP framing is meaningless once the VWAP itself has reset, so cross-session observations are not
comparable to within-session ones and must not be silently included.

## 5. Comparison, significance, and decision rule

Identical structure to Hypothesis G (`PHASE5_HYPOTHESIS_G_PREREGISTRATION.md` §5), for direct methodological
comparability across this project's two intraday tests:

- **Baseline**: the unconditional mean forward return at each horizon across the entire 2020-2023 continuous
  series (controls for MNQ's overall drift over the development block).
- **Significance test**: `block_bootstrap_mean` on the markout series at each horizon, block size = 30
  (1-minute bars), 5,000 bootstrap resamples, seed = 0, α = 0.05.
- **Decision rule — supported if, at ≥2 of the 4 horizons**: the markout is significant at α=0.05, in the
  positive (reversion-favorable) direction, AND its excess over the unconditional baseline is ≥ 2.0 MNQ
  points (the fixed materiality floor used in every Phase 5 trial to date).
- **Data**: 2020-2023 development block only. 2024/2025 untouched.

## 6. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 14/45 once run.
