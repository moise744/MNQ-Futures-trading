# Monday-RTH Minimal Strategy V3 Results — A Tighter Stop Makes Everything Worse, Decisively

**Result: the fixed-point stop binds (finally), and hurts every single metric.** Executed exactly per the frozen
design in `reports/MONDAY_RTH_STRATEGY_FROZEN_DESIGN_V3.md`. Script:
`scripts/monday_rth_strategy_backtest_v3.py`. As declared in advance, this is the last stop-design variant
attempted this pass.

## 1. Result

Stop distance: 51.6342pt (2× the edge's own already-published dev-block mean, fixed before this run).

| Metric | V1 (2×ATR, full-day) | V2 (2×ATR, RTH-only) | **V3 (fixed 51.6pt)** |
|---|---|---|---|
| Stop hit rate | 1/254 (0.4%) | 1/254 (0.4%) | **154/257 (59.9%)** |
| Net total (MEDIUM) | +5,793.79pt | +5,835.39pt | **+1,482.83pt** |
| Win rate | 60.2% | 60.2% | **34.6%** |
| Profitable months | 68.3% | 68.3% | **51.7%** |
| Max drawdown | −1,067.96pt | −1,034.75pt | **−1,179.44pt** |
| Worst losing streak | 7 | 7 | **10** |

This is the first stop variant that actually binds at a meaningful rate — and every single metric got worse,
not better, including drawdown and losing-streak length, which a tighter stop is normally supposed to help.

## 2. Why a tighter stop makes drawdown *worse*, not better — the mechanism

This is not a contradiction; it is a specific, informative, mechanism-level finding, and it has a direct
precedent on this project: H_S's own strategy-engineering work found that "the naive stop hurt mean return
because the mechanism's own thesis implies price often probes deeper before reverting"
(`scripts/phase8_hypothesis_s_atr_stop_comparison.py` docstring). The same pattern appears to hold here: many
Monday RTH sessions apparently give back part of the move — or move against the position first — before the
session's own edge (whatever produces the positive mean) reasserts itself by the close. A stop tight enough to
bind 60% of the time is, in large part, cutting off trades **before** they would have recovered, converting what
would have been a small loss or an eventual win into a locked-in loss at the stop level. That is also
mechanically why drawdown gets *worse* under the tighter stop: more trades locked in at a fixed −51.6pt loss
each, in sequences, produces deeper cumulative drawdowns than letting the (comparatively rare) genuinely bad
days run to a worse — but less frequent — outcome at the close.

## 3. What this settles about the stop-design question, taken together with V1/V2

Three genuinely different stop designs were tried, each frozen before its own result was seen, none searched
for a favorable outcome:

1. **Wide, multi-day-scaled (V1)**: essentially inert (0.4% bind rate) — strategy performs at its "natural,"
   effectively stop-free level.
2. **Wide, RTH-scaled (V2)**: also essentially inert (0.4% bind rate) — same result as V1, confirming the window
   wasn't the lever.
3. **Tight, fixed-point (V3)**: binds meaningfully (59.9%) — and decisively hurts every metric.

**The honest conclusion, stated plainly**: for this specific edge, on this sample, a binding price stop is not
an improvement — it is actively harmful. The design that performs best of the three tested is the one that is,
in practice, closest to no price stop at all, exiting only at the scheduled RTH close. This is not "we gave up
on risk management" — it is an evidence-based finding, arrived at by testing (not assuming) the alternative,
exactly as RESEARCH_RULES.md 0.2 requires ("tested head-to-head, not assumed in either direction").

## 4. Updated recommendation for this design element

**Do not add a price-based stop to this strategy** unless a future, differently-motivated design (e.g., one
targeting a specific maximum account-risk figure the owner states directly, accepted as a real cost to
performance rather than sought as a free improvement) requires one for reasons beyond this backtest. The
time-based exit (RTH close) is, on the evidence gathered across V1–V3, this design's real and *sufficient* risk
control for the sample tested — trades that go against the position are bounded by the session's own close,
without needing a separate price trigger that (per V3) actively destroys value here.

## 5. Variant budget

Not logged against the variant budget. Discovery-phase strategy-assembly work, same category as V1/V2.
