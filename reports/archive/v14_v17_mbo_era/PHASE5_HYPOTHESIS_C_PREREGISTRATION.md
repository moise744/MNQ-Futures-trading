# Phase 5 — Hypothesis C: Mechanism Development + Pre-Registration
## MNQ Opening-Range Breakout (US Cash-Equity Open)

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.**
Candidate #133 (`PHASE1_ENTRYEXIT_NOTES.md` Entry #7) was explicitly logged in `PHASE4_PRIORITIZED_
RESEARCH_QUESTIONS.md` as "high interest, mechanism work required" — the source gives no mechanism beyond
"certain intraday windows are more meaningful," which does not clear RESEARCH_RULES.md §0.6's bar. This document
does that work independently for MNQ, then pre-registers a test — it does not borrow the source's own
windows (9:45–11:30 ET, developed for energies/individual stocks), since those aren't derived for this
instrument.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

**The US cash-equity market open (9:30 AM America/New_York) is a genuine, mechanical concentration point for
information relevant to a Nasdaq-100-linked instrument**: overnight order flow (Asian and European session
activity), scheduled US macro releases (many at 8:30 ET, before the open), and the opening auction on the
underlying index's constituent stocks all synthesize into price discovery concentrated in this window — not
an arbitrary human-chosen time, but the specific mechanical event of the deepest, most price-discovering
liquidity pool for this instrument's underlying becoming active.

**Named loser**: market participants who are not actively engaged with, or slow to react to, information
synthesized specifically during this window — overnight/Asian-session participants who already committed to
a directional view before the cash-open synthesis occurred, and systematic/algorithmic strategies that
rebalance or react on schedules not tied to the cash open. As the information established during the
opening range continues to be absorbed by these lagging participants, price should continue in the direction
of a confirmed break beyond the opening range established in the window immediately following the open.

**Testable, falsifiable implication**: a price move that closes beyond the high or low of the first 30
minutes after the cash open (9:30–10:00 ET) should show continuation (not reversal) over the following
15–120 minutes, beyond what the same intraday window's ordinary drift would produce on its own.

## 2. Staleness gate — acknowledged directly, not avoided (RESEARCH_RULES.md §0.7)

**Opening-range breakout is one of the most well-known, heavily published, heavily retail-traded intraday
techniques that exists.** This is not a novel or uncrowded idea. Per §0.7, this elevates the bar for trusting
any positive result significantly — the test below is not designed to dodge this by picking an unusual,
"clever" window (that would itself be a form of undisclosed researcher degrees of freedom); it uses the most
standard, defensible convention (a 30-minute opening range, a common practitioner default, not fitted to
this data) precisely so any result can be honestly interpreted against the well-known version of this idea,
not a bespoke variant invented to find significance.

## 3. Signal definition (fixed, not tuned)

- **Data**: front-month continuous 1-minute OHLCV, roll-adjusted, `engine.corpus.load_continuous_front_month`,
  **2020–2023 development block only**. Timestamps converted to `America/New_York` for session-time
  filtering (handles DST transitions correctly via pandas' timezone machinery, rather than a fixed UTC
  offset that would be wrong for half the year).
- **Opening range**: high and low of all available 1-minute bars from 09:30–10:00 ET (30 minutes), per
  trading day. A standard, common convention, not selected by testing alternatives.
- **Signal**: the first 1-minute bar between **10:00 and 14:00 ET** whose close is above the opening-range
  high (long) or below the opening-range low (short) — one signal per day, whichever direction is confirmed
  first. If a day's bars never break either boundary in that window, no signal that day. **The 14:00 ET cutoff
  is chosen so the longest tested horizon (120 minutes) resolves by 16:00 ET, comfortably within the same
  US trading session and well before the next day's own opening-range dynamics could contaminate the result**
  — a bounding choice made for measurement cleanliness, not fitted to the data.
- **Horizons**: 15, 30, 60, 120 minutes forward (bar-position offsets, since this is native 1-minute data).

## 4. Baseline this must beat

**Same-window generic drift control**: for every trading day in the window, compute the forward h-minute
return from that day's 10:00 ET bar (the opening range's own close, always taken "long," unconditional on
whether a breakout ever occurred) — this represents what a trader would capture by simply being long from
the end of the opening range, with no directional signal at all. The ORB arm's signed, breakout-conditioned
markout must exceed this same-window baseline, not merely be positive in isolation — directly analogous to
Hypotheses A and B's own baseline-beating requirement, adapted to this mechanism's own natural reference
point (10:00 ET, not the whole day or the whole corpus).

## 5. Significance testing

`block_bootstrap_mean` on the ORB arm's pooled markouts (H0: mean = 0), block size = 30 minutes (signals
within the same volatility burst can cluster; 30 minutes is roughly the shortest tested horizon, following
the same "block size ≈ a meaningful fraction of horizon" logic used in Hypotheses A/B, adapted to this
mechanism's minute-scale horizons rather than day-scale ones). Two-sided test, α = 0.05.

## 6. Decision rule, fixed in advance

**H_C (opening-range breakout continuation) is supported if:**
1. Statistically significant (α=0.05) at **2 or more of the 4** horizons, in the signal direction.
2. Exceeds the same-window baseline drift by at least the materiality floor below, at those horizons.
3. **Economic materiality**: mean markout net of baseline ≥ **2.0 MNQ points (8 ticks, ≈$4/contract)** —
   the same floor used in Hypotheses A and B, kept identical because it reflects a fixed, instrument-level
   judgment about what's worth caring about, not something that should vary by hypothesis.

Given this mechanism's well-known/crowded status (§2), a result that technically clears these bars but only
barely should still be interpreted with more caution than an equivalent result for a less-crowded idea —
noted here in advance so it cannot be selectively invoked only if convenient after seeing results.

If not met, **H_C is falsified at this specification** — closed, not queued for a different opening-range
length or cutoff time after seeing results. Any such variation is a new, separately pre-registered trial.

## 7. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 5/45 once run.
