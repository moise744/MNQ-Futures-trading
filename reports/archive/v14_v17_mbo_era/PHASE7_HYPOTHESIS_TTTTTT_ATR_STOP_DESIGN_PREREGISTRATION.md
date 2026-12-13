# MNQ Phase 7 (Execution/Risk-Management Research) — Hypothesis TTTTTT: ATR(20)-Based Stop-Loss Overlay

**Frozen BEFORE any result is seen (RESEARCH_RULES.md 0.7/0.19/0.20).** Stage 2 execution-layer research on an
already-validated Discovery-phase finding (Hypothesis TTTTTT, ★ SUPPORTED ★) — not a new Discovery-phase
hypothesis, not logged against the (nearly-exhausted) MNQ variant budget, matching this project's own
established precedent for Stage 2 execution-design work (e.g., the FX & XAU/USD track's own Hypothesis I
stop-loss variant, RESEARCH_RULES.md v17.263, explicitly "not logged against any pair's variant budget"). RESEARCH_RULES.md
0.19 nonetheless requires this risk-management overlay to be specified in full BEFORE backtesting, exactly
like an entry signal — this document does that.

## 0. Why this is a genuinely fresh computation, not a re-test of anything already seen

TTTTTT's own already-published performance figures (the Phase 5 result, the first-pass backtest, and the
Phase 9 combined-strategy assembly) all use a FIXED TIME EXIT ONLY — hold exactly 10 trading days, no
stop-loss of any kind. **No prior work in this project has ever computed TTTTTT's own performance WITH a
stop-loss applied** — this is a genuinely new quantity, not something already known from the GEX-regime-split
exploration that made the earlier "GEX-conditioned entry filter" idea untestable. This deliberately avoids
that exact trap: rather than re-examining GEX as an ENTRY filter (already explored, contaminated), this tests
a completely different execution-layer question — does adding a standard, already-established risk-management
stop change TTTTTT's own risk-adjusted profile — using GEX for nothing at all in this design.

## 1. Design (frozen)

- **Entry**: TTTTTT's own frozen, already-validated signal, unchanged — long when the 20-day rolling
  insider-flow signal exceeds its own trailing 252-day causal median (reusing
  `scripts/phase5_hypothesis_tttttt_ndx_insider_flow.py`'s `load_insider_signal`, RESEARCH_RULES.md 0.11), entered
  sequentially (non-overlapping, matching the already-published first-pass backtest's own convention).
- **Stop-loss**: **1.5×ATR(20)**, the SAME multiplier and window already established and reused repeatedly
  elsewhere in this project (e.g. Hypotheses XXX, AAAAAA, H_AAAAAA) — not a new, tuned-for-this-test choice.
  ATR computed from daily RTH-session OHLC via `build_daily_atr` (reused verbatim from
  `scripts/phase5_hypothesis_aaaaaa_zzzzz_magnitude_filtered_execution.py`, RESEARCH_RULES.md 0.11), shifted one day
  for causality (the ATR value used at entry reflects only information available strictly before that day).
- **Stop mechanics**: computed once at entry (matching this project's own established convention, e.g. H_S's
  own ATR stop, fixed for the full holding period), checked against each subsequent day's own daily LOW (long
  position) across the 10-trading-day hold; if breached on day k, exit at the stop price on day k; otherwise
  exit at day 10's own close (the original TTTTTT exit rule, unchanged).
- **Costs**: MNQ's own established round-trip cost tiers (RESEARCH_RULES.md 0.4: LOW 0.5pt / MEDIUM 1.0pt / HIGH
  2.0pt), netted out of every trade — identical convention to the Phase 9 combined-strategy report.
- **Split**: dev = 2020-01-01 to 2023-12-31; validation = 2024-01-01 to 2024-12-31 (2025 remains the
  permanently-spent one-shot holdout, not touched).

## 2. What is being compared, and how it will be judged

The with-stop design's own mean net return, win rate, Sharpe-like ratio, and max drawdown will be reported on
BOTH the dev and validation blocks, and compared directly against the ALREADY-PUBLISHED no-stop baseline for
the identical entry population (`reports/PHASE6_HYPOTHESIS_TTTTTT_FIRST_PASS_TRADE_BACKTEST.md`'s own
n=68-trade, full-period figures, and freshly-computed dev/validation-only splits of that same baseline for a
like-for-like comparison). This is explicitly a head-to-head execution-design comparison (RESEARCH_RULES.md 0.2),
**not a SUPPORTED/NOT SUPPORTED gate** — there is no predetermined "pass" threshold; the honest outcome could
be that the stop helps, hurts, or makes no material difference, and all three are reported plainly.

## 3. What would make this a meaningful improvement vs. a genuine downgrade

A meaningful improvement: the stop materially reduces max drawdown and/or improves the Sharpe-like ratio
without a large reduction in mean net return (the classic "trim the tail, keep the edge" pattern already seen
elsewhere in this project, e.g. the FX track's own Hypothesis I Variant C). A genuine downgrade: the stop cuts
off trades that would have recovered, reducing mean return substantially more than it reduces drawdown/variance
— disclosed honestly either way, per RESEARCH_RULES.md 0.6/0.20.
