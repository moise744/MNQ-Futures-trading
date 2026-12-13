# Phase 6 — Does TTTTT's Predicted Elevated Volatility Mean More TREND or Just More CHOP?

**Owner-directed follow-up (2026-08-24)**: "don't assume [these findings] are profitable yet — first research
carefully." A volatility forecast alone (Hypothesis TTTTT) says nothing about *direction* — before assuming
elevated predicted range on a given day is a genuine, capturable directional opportunity, this checks whether
it corresponds to *trending* days (large net directional move, in principle capturable by a breakout/momentum
entry) or merely *choppier* days (a large range built from back-and-forth movement with little net progress,
not directly monetizable by a simple directional entry). Budget-free Stage 2 characterization, RESEARCH_RULES.md 0.14.

## 1. Method

`ttttt_trend_vs_chop_characterization.py`. For every trading day, computes an **efficiency ratio** for the
rest-of-day window (10:00–16:00 ET): `net_move / range`, where `net_move = |close[16:00] − open[10:00]|` — 1.0
means price moved purely in one direction with no retracement (pure trend); a value near 0 means a large
range built almost entirely from back-and-forth movement with little net progress (pure chop). Days are split
into quartiles by TTTTT's own predicted-volatility proxy (opening_range_ratio + vix_ratio), and each
quartile's own mean efficiency and mean absolute net move are compared.

## 2. Result — efficiency is flat, but absolute opportunity still scales up

| Quartile | Dev n | Dev efficiency | Dev mean range | Dev mean net move | Valid n | Valid efficiency | Valid mean range | Valid mean net move |
|---|---|---|---|---|---|---|---|---|
| Q1 (low pred. vol) | 249 | 0.4775 | 166.69pt | 88.02pt | 65 | 0.4352 | 180.12pt | 87.55pt |
| Q2 | 249 | 0.4949 | 184.53pt | 97.25pt | 65 | 0.4667 | 196.89pt | 98.57pt |
| Q3 | 249 | 0.5034 | 204.54pt | 111.70pt | 64 | 0.4769 | 211.19pt | 113.03pt |
| Q4 (high pred. vol) | 249 | 0.5033 | 265.34pt | 141.51pt | 65 | 0.4246 | 275.40pt | 130.93pt |

**Correlation(predicted-volatility proxy, efficiency)**: dev r=+0.0079 (p=0.8026); validation r=−0.0222
(p=0.7227) — **essentially exactly zero in both blocks.** The efficiency ratio does not discriminate at all
between low- and high-predicted-volatility days — a high-predicted-volatility day is not, on average, any
more or less "trend-like" than a low-predicted-volatility one.

**But the absolute net directional move still scales up meaningfully with predicted volatility**: dev Q1→Q4
net move rises 88.02pt→141.51pt (+61%); validation Q1→Q4 rises 87.55pt→130.93pt (+50%). Both range *and* net
move grow together, in roughly the same proportion — the "extra" volatility on high-predicted days is not
purely noise added on top of a fixed directional opportunity; the directional opportunity itself is larger
too, just not *proportionally* easier to capture out of the accompanying larger range.

## 3. Interpretation — an honest, tempering finding, not a discouraging one

**A predicted-high-volatility day is not inherently "more tradeable" in the sense of being easier to trend-
follow or breakout-trade — the noise-to-signal ratio (chop vs. trend) stays constant across volatility
regimes.** This directly explains, retroactively, why the earlier VIX-conditioned opening-range-breakout
attempt (Hypothesis GGGGG, using the weaker original VIX-only model) found nothing: conditioning a breakout
entry on elevated predicted volatility does not, on its own, improve the odds that the resulting move will be
directional enough to profit from a breakout-style entry.

**But this does not mean the volatility forecast is useless for a strategy — it means the correct use is
sizing/risk-scaling, not entry filtering for "trend quality."** Since the absolute net directional opportunity
still grows with predicted volatility (even though the ratio doesn't), a properly-sized directional strategy
(one that already has a real, independent edge in picking direction) should genuinely benefit from being sized
larger on high-predicted-volatility days, purely because the average payoff-if-right is larger there — this is
the same logic already tried three times this project (Monday-RTH VIX sizing, H_S VIX sizing, H_S VIX stop
width), all found not significant, but all tested with the WEAKER original VIX-only model, never with TTTTT's
own materially stronger, validated forecast. **Not re-tried in this pass** (RESEARCH_RULES.md 0.7/0.21 — three prior
non-significant results on this exact idea class warrant caution before a fourth attempt, even with a better
input signal) — named explicitly as a legitimate, disclosed future candidate rather than reflexively retried.

**A genuine finding narrowing this project's own path forward, stated honestly**: the missing piece for
turning TTTTT into a profitable strategy is not a better volatility forecast (TTTTT is now excellent) — it is
a genuinely independent **directional** signal. Volatility prediction alone, however good, cannot create a
directional edge; it can only make an *existing* directional edge's own expected payoff larger or smaller.
This sharpens, rather than closes, the ongoing search for a fresh microstructure/intraday signal — specifically
one that predicts **direction**, not magnitude.

## 4. Budget

Entirely budget-free (Stage 2 characterization, RESEARCH_RULES.md 0.14). MNQ variant budget unaffected: 149/155 used,
6 remaining.
