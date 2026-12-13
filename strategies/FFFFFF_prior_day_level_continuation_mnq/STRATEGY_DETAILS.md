# Strategy: Prior-Day-Level Continuation (H_FFFFFF, MNQ)

**⚠️ CRITICAL CORRECTION, 2026-08-27 — STATUS DOWNGRADED TO NOT VIABLE AS SPECIFIED. DO NOT TRADE THIS AS
DOCUMENTED BELOW.** A Replay Validation (`reports/PHASE10_FFFFFF_REPLAY_VALIDATION_AND_OVERNIGHT_GAP_
CORRECTION.md`) found that **96.7% of this strategy's entire reported profit comes from the 40.8% of trades
whose own "touch" was actually an OVERNIGHT GAP** (price already beyond yesterday's level by the time the
9:30 ET session opens) — **not** a genuine intraday first-test of the level the way this document's own §1
describes. The deployed Pine Script, by explicit and correct design, never pre-arms an order overnight, so it
cannot realistically achieve the entry price this profit assumes for that 41% of trades. **Once overnight
gaps are excluded — the ONLY population the deployed script can actually trade — the remaining edge is not
statistically significant (mean +1.69pt/trade, p=0.19, n=709).** Every number in §4-§7 below is the ORIGINAL,
now-superseded, idealized-entry result — read `reports/PHASE10_FFFFFF_REPLAY_VALIDATION_AND_OVERNIGHT_GAP_
CORRECTION.md` in full before relying on anything in this file. §7a's own stop-integrity check (same day, a
few hours earlier) found no bug in the stop mechanic itself — that finding stands; it was the follow-on
Replay Validation, prompted by the same "verify everything" request, that found this far more consequential
issue. This strategy is **withdrawn from active deployment consideration**, matching this project's own
precedent for JJJ (MNQ) and H47 (XAU/USD), both similarly corrected after a different execution-realism issue
was found. It is kept here, uncorrected below except for this banner and §7a, for reference and because the
overnight-gap subset itself (p=0.0000, 79.6% win rate) is a genuine, strong, separately-testable lead — see
the correction report's own §6.

**Original status line, no longer current, preserved for context**: research-validated (Phase 5 formal gates
passed both dev and validation blocks; CPCV/leave-one-month-out robustness confirmed at 100%), then selected
as the single recommended candidate out of the entire H_CCCCCC signal family via a comprehensive 22-section
decision characterization — not yet paper- or live-traded, and the Pine Script below has not been
compile-tested in TradingView (see §8).

## 1. The edge, explained in plain language

MNQ tends to **continue**, not reverse, the first time each day it reaches the **prior trading day's own
regular-trading-hours (09:30–16:00 ET) high or low**. The working mechanism (RESEARCH_RULES.md 0.6, not independently
proven, but the strategy is traded on its own statistical merits regardless): yesterday's own session extremes
are a level where a concentration of resting orders naturally accumulates — stop-losses from traders who faded
it yesterday, profit-taking from traders who rode a move toward it, and fresh breakout orders watching it
today. The first test of that level in a new session tends to trigger genuine follow-through as that resting
concentration is consumed, rather than a clean rejection. Named loser: a trader fading the very first touch of
yesterday's high/low, expecting the reversal this mechanism argues is actually the less likely outcome on a
level's own first test of the day.

## 2. Exact rules (as tested and as coded)

- **Universe**: MNQ continuous front-month futures, 1-minute bars, RTH only (09:30–16:00 ET).
- **Levels**: the prior completed RTH session's own high and low, fully known before today's session opens.
- **Signal**: the first 1-minute bar of the day whose own high reaches the prior day's high (a "resistance
  touch") → **long**; separately, the first bar whose own low reaches the prior day's low (a "support touch")
  → **short**. Only the first touch of each level type per day is tradeable — a level reached while a position
  from the *other* level is already open is permanently forfeited for the rest of that day, whether or not a
  trade was actually taken on it.
- **Entry**: at the exact level price (a resting stop order), not the touch bar's own high/low.
- **Stop-loss**: 0.5×ATR(20), where ATR(20) is a 20-session rolling average True Range computed from
  RTH-session-only daily OHLC (never the full 24-hour range), lagged one full session so the value used for
  any day's trades reflects only the 20 sessions strictly before that day.
- **Exit**: 10 minutes after entry (10 one-minute bars), at that bar's own close, or the stop, whichever comes
  first.
- **Direction**: both long and short, both independently profitable (§4).
- **Holding period**: intraday only by construction (10-minute maximum hold) — satisfies RESEARCH_RULES.md 0.23's
  intraday-only requirement for the MNQ track's final deployed strategy natively.
