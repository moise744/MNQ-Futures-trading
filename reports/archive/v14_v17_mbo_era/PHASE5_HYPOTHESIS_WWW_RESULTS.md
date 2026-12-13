# MNQ Phase 5 — Hypothesis WWW Results: NOT SUPPORTED — Statistically Real (Gate 1 PASSED) But Economically Too Small (Gate 2 FAILED)

**Result: NOT SUPPORTED, per its own frozen rule — but the first candidate this session in the small-stop/
1-minute family to show a statistically genuine effect at all.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_WWW_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_www_bollinger_1min_reversion.py`.

## 1. Result

Dev block (2020-2023), full 4-year RTH sample (binary signal, no threshold to freeze):

| Metric | Value |
|---|---|
| Qualifying (sequential, non-overlapping) trades | 14,149 |
| Gate (mean, predicted POSITIVE) | **mean=+0.2590 pts, p=0.0010** |
| Stop-hit rate | 90.1% |
| Upper/lower touch split | 6,946 upper, 7,203 lower (balanced) |

**Gate 1: PASSES.** The mean edge is positive and highly significant (p=0.001) at a very large sample
(n=14,149) — this is a genuine, statistically real effect, the first in this session's small-stop/1-minute
family (SSS, TTT, UUU, VVV) to clear a significance bar at all in the predicted direction. **Gate 2: FAILS** —
the mean edge (+0.26pt) does not clear this family's own 0.5-point materiality floor. Per the pre-registered
rule requiring both gates, the hypothesis is **NOT SUPPORTED overall**, and the validation block was correctly
not touched (both dev gates are required, not merely Gate 1).

## 2. Interpretation

**This is a Category B-style outcome in this project's own edge-classification terms (RESEARCH_RULES.md 0.17)**: a
small but statistically real edge, not an economically tradable one at this specific construction. The 90.1%
stop-hit rate is the key to understanding why: nearly every trade gets stopped out at the touch bar's own tight
opposite extreme, meaning most trades are small, quick losses, with the (much rarer) trades that avoid the stop
capturing enough of a genuine reversion to pull the overall mean slightly positive — a real, if fragile,
pattern, not noise (the p=0.001 significance at this sample size makes a pure-chance explanation implausible).
This is a materially different, more informative result than SSS/TTT/UUU's own clean-to-weak nulls: 1-minute
Bollinger touches on MNQ do appear to carry genuine reversion information, it is simply too small relative to
this specific tight-stop construction's own cost structure to be tradable as specified.

**A natural follow-up question this result raises, explicitly not pursued here**: would a wider stop (still
small in absolute terms, but wider than the touch bar's own immediate extreme) reduce the 90.1% stop-hit rate
enough to let the underlying reversion tendency actually play out, at the cost of a larger loss on the trades
that do get stopped? This is a genuinely different, new hypothesis (a different stop design, RESEARCH_RULES.md 0.19 —
not a free re-interpretation of this result), not tested here.

## 3. Disposition

Closed, NOT SUPPORTED per its own frozen rule (both gates required). Not chased with a different stop distance
or threshold in the same trial. The underlying statistical signal (Gate 1) is real and disclosed as such — this
is not a rejection of the mechanism's existence, only of this specific tight-stop construction's economic
tradability.

## 4. Variant budget

MNQ trial, spending 1 of 6 remaining. **MNQ track: 100 of 105 used, 5 remaining.**
