# Phase 8 — H_S Intraday (1-Minute) Execution-Layer Investigation

**Status: Discovery-phase (RESEARCH_RULES.md 0.20), 2026-08-13.** Prompted by the owner's own request: once H_S's daily
signal fires, use lower-timeframe (1-minute) data to find tactical day-session opportunities — profit-taking
and, if the mechanism still holds, re-entry — within the already-frozen 5-trading-day hold, **without changing
H_S's own daily-level parameters** (entry rule, breakout definition, materiality floor, or the 5-day hold
horizon itself). This document consolidates that investigation, run immediately after the Sunday/holiday
construction-bug re-validation (`PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`), and uses that
fix's fully corrected construction and identical n=141 signal-event list throughout.

## 1. Where the underlying signal stands going in

H_S's own frozen decision rule, applied to the fully corrected construction: n=141, mean **+65.81pt**,
**p=0.0560** — technically NOT SUPPORTED under H_S's own pre-registered α=0.05 bar, but not a clean null either
(still material, still directionally positive in 3 of 4 years). Every result below is built on top of this
marginal, right-at-the-boundary baseline — that context matters for interpreting how decisive (or not) the
intraday findings below are able to be.

## 2. RTH characterization — confirms the day session is where the edge lives

`scripts/phase8_hypothesis_s_intraday_characterization.py`, RTH-only (09:30–16:00 ET) decomposition across the
5-day hold:

| Hold day | n | Overnight | RTH move | RTH range | Net |
|---|---|---|---|---|---|
| 1 | 141 | +8.04 | +16.45 | 243.23 | +24.48 |
| 2 | 140 | +0.27 | +5.81 | 231.03 | +6.07 |
| 3 | 141 | +9.74 | +17.72 | 235.39 | +27.47 |
| 4 | 141 | +11.95 | +12.50 | 227.05 | +24.45 |
| 5 | 141 | −18.21 | −6.71 | 239.49 | −24.93 |

**Sum across 5 days: overnight +11.78, RTH +45.76, net +57.54. RTH share of the net move: 79.5%.** This
directly confirms the owner's own framing — H_S's edge is concentrated in the day session, not overnight —
and is the descriptive basis for everything that follows. (This total, +57.54pt, differs slightly from the
core significance test's +65.81pt because it uses RTH open/close as day-boundary markers rather than the
core test's own last-bar-of-corrected-trading-day convention — a different but consistent descriptive lens,
not a discrepancy in the underlying result.)

**Day 5 stands out**: days 1–4 accumulate a mean +82.5pt, then day 5 alone gives back a mean −24.9pt (both
overnight and RTH). The day-5 time-of-day profile shows the RTH cumulative return peaking mid-morning/midday
and declining through the afternoon (values fall from +9.24 at the 150-minute mark to −6.71 by the close).

## 3. Is day 5 a genuine, provable drag? — tested at the daily level first

`scripts/phase8_hypothesis_s_day5_giveback_check.py`, same signal events, same daily-close convention as the
core significance test:

| | n | mean | p |
|---|---|---|---|
| 4-day hold | 141 | +77.36pt | **0.0104** (significant) |
| 5-day hold (baseline) | 141 | +65.81pt | 0.0560 |
| Day 5 alone (incremental) | 141 | −11.55pt | 0.5284 (NOT significant) |

**Important, precise finding**: shortening to a 4-day hold recovers significance in aggregate — but day 5's
own incremental contribution is NOT independently distinguishable from zero (p=0.53, wide CI). The aggregate
improvement is consistent with day 5 mostly adding variance/noise without a provably nonzero mean drag, not
with day 5 being a confirmed, systematic loser. **This does not license simply dropping day 5** — that would
be a change to H_S's own frozen hold-period parameter, which the owner explicitly ruled out. It does motivate
testing an intraday overlay that manages day 5's exposure tactically without redefining the daily mechanism.

## 4. Intraday profit-taking overlay — day-5 exit at 12:00 ET

`scripts/phase8_hypothesis_s_intraday_day5_midday_exit.py`. Single, pre-specified rule (a fixed, round clock
time, not a tuned threshold, to avoid the curve-fitting risk RESEARCH_RULES.md 0.7 flags): exit day 5 at the first
1-minute bar at/after 12:00 ET instead of day 5's close. Days 1–4 and the entry are completely unchanged.