- Only one position at a time (no pyramiding).

## 3. Full trade-by-trade / daily / weekly / monthly data files

For inspecting the actual performance directly, rather than only the summary statistics below:

- `trade_log.csv` — every one of the 1,198 individual trades: date, level type, direction, entry/exit time
  (NY), holding minutes, entry/stop/exit prices, exit reason (stop or time), gross and net (MEDIUM-tier cost)
  return in both points and dollars, and MAE/MFE.
- `daily_performance.csv` — every one of the 1,291 trading days in the sample (2020-01-02 → 2024-12-31),
  including the ~14.8% of days with no trade (shown as 0), with gross/net P&L and win rate per day.
- `weekly_performance.csv` — every week that had at least one trade (254 weeks), with gross/net P&L per week.
- `monthly_performance.csv` — every one of the 60 calendar months, with trade count, gross/net P&L, win rate,
  and that month's own best/worst individual trade.

All four are reproducible from `scripts/export_ffffff_trade_logs.py`, which reuses the same already-verified
trade-reconstruction module (`scripts/characterize_decision_common.py`) used throughout the decision
characterization — every figure in these files is independently confirmed to match the totals already
published in this document and in `reports/PHASE6_CCCCCC_FAMILY_CHARACTERIZATION_FULL_EVIDENCE.md` exactly
(sum of monthly gross P&L = 36,566.38pt, mean = 609.44pt/month, 59 of 60 profitable months).

## 4. How it actually performed (2020-2024, dev+validation pooled, gross unless noted)

| Metric | Value |
|---|---|
| n trades | 1,198 (984 dev, 214 validation) |
| Win rate | 64.0% |
| Mean per trade (gross) | +30.52pt ($61.05) |
| Mean per trade (net, MEDIUM cost tier, 1.0pt RT) | +29.52pt ($59.05) |
| Profit factor | 4.26 |
| Payoff ratio | 2.372 |
| Total gross P&L | +36,566.38pt ($73,132.76) |
| Max drawdown | 391.50pt ($783.00) |
| Avg/median trades per day | 0.928 / 1 (85.2% of days give a signal) |
| Trades/month | ~19.5 |
| Profitable months | 59/60 (98.3%) |
| Losing years | 0 of 5 (2020-2024) |
| Long-side mean / win rate / max DD | +28.44pt / 65.4% / 248.25pt |
| Short-side mean / win rate / max DD | +33.08pt / 62.4% / 219.50pt |

**Gate results** (`reports/PHASE5_HYPOTHESIS_FFFFFF_RESULTS.md`): Gate 1 (dev, n=984): mean=+27.8563pt,
p=0.0000 — PASS. Gate 2 (materiality floor, 2.0pt): PASS. Gate 3 (validation, n=214, genuinely blind):
mean=+42.7842pt, p=0.0000 — PASS (validation stronger than dev, not weaker). Overall **SUPPORTED**.

**Robustness** (`reports/PHASE10_HYPOTHESIS_FFFFFF_CPCV_ROBUSTNESS.md`, budget-free): 28 of 28 combinatorial
CPCV paths (100%) BOTH correctly signed AND independently significant; all 60 of 60 leave-one-calendar-month
exclusions stay correctly signed and independently significant at p=0.0000 — the most robust result this
project's methodology has produced for this signal family.

## 5. Why this candidate, not one of its five siblings

A comprehensive, budget-free 22-section decision characterization (`reports/PHASE6_CCCCCC_FAMILY_
CHARACTERIZATION_FULL_EVIDENCE.md`, `_DECISION_RECOMMENDATION.md`) compared all five executable designs on the
identical underlying prior-day-level mechanism:

| Candidate | Stop | Hold | Mean/trade | Max DD | Profit factor | Execution-realistic? |
|---|---|---|---|---|---|---|
| H_DDDDDD | 1.5×ATR | 30min | +31.03pt | 712.50pt | 2.95 | Yes |
| H_EEEEEE | 0.5×ATR | 30min | +30.74pt | 717.74pt | 2.91 | Yes |
| **H_FFFFFF (this strategy)** | **0.5×ATR** | **10min** | **+30.52pt** | **391.50pt** | **4.26** | **Yes** |
| H_HHHHHH | 0.5×ATR | 10min | +47.43pt (theoretical) | 291.00pt | 8.63 | **No — see below** |
| H_IIIIII | 0.5×ATR | 10min | +88.22pt (theoretical) | 85.75pt | 30.30 | **No — see below** |

