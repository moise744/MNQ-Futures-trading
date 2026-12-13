# MNQ Phase 5 — Hypothesis XXX: 1-Minute Bollinger Band Touch Reversion with an ATR-Derived Stop (WWW's own named follow-up)

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new hypothesis, not a reinterpretation of WWW

Hypothesis WWW (`PHASE5_HYPOTHESIS_WWW_RESULTS.md`) found a **statistically real** effect (Gate 1: mean
+0.259pt, p=0.0010, n=14,149) in 1-minute Bollinger Band touch reversion — but it failed Gate 2's materiality
floor, and the write-up diagnosed why: a **90.1% stop-hit rate**, because the stop (the touch bar's own single
opposite extreme) is a noisy, one-bar-wide construction that gets clipped by ordinary intra-trade wiggle long
before the underlying reversion tendency has a chance to play out. WWW's own §2 explicitly named "would a wider
stop reduce the stop-hit rate enough to capture more of the real reversion" as **a genuinely new, untested
hypothesis** — not tested there per RESEARCH_RULES.md 0.19's "a different stop design is a new variant, not a free
reinterpretation" discipline. This trial is exactly that new variant, pre-registered fresh and blind to its own
result, changing **exactly one thing** relative to WWW (the stop construction) so any difference in outcome can
be cleanly attributed to that one change, not conflated with a simultaneous signal or hold-time change.

**Named loser**: unchanged from WWW — momentum-chasing participants pushing price into a level statistically
overextended relative to its own recent local distribution.

**Why ATR, not simply "a wider stop"**: an arbitrarily wider stop (e.g., "2x the touch bar's range") would still
be anchored to one single, noisy bar. A rolling ATR is a standard, non-fitted, **mechanism-grounded** measure of
the instrument's own prevailing local volatility (the same logic already underlying H_S's own ATR-derived stop,
RESEARCH_RULES.md 0.1's "the market determines the stop, never the reverse") — it reflects what the market has actually
been doing over the last 20 minutes, not one potentially-anomalous bar's range.

## 2. Data and construction, fixed in advance

**Everything is identical to WWW's own frozen construction except the stop, changed as follows:**

- **Universe, bands, signal, direction, entry**: byte-identical to WWW — MNQ continuous front-month, RTH only,
  1-minute bars; 20-period causal rolling mean/std of closes, ±2 std; touch-or-beyond signal; FADE direction;
  entry at the open of the bar following the touch.
- **Stop (the one changed element)**: a rolling 20-period **ATR** of the 1-minute bars (`high-low`, causal,
  same window as the bands for consistency, computed independently per day with no cross-day carryover, matching
  this family's existing same-day-only convention), multiplied by a fixed, pre-registered multiplier of
  **1.5×**, placed below entry (long) or above entry (short) — i.e., a stop distance materially wider than a
  single bar's own noise range, but still small in absolute terms relative to this family's own "small stop"
  goal.
- **Exit**: unchanged — whichever comes first, the stop, or the same 10-minute time exit used throughout this
  family (holding the time horizon fixed isolates the stop-width effect specifically, rather than conflating it
  with a hold-time change).
- **Bet construction**: genuinely sequential (non-overlapping), same-day only — unchanged.
- **Split**: dev block 2020-2023, validation block 2024. The 2025 one-shot holdout remains permanently spent and
  is not touched.

## 3. Decision rule

Binary signal, no threshold to freeze — unchanged structure from WWW.

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE and
p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear a **0.5-point** materiality
floor — same fixed floor as WWW and this family's other trials, for direct comparability.

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass. **This is explicitly not expected to trivially pass merely by having a
wider stop** — a wider stop lowers the stop-hit rate but also means every stop-out trade loses more, so Gate 2's
outcome is a genuine, undetermined empirical question, not a foregone conclusion.

## 4. Variant budget

MNQ trial, spending 1 of 5 remaining. MNQ track: 100/105 before this trial, 101/105 after.