| | n | mean | p | significant |
|---|---|---|---|---|
| Baseline (day-5 close) | 141 | +65.81pt | 0.0560 | No |
| Overlay (day-5 12:00 ET exit) | 141 | +73.32pt | 0.0208 | Yes |
| **Paired difference (overlay − baseline)** | 141 | **+7.51pt** | **0.5164** | **No** |

The overlay's own top-line stats look better, but **the paired difference — the honest test of whether the
change itself matters — is not significant**, and the overlay only improved 63/141 events (44.7%): a minority.
The better aggregate numbers are driven by protecting against a subset of large afternoon-giveback trades, not
a broad-based improvement. Real and mechanism-consistent, but not decisive at this sample size.

## 5. Adding a causal re-entry rule

`scripts/phase8_hypothesis_s_intraday_reentry_overlay.py`. Completes the owner's original framing ("take some
profits and if the mechanism or edge still hold... keep finding entries"): after the day-5 12:00 ET exit, scan
forward (causally — no look-ahead) for the first 1-minute close that reclaims the pre-exit running peak
(established before 12:00); if reached, re-enter the full position there and hold to day 5's actual close.

| | n | mean | p | significant |
|---|---|---|---|---|
| Baseline (day-5 close) | 141 | +65.81pt | 0.0560 | No |
| Exit-only (12:00 ET) | 141 | +73.32pt | 0.0208 | Yes |
| **Exit + re-entry** | 141 | **+76.81pt** | **0.0284** | Yes |
| Paired diff, exit+re-entry vs. baseline | 141 | +11.00pt | 0.2612 | No |
| Paired diff, exit+re-entry vs. exit-only (re-entry's own marginal effect) | 141 | +3.49pt | 0.6332 | No |

Re-entry triggers in 61/141 events (43.3%) and nudges the point estimate up further, but **its own marginal
contribution is not statistically significant**, and the combined overlay is still not significant against
baseline on a paired basis.

## 6. Honest overall conclusion, at the confidence level RESEARCH_RULES.md §6 requires

**Established fact**: RTH sessions account for the large majority (79.5%) of H_S's net 5-day move; day 5 shows
a real, visible give-back pattern in the descriptive data.

**Established fact**: every intraday execution overlay tested (day-5 midday exit, exit+re-entry) improves the
point estimate and, taken alone, its own single-arm significance test — but **none of the incremental, paired
improvements over the baseline are themselves statistically significant** at n=141.

**What this does and does not mean**:
- This does **not** mean the intraday ideas are wrong or the mechanism story is false — the direction is
  consistent across every test (RTH-dominant move, day-5 giveback, exit overlay helping in a specific subset of
  cases), and none of it looks like noise flipping sign or reversing.
- This does **not** mean any of these overlays should be adopted as a validated execution enhancement — a
  reasonable hypothesis (RESEARCH_RULES.md §6, claim-type 4), not statistical evidence of an improvement, is the
  honest characterization.
- The most likely explanation, stated plainly: **the underlying signal itself is only marginal (p=0.0560)**,
  and building execution refinements on top of a marginal base makes the refinements themselves even harder to
  distinguish from noise at this sample size (n=141, effectively 5 hold-days each, meaning any single-day
  overlay decision is tested on a smaller effective sample than the core trial itself). This is not evidence
  the ideas are bad — it is evidence that this specific dataset does not have the statistical power to confirm
  or reject them decisively, a limitation that should be stated rather than either overclaimed or discarded.

## 7. Disposition and next steps

**Not a validated strategy enhancement — a Discovery-phase (0.20) exploration with directionally consistent
but statistically inconclusive results.** Per RESEARCH_RULES.md 0.21 (deprioritization, not impossibility), further
refinement of this specific thread (e.g., applying the exit/re-entry logic to days 1–4 as well, or replacing
the fixed 12:00 ET trigger with a volatility-based one) is a reasonable next step if the owner wants to keep
pursuing it, but should not be expected to resolve the underlying power problem — more data (a longer sample,
once available) or a stronger base signal would help more than further rule refinement on the same n=141.
None of this changes H_S's own frozen daily-level definition in any way; `strategies/H_S_value_area_breakdown_reversion/`
is not modified by this investigation. Diagnostic/exploratory throughout, not logged against the variant budget
(same convention as this project's other Phase 8 execution-structure follow-ups).
