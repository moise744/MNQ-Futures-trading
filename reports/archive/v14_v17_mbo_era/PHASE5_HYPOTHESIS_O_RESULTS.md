# Phase 5 — Hypothesis O Results: Fresh-Crossing RSI(80/20) Reversal, Excluding Concurrent Shocks

**Result: NOT SUPPORTED — falsified per the pre-registered decision rule.** Executed exactly as specified in
`reports/PHASE5_HYPOTHESIS_O_PREREGISTRATION.md`; no definition, threshold, or decision rule was changed after
seeing output. Full console output and script: `scripts/phase5_hypothesis_o_test.py`.

## 1. Infrastructure verified before use

`engine/features/rsi.py` (Wilder's RSI, genuinely new to this project) was checked against an independent,
by-hand recomputation of a widely-reproduced 14-period worked example before this test ran
(`tests/test_rsi.py`) — **this caught a real bug**: the first implementation fed `close.diff()`'s leading NaN
(the first bar has no prior close) straight into the reused `wilder_smooth` helper, which silently treated it
as a zero-valued observation via `nansum`, undercounting the first smoothed window by one real delta and
corrupting every subsequent value. Fixed by dropping the leading NaN before smoothing and reindexing back
afterward (`rsi.py`'s own docstring has the full account). Six additional boundary cases (monotonic uptrend →
RSI=100, monotonic downtrend → RSI=0, flat series → RSI undefined/NaN, correct warmup length, causal
5-minute-resample shift, partial trailing bar) all passed before this test's script was run. Per this
project's standing "verify via boundary case" discipline — directly load-bearing here, not a formality.

## 2. Results

| Horizon | n | mean (pts) | 95% CI | p | baseline | excess |
|---|---|---|---|---|---|---|
| 5m | 73 | +0.428 | [−0.151, +1.301] | 0.106 | +0.026 | +0.403 |
| 15m | 73 | −0.093 | [−2.562, +3.151] | 0.759 | +0.076 | −0.169 |
| 30m | 73 | +0.586 | [−2.394, +4.658] | 0.442 | +0.153 | +0.433 |
| 60m | 73 | +1.637 | [−0.493, +6.291] | 0.093 | +0.306 | +1.332 |

**No horizon meets the pre-registered decision rule** (α=0.05 significance, positive direction, ≥2.0-point
excess over baseline, at ≥2 of 4 horizons). Zero horizons are even nominally significant at α=0.05, though 5m
(p=0.106) and 60m (p=0.093) are the closest of any Phase 5 intraday reversal test to date at this sample size.

## 3. Signal funnel — a disclosed calibration mismatch, not a script bug

1,263 raw fresh-crossing candidates were detected (648 overbought/short, 615 oversold/long) on 282,145 valid
5-minute RSI bars. The news-shock exclusion filter (§3, Step 3 of the pre-registration) then dropped **91% of
short candidates and 97% of long candidates**, leaving only 73 signals to test — far fewer than any prior
intraday hypothesis (G: hundreds of CUSUM events directly as signals; L: 3,625 fresh VWAP-crossings).

**Root cause, checked and disclosed rather than silently absorbed**: the CUSUM threshold reused from
Hypothesis G (2 standard deviations of the 2020–2023 window's own 1-minute log returns) flagged 170,601 events
— roughly 12% of all 1-minute bars. That threshold was calibrated for G's own purpose (detecting candidate
reversal-*after*-a-shock events directly as the signal itself, where a broad, frequent detector is exactly
what's wanted), not for this hypothesis's purpose (a rare "was there an identifiable news/headline event
nearby" exclusion filter). At a ~12%-of-bars firing rate, the probability of at least one CUSUM event inside
any given 10-minute exclusion window is high during ordinary trading, not just during genuine headline shocks
— so the filter behaved much closer to "was the market moving at a normal pace nearby" than to "was there an
unusual, identifiable news event nearby," which is a real gap between the mechanism narrative (§1 of the
pre-registration, explicitly contrasting genuine headline shocks from ordinary price action) and this
specification's actual operationalization of it.

**This is reported as a specification weakness, not corrected after the fact.** Per the pre-registration's own
terms (§6), this exact specification is closed at this result regardless of the cause of the small sample —
a differently-calibrated shock threshold, a different exclusion window, or a different detector entirely would
each require their own independent pre-registration and would consume a further trial from the shrinking
variant budget, not a costless "fix and rerun" of this one. The honest headline is: **this test had materially
less statistical power than intended**, for a reason now understood and disclosed, and even so produced no
result clearing the decision rule's bar.

## 4. Does this invalidate the mechanism?

Two of four horizons (5m, 60m) show directionally-favorable, non-trivial point estimates with p-values under
0.11 — not nothing, but well short of both the α=0.05 significance bar and, independently, the ≥2 of 4
horizons the decision rule requires even where significance is met. Given §3's disclosed power loss (n=73 is
roughly 1–2 orders of magnitude smaller than this project's other intraday tests), this result is closer to
"underpowered, inconclusive" than "cleanly ruled out" — the same honest category as Hypothesis L
(`PHASE5_HYPOTHESIS_L_RESULTS.md` §3), and for a more identifiable, disclosed reason than L's own case. This
does not license a second attempt at this specification: per RESEARCH_RULES.md §0.7's discipline against loosening
criteria after seeing a near-miss, and per this pre-registration's own §7 having already flagged the shrinking
variant budget and named-family repeated-failure pattern in advance, this specification is closed here.

## 5. Relationship to Hypothesis G and the video-transcript source material

The core claim under test — that *conditioning* a reversal signal on freshness and news-exclusion improves on
G's undifferentiated CUSUM-shock reversal — is **not supported by this result**, but also not cleanly tested
at adequate power, for the reasons in §3. The video-transcript corpus's own repeated conditioning language
(first-touch-only, suspend-during-news) remains, at most, a candidate refinement worth a materially different
operationalization if revisited — not evidence, one way or the other, that the underlying source testimony was
wrong, since the specific news-exclusion mechanism tested here turned out not to isolate what it was intended
to isolate.

## 6. Disposition: closed

**H_O is closed at this specification.** Per RESEARCH_RULES.md §0.21 (Research Stopping/Deprioritization), and as
flagged in advance in this hypothesis's own pre-registration §7: this is the fifth short-horizon intraday
reversal/momentum-family trial (B, C, G, L, O) without a supported result, out of fourteen Phase 5 hypotheses
now tested overall (A–L, N — ML1/ML2/M are separate families) plus this one. This does not close the broader
category (RESEARCH_RULES.md §0.7's "rejected individually, not by category" is unchanged), but it is a legitimate,
stated reason to deprioritize further unprompted variations on this specific family absent materially new
evidence — a corrected news-shock detector, a genuinely different data source, or new external evidence, per
§0.21's own named list.

## 7. Variant budget

1 trial logged (`H_O_fresh_crossing_rsi_reversal_news_excluded`, phase 5, "2020-2023 development block").
**Cumulative count: 37/45, 8 remaining.**
