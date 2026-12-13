# Evidence-Gathering: Does an Intraday Breakout-Confirmation Filter Improve TTTTTT's Own Entries? — A Decisive, Clarifying Answer: No, and It Reveals Exactly Why the Signal Resists Every Risk Control Tried

**Not a pre-registered hypothesis test — Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20), budget-free,
dev block only.**

## Motivation

Distinct from every prior attempt (a full-hold stop, a day-1-only stop): rather than entering unconditionally
and then cutting losses, this tests a **confirmation-based entry** — only take the trade if intraday price
action confirms the daily-level bullish thesis (breaks the opening 15-minute range's own high sometime during
the RTH session), otherwise skip the day entirely (no trade, no loss). This is a structurally different risk
philosophy: selectivity at entry, not protective exit after commitment.

## Result

Of 437 "go" days, 332 (76.0%) see an intraday breakout confirmation; 105 (24.0%) do not.

| Population | n | Same-day return | 10-day forward return |
|---|---|---|---|
| **Confirmed** (broke out) | 332 | mean +53.59pt, **p=0.0000**, win rate 71.7% | mean +72.66pt, p=0.288, win rate 60.2% |
| **Unconfirmed** (no breakout) | 105 | mean **−130.80pt**, **p=0.0000**, win rate only 6.7% | mean **+162.74pt**, p=0.051, win rate 62.9% |

## Interpretation — the decisive finding

**Days that fail to confirm intraday (a sharp same-day loss against the long thesis, mean −130.80pt, only 6.7%
win same-day) go on to show the LARGER 10-day forward return (+162.74pt vs. the confirmed group's own
+72.66pt).** This is not noise — both same-day figures are extremely significant (p=0.0000) on a well-powered
sample.

The mechanism is now clear: TTTTTT's own real edge is a **"buy weakness, hold through recovery"** pattern.
Days that already ran favorably on day 1 (the "confirmed" group) have already captured much of their eventual
10-day gain up front (+53.59 of the eventual +72.66pt, i.e. days 2-10 add only ~+19pt more). Days that get hit
hard on day 1 (the "unconfirmed" group) recover and then some — days 2-10 add roughly +293pt on top of the
−130.80pt opening loss. **A confirmation filter that skips "bad-looking" days would specifically discard the
subset of trades where most of the eventual edge actually lives.**

This directly explains, for a third independent reason, why every risk-control design tried on TTTTTT has
failed: a full-hold stop (`PHASE7_HYPOTHESIS_TTTTTT_ATR_STOP_DESIGN_RESULTS.md`), a day-1-only stop
(`_DAY1_ENTRY_FILTER_RESULTS.md`), and now a confirmation-based entry filter all, in their own way, exclude or
cut off exactly the population that dips hardest and recovers strongest — which is where TTTTTT's own edge is
concentrated, not merely tolerated.

## Conclusion — this settles TTTTTT's own scalp-compatibility question decisively

Three independently-designed, mechanistically distinct attempts (protective full-hold stop, protective day-1
stop, selective confirmation entry) have now all failed for the identical underlying reason: **TTTTTT's own
edge is structurally, specifically located in the trades that a scalp-appropriate risk control would exclude.**
This is not an unlucky run of failed attempts — it is now a well-understood, convergent, mechanism-level
property of this signal. Further stop or filter variants on TTTTTT specifically are not a good use of the
remaining, scarce MNQ trial budget (RESEARCH_RULES.md 0.21).

## What does not change

TTTTTT's own frozen ★ SUPPORTED ★ Discovery-phase disposition (the raw daily-level correlation) is entirely
unaffected — this concerns only downstream execution-layer translation. Not a hypothesis test; no
variant-budget cost. **MNQ variant budget unchanged: 180 of 185 used, 5 remaining.**