H_DDDDDD/H_EEEEEE share this exact signal population (touch yesterday's high/low, unconditioned) but hold for
30 minutes instead of 10 — this achieves essentially the same average edge while carrying roughly **double**
the maximum drawdown, since the wider hold window lets more trades drift meaningfully further against the
position before the (rarely-binding) stop or the time exit ends them. H_FFFFFF's 10-minute hold captures
almost the same edge with materially less downside.

H_HHHHHH and H_IIIIII restrict to touches where the triggering bar's own **close** ends up meaningfully beyond
the level ("confirmed"/"top-tercile overshoot" touches) — their much larger theoretical edges come from
selecting only the touches that, in hindsight, already moved the most within their own triggering bar. The
decision characterization found this is **not a realistically executable signal**: the filter condition
itself (how far the bar's close ends up beyond the level) is only knowable once that bar has already closed,
so the entry price their own reported P&L assumes (the original, pre-move level) is never actually obtainable
in real time. Modeled at the earliest realistically achievable entry (the confirmation bar's own close), both
candidates collapse to roughly breakeven: H_HHHHHH from +47.43pt to **−0.56pt**/trade (73.0%→53.4% win rate),
H_IIIIII from +88.22pt to **−1.97pt**/trade (86.9%→52.5% win rate). This does not invalidate either
hypothesis's own frozen, pre-registered test (both were tested exactly as specified and correctly found
significant on the touch-price construction) — it means neither, as currently specified, describes a design a
real account could actually trade to realize the reported edge.

Section 18 of the full-evidence report also found the five candidates are really only **two** underlying
signal families, not five independent edges: DDDDDD/EEEEEE are 99.8-100% signal-identical; every one of
HHHHHH's trades is a subset of FFFFFF's, and every one of IIIIII's trades is a subset of both. H_FFFFFF is the
member of that family combining full execution realism with the best risk-adjusted performance.

## 6. Cost sensitivity (per-trade, 1 contract, $2/point — `reports/PHASE6_CCCCCC_FAMILY_CHARACTERIZATION_
FULL_EVIDENCE.md` §8)

| Cost tier | Net mean/trade | % of gross edge consumed |
|---|---|---|
| GROSS | +30.52pt ($61.05) | 0.0% |
| LOW (0.5pt RT) | +30.02pt ($60.05) | 1.6% |
| MEDIUM (1.0pt RT) | +29.52pt ($59.05) | 3.3% |
| HIGH (2.0pt RT) | +28.52pt ($57.05) | 6.6% |
| STRESS (3.0pt RT) | +27.52pt ($55.05) | 9.8% |

Cost is not the binding constraint at any realistic assumption — even the STRESS tier (6× this project's own
LOW-tier convention) consumes under 10% of the gross edge.

## 7. Trade duration / execution character

Every trade holds either the full 10-minute window or exits early on a stop; the stop binds on just 0.2%
(dev) / 0.5% (validation) of trades — in practice, the fixed-minute time exit is the real risk control, not
the stop, though the stop remains genuine tail-risk insurance for a scenario that has not yet occurred in this
5-year sample. MAE is on average positive (+7.75pt) — trades are, on average, never meaningfully underwater
relative to entry before resolving. Time-to-MFE and time-to-MAE both average under 5 minutes; for winning
trades, ~74% of the eventual profit is typically realized by minute 5 of the 10-minute hold.

**Why the stop almost never binds — quantified explicitly, added 2026-08-27 after a direct owner-requested
integrity check (§7a below)**: ATR(20) here is a 20-*trading-day* rolling True Range (daily RTH high/low/
close, §2), not an intraday one — reused deliberately from the AAAAAA/ZZZZZ candidate's own already-built
ATR function (RESEARCH_RULES.md 0.11) rather than a mistake specific to this hypothesis, but its own natural scale
was never re-examined once the hold time shrank from that candidate's own near-full-session hold down to
FFFFFF's 10 minutes. The resulting `stop_distance` across the 1,198-trade sample ranges from **48.55pt to
266.36pt, averaging 129.13pt** (§2's own 0.5× multiplier applied to a typical 20-day ATR of ~100-530pt) — on
the order of *half a typical full trading session's own range*, not a distance a genuine 10-minute price move
would often reach. **The practical implication, stated plainly**: for 1,195 of 1,198 trades, this strategy's
actual downside on any single trade is bounded only by whatever MNQ happens to do in 10 minutes, not by the
labeled "stop" — the single worst *unstopped* (time-exit) trade in the full 5-year sample lost **172.5pt
($345/contract)** on 2022-05-11. The stop itself only ever engages on a genuine outlier move (its 3 real
occurrences: 2022-09-21, 2023-01-06, and the FOMC decision minute of 2024-09-18, where the single 14:00 ET
bar's own range spanned 244 points) — a real, working tail-event backstop, just not the strategy's own
primary risk control at this hold time. Not itself a defect in the frozen, already-validated construction
(§4's own performance figures already fully reflect this — the backtest is not concealing anything), but a
property worth understanding clearly before sizing a live position: the effective per-trade risk is closer to
"whatever a 10-minute MNQ move can realistically do" (empirically, up to ~172pt observed; theoretically
uncapped until the ~48-266pt ATR-derived stop) than to a tight, intraday-calibrated stop. A future,
freshly-pre-registered variant using a stop genuinely calibrated to a 10-minute timescale (e.g., an
intraday/1-minute-derived ATR, or a materially smaller fixed-point stop) is a legitimate, distinct candidate
for further Stage 2 engineering — not tested here, since altering the frozen construction after the fact would
be exactly the re-specification RESEARCH_RULES.md 0.7 exists to prevent.

## 7a. Stop-integrity verification (owner-requested, 2026-08-27) — no bug found

Prompted directly by the owner's own question ("only 3 of 1,198 trades exit via stop — is that legitimate, or
is the backtest letting losers run past where they should have stopped?"), the stop-check code itself
(`scripts/characterize_decision_common.py::build_enriched_trades`) was independently verified, not merely
re-read:
- **The check correctly uses intrabar low/high, not just the bar's close** (`bar["low"]<=stop_level` for a
  long, `bar["high"]>=stop_level` for a short) — confirmed by direct code inspection.
- **Zero near-misses**: across all 1,198 trades, not one shows price coming within 90% of its own stop
  distance (by the close-based MAE proxy) without the stop actually firing — if the check were broken or
  silently skipped, this population would not be empty.
- **The 2 trades whose own MAE (close-based) exceeds their own stop distance in magnitude are exactly the
  first 2 of the 3 real stop exits** — a measurement-convention artifact, not evidence of a leak: MAE tracks
  the aligned *close* price path for diagnostic purposes, while the stop itself correctly fires off the bar's
  *low/high* and exits AT the stop level — both trades' own `trade_return` (−139.19pt and −127.75pt) match
  their own `stop_distance` exactly, confirming the loss really was capped there, regardless of where the
  bar's own close later drifted.
- **The ATR(20) feeding the stop was independently recomputed by hand** for the 2024-09-18 trade (a genuine
  same-bar entry-and-stop case, the FOMC decision minute) and matched the code's own output to the decimal
  (339.8625), and its causality (`.shift(1)`) was confirmed to exclude that same day's own range from its own
  20-day average (339.8625 vs. 346.275 if wrongly included) — no lookahead.
- **A genuine mistake of my own, caught and corrected during this same check, worth recording**: an initial
  ad hoc spot-check called `build_rth_bars` with a different, narrower date window than the one the real
  pipeline uses, and got a materially different absolute price level for the same nominal bar — not a bug in
  FFFFFF's own result, but exactly the documented (`engine/corpus.py::load_continuous_front_month`) gotcha
  that roll-adjustment is *local to the requested window*, so absolute price levels must never be compared
  across two differently-windowed loads. The actual production pipeline (`characterize_decision_common.py`)
  never does this — dev and validation are each built from one single, internally consistent load — so this
  affected only my own throwaway verification script, not any reported result. Recorded here for
  transparency, since it's exactly the kind of mistake this check was designed to catch.

**Conclusion: no coding error. The 3-of-1,198 stop-hit rate is a real, correctly-implemented, already-verified
property of the frozen construction — the "stop," at this hold time, is a rare tail-event backstop, and the
10-minute timer is the strategy's own real risk control, exactly as §7 above now states with concrete numbers.**

## 7b. Overnight-gap correction (2026-08-27) — the strategy's own entire measured edge, decomposed

Directly following §7a's stop-integrity check, a formal Replay Validation (`scripts/ffffff_replay_
validation.py`, `reports/PHASE10_FFFFFF_REPLAY_VALIDATION_AND_OVERNIGHT_GAP_CORRECTION.md`) simulated the
deployed Pine Script's own genuine order-fill timing (a resting order submitted on a bar cannot fill until the
*following* bar — irrelevant for a touch happening mid-session, since the order was already resting from
before, but decisive for a touch on the day's very first RTH bar, since the order only became pending during
that same bar). Result: **562 of 1,198 touches (46.9%) occur on the day's very first RTH bar (09:30)** — far
more than the Pine Script's own header comment ("rare") anticipated — and **414 of those 477 dev-block cases
(86.8%) already have that bar's own OPEN beyond the level**, meaning the crossing genuinely happened during
the overnight/Globex session, invisible to this project's RTH-only touch detector, not at or near the market
open at all.

**Decomposing the full 1,198-trade population by this classification** (documented-convention outcomes,
unchanged): overnight-gap touches (n=489, 40.8% of trades) mean=+72.33pt, p=0.0000, 79.6% win rate, **96.7% of
all reported profit**; every other touch (n=709, 59.2% — the ONLY population a script that never trades
overnight can actually realize) mean=+1.69pt, **p=0.19, not significant**, and not significant in either the
dev (p=0.48) or validation (p=0.13) sub-block. Simulating Pine's own honest fill timing directly (rather than
excluding gaps outright) gives the same conclusion a second, independent way: mean collapses from the
documented +30.52pt/trade to **+0.43pt/trade**.

**This strategy, as specified, is withdrawn from active deployment — see the banner at the top of this
document and the full correction report for complete detail, including a genuine, well-motivated, not-yet-
tested candidate this finding surfaces (opening-gap continuation, entered realistically at the actual open,
not the theoretical level).**

## 8. Pine Script — known execution nuances (read before trusting a live/paper result against the figures above)

The deployed script (`ffffff_prior_day_level_continuation_mnq.pine`) reproduces the frozen rules above via a
genuine resting stop order for both entry and the protective stop, and `process_orders_on_close=true` for the
time-based exit (matching the fix already required once before on this project's own Monday-RTH script, whose
own default Pine order timing otherwise fills one bar late). Three disclosed, minor Pine-engine-inherent
nuances (full detail in the script's own header comment):

1. A stop order newly submitted during a bar can only fill starting the *following* bar in Pine's standard
   backtesting order model. Since this script deliberately never pre-arms orders overnight (which would
   incorrectly allow an overnight touch to fill a trade the underlying research excludes), a touch occurring
   on the literal first RTH bar of the day (09:30 ET) may fill one minute late (09:31). Rare in practice.
2. The protective stop, submitted reactively on the entry-fill bar, is subject to the same one-bar delay —
   an extremely rare same-bar entry-and-stop scenario would not be caught exactly as the Python research
   checks it.
3. A genuine overnight gap through a level fills at that bar's open in Pine (a realistic, conservative
   assumption) rather than the exact level price the Python research idealizes every touch as achieving — if
   anything a more realistic assumption, not a bug.

**This script has not been compile-tested in TradingView from this session** — built by mirroring the
already-verified Python reference (`scripts/phase5_hypothesis_ffffff_eeeeee_short_10min_hold.py`) as closely
as Pine syntax allows. If TradingView reports a compile error, report the exact error for an immediate fix.

## 9. Operational Deployment Readiness (RESEARCH_RULES.md 0.14)

- **Execution consistency**: favorable — a fully mechanical, non-discretionary rule set (resting stop order at
  a known level, fixed ATR-scaled protective stop, fixed 10-minute time exit).
- **Reaction-time requirements**: favorable — no real-time discretionary decision is required; the resting
  order and time-based exit both execute mechanically once configured.
- **Operational complexity**: low — single instrument, at most one position at a time, two possible signals
  per day.
- **Repeatability**: high — no subjective judgment anywhere in the rule set.
- **Capacity at larger position sizes**: genuinely untested — this validation covers 1-contract execution
  only, per RESEARCH_RULES.md 0.17's Capacity Validation Requirement; any position-size increase requires separate
  re-validation of execution quality, slippage, and market-impact effects.
- **Live compile/execution test**: genuinely still missing — the Pine Script above has not been run in
  TradingView.
- **Capital sizing**: not addressed here — per RESEARCH_RULES.md 0.14, capital/position-sizing is a separate, later
  Stage 2/3 decision; no specific contract count or account size is recommended by this document. See
  `reports/PHASE6_CCCCCC_FAMILY_CHARACTERIZATION_FULL_EVIDENCE.md` §5 for a purely descriptive scaling table
  (1/2/5/10 contracts) with an explicit non-recommendation caveat.

## 10. Limitations, stated honestly

- No live/paper track record exists — every figure above is historical (2020-2024) research performance, not
  a guarantee of future results.
- The Pine Script is untested in TradingView (§8).
- Capacity at position sizes beyond 1 contract is unvalidated.
- The underlying mechanism (resting-order concentration at yesterday's own high/low) is a plausible, named,
  but not independently proven causal story (RESEARCH_RULES.md 0.6) — the strategy is traded on its own statistical
  merits, consistent with this project's own standing discipline for every other strategy in `strategies/`.
