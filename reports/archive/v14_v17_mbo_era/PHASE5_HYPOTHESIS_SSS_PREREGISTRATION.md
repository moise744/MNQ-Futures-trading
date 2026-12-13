# MNQ Phase 5 — Hypothesis SSS: 1-Minute Volatility-Expansion Momentum with a Bar-Derived Tight Stop

**Status: pre-registered, frozen before any result is computed. First trial under the newly-raised 105-trial
budget and the owner's own newly-stated strategic direction (small stop, 1-minute execution).**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

A single 1-minute bar whose range (high − low) substantially exceeds the recent trailing average range — a
"thrust" bar — plausibly reflects a genuine, concentrated order-flow imbalance (a large aggressive order, a
cluster of stops triggering, or the market's first reaction to fresh information) rather than routine noise.
The **momentum-ignition** literature (informed order flow triggering a short-lived cascade as slower
participants react and stop-losses on the wrong side of the move add fuel) predicts short-horizon
**continuation** immediately following such a bar, before the move fully exhausts and mean-reversion tendencies
reassert themselves — this project's own already-tested VWAP-deviation reversion (L, NOT SUPPORTED, n=3522)
and the disconfirmed opening-range breakout (C) both tested *different* constructions (deviation from a
session-anchored average; a fixed time-window breakout) — this is a **bar-relative, volatility-triggered**
construction, genuinely distinct from both, and untested at 1-minute resolution (Hypothesis A tested range
expansion as a breakout precondition, but at **daily** resolution over a 20-day window and 1/5/10/20-**day**
forward horizons — a completely different timeframe and holding period from this trial's own 1-minute/few-
minutes-ahead construction).

**Named loser**: participants caught positioned against the thrust direction who get stopped out during the
initial move (adding to it), and slower/algorithmic participants requiring a few minutes to fully process and
react to whatever triggered the imbalance — both mechanically contributing to short-horizon continuation before
the information is fully priced in.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "big bars tend to have follow-through" is a widely-held
practitioner belief (momentum/breakout trading is one of the most common retail strategy templates) — tested
here with full rigor, not assumed, and at a specific, disclosed, non-cherry-picked construction.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, 1-minute bars, RTH only (09:30–16:00 ET) — deliberately excluding
  the overnight/Globex session to avoid the thin-liquidity artifacts already disclosed this session (the
  Monday-RTH holiday-thin-session finding) and to keep this trial's own execution assumptions realistic for a
  fast, tight-stop design.
- **Signal**: for each 1-minute bar, `range = high − low`; `trailing_avg_range` = the causal trailing 20-bar
  (20-minute) average range, computed using only the 20 bars strictly BEFORE the current bar (no lookahead);
  `range_ratio = range / trailing_avg_range`.
- **Extreme-subset threshold**: top-decile of `range_ratio` on the **dev block only** (2020-2023), frozen
  before validation is touched.
- **Direction**: `sign(close − open)` of the qualifying (thrust) bar — long if the thrust bar closed above its
  own open, short if below.
- **Entry**: at the OPEN of the bar immediately following the thrust bar (never the thrust bar's own close —
  avoiding same-bar lookahead, since the thrust bar's own full range/close is what defines the signal).
- **Stop**: the thrust bar's own OPPOSITE extreme (its low if long, its high if short) — a small, tight,
  mechanism-derived stop, deliberately narrow by construction (this is the "small stop-loss" this trial is
  specifically designed to test, in contrast to H_S's ≈530pt ATR stop or Monday-RTH's effectively-inert stop).
- **Exit**: whichever comes first — the stop is hit, OR 10 minutes have elapsed since entry (a short,
  disclosed, fixed holding horizon matching the "1-minute timeframe, fast trades" spirit of this trial's own
  stated goal — chosen in advance, not tuned to the data).
- **Bet construction**: sequential/non-overlapping by construction — a new trade is only taken once any prior
  qualifying-bar trade has already closed (stop or 10-minute time exit), matching this session's own
  established best practice.
- **Split**: dev block 2020-2023, validation block 2024. **The 2025 one-shot holdout remains permanently
  spent** (Monday-RTH) and is not touched here.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(range_ratio, trade return) on the qualifying (top-decile)
subset — must be POSITIVE and p<0.05.

**Gate 2 (dev block)**: sequential mean edge on the same qualifying trades, against a materiality floor scaled
to this trial's own short horizon and tight stop — **0.5 points** (not the 2.0-point floor used for daily-
signal candidates this session; a 1-minute, 10-minute-hold trade's own economically meaningful edge is
naturally much smaller in absolute point terms, and using the daily-signal floor here would be an
inappropriate, unmotivated transplant of a convention built for a completely different holding period).

**Gate 3 (validation block, 2024)**: same construction (frozen threshold), tested fresh on 2024.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 10 newly-available trials (per RESEARCH_RULES.md v17.20's raise, 95→105). MNQ track: 95/105
before this trial, 96/105 after.
