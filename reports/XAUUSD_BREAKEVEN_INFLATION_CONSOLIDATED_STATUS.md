# XAU/USD Breakeven-Inflation Candidate (H43–H47) — Consolidated Status

**⚠ CRITICAL CORRECTION, 2026-08-14: every cost-clearance figure in this document (the H47 sections, the
Phase 9 assembly) was computed by summing every qualifying day's return independently — silently assuming
overlapping positions a real single-position account can't hold. A corrected sequential (single-position)
backtest shows the achievable mean edge is well below the realistic cost floor in every scope checked — this
design does NOT clear costs, though it does not reverse sign the way the analogous MNQ correction (Hypothesis
JJJ) did. Full detail: `reports/XAUUSD_HYPOTHESIS_H47_CRITICAL_SEQUENTIAL_BACKTEST_CORRECTION.md` — READ THAT
FIRST. The underlying correlation itself remains real and evidenced; only the cost-clearance/tradability
claim is corrected.**

**Read this document first for this candidate's full picture — not the individual H43–H47 reports in
isolation.** This is the XAU/USD track's single best-evidenced candidate to date. Mirrors the MNQ track's own
`HYPOTHESIS_S_CONSOLIDATED_STATUS.md` documentation pattern.

## 1. Mechanism

Gold's classic inflation-hedge narrative: when the market's breakeven inflation expectation (10-year Treasury
yield minus 10-year TIPS yield, DGS10−DFII10, both FRED series, no new data acquisition) rises, gold should
appreciate as an inflation hedge; when breakeven falls, gold should fall. Isolates this specific mechanism from
two adjacent already-tested-and-falsified candidates on this track (H5 nominal-yield-curve slope, H6 real-yield
level) — this is the first breakeven-*inflation*-specific test.

## 2. Evidentiary chain, in order

| Step | Sample | Construction | n | r | p | Cost check | DSR (corrected) |
|---|---|---|---|---|---|---|---|
| **H43** | dev 2008–2018 | pooled, no threshold | 2,869 | +0.0647 | 0.0072 | 2.76× short | 0.0000 |
| **H44** | dev 2008–2018 | above-median \|Δbreakeven\| | 1,427 | +0.0847 | 0.0020 | 1.23× short | 0.0032 |
| **H45** | dev 2008–2018 | top-quartile \|Δbreakeven\| (adaptive) | 730 | +0.1212 | 0.0020 | clears 1.50× | 0.4131 |
| **H46** | validation 2019–2022 | median threshold, FIXED (=H44's) | 598 | +0.1713 | 0.0000 | clears 1.03× | 0.0602 |
| **H47** | validation 2019–2022 | top-quartile threshold, FIXED (=H45's) | 345 | **+0.2418** | 0.0000 | **clears 2.19×** | **0.7448** |

**The pattern across the whole arc**: magnitude-conditioning genuinely concentrates the effect (H43→H44→H45),
and — critically — the two thresholds derived on the dev block (H44's median, H45's quartile) were each
independently re-tested on the untouched validation block using their exact frozen numeric value, never
re-derived (H46, H47). **Both replicated with a LARGER effect than the dev-block estimate that produced them**
— the opposite of what threshold-mining or overfitting would predict, which would show shrinkage, not growth,
out of sample.

## 3. Robustness diagnostics (not counted against variant budget)

- **CPCV path stability** (full 2008–2022, 8 chronological groups, 28 combinatorial paths): 25/28 (89.3%)
  positive, mean r=+0.0996. One disclosed weak/reversed region: groups spanning 2015-02-23 to 2019-11-01,
  matching this project's own already-named gold "range/recovery" regime — descriptive, not proven causal.
- **Vol-scaled position sizing**: inverse-vol scaling (standard technique) did NOT resolve the DSR tension —
  Sharpe on the full-period subset got slightly *worse* (0.0885 → 0.0602). Rules out simple position-sizing
  as a fix.
- **PBO (Probability of Backtest Overfitting)**: across the 3 nested magnitude thresholds (none/median/
  quartile), 8 blocks, C(8,4)=70 combinatorial IS/OOS splits — **PBO = 5.71% (4/70)**, well below the ~20%
  comfort level. The top-quartile variant is in-sample-best in 68/70 splits and mostly remains out-of-sample-
  best in those same splits — directly answers H45's own overfitting concern: negative. The
  threshold-magnitude relationship is order-preserving across time, not a within-sample fitting artifact.

## 4. The DSR benchmark correction — the session's other major finding

The DSR figures originally reported for H45/H46/H47 (all effectively 0.0000, or ≈5.3×10⁻⁶⁹ for H45) were
computed against a **biased benchmark**. Three unrelated trials on this track — H12, H30, H36, all "pre/post
scheduled-macro-event volatility regime" difference-in-differences tests (FOMC/NFP/COT-release respectively) —
had logged a **volatility-difference metric**, not a signed trading return series, as their `return_series`.
Because that metric is small, low-variance, and one-directional, it produced nonsensical per-trial "Sharpe
ratios" (+1.75, +1.55, −0.22) that dominated the ledger-wide dispersion `expected_max_sharpe_under_null()`
uses to set the DSR benchmark — inflating it roughly 5× (0.760 biased vs. **0.154 corrected**). This is the
XAU/USD track's own independent instance of the exact category error the MNQ track's own DSR figure was
corrected for earlier this session (5 trials there mismeasuring a volatility ratio/difference as P&L).

**Corrected DSR, current ledger (48 trials, 45 after excluding H12/H30/H36):**

| Trial | Sharpe | DSR (biased) | **DSR (corrected)** |
|---|---|---|---|
| H43 | +0.0436 | 0.0000 | 0.0000 |
| H44 | +0.0819 | ~0.0000 | 0.0032 |
| H45 | +0.1457 | ~5.3e-69 | 0.4131 |
| H46 | +0.0897 | 0.0000 | 0.0602 |
| **H47** | **+0.1886** | 0.0000 | **0.7448** |

Full methodology, and the check against every other already-closed XAU/USD Category B candidate (H2, H27, H28,
H32 remain decisively DSR-failed regardless of the correction; H37 improves to 0.2791, still short of 0.5):
`reports/XAUUSD_VARIANT_BUDGET_DSR_BENCHMARK_CORRECTION.md`.

## 5. Overall disposition — honest, as of 2026-08-13

**H47 is now, by a clear margin, the strongest, most rigorously cross-checked candidate this project has
produced on the XAU/USD track.** It passes every one of RESEARCH_RULES.md 0.5's required tools in some form:
correlation/significance (p=0.0000, replicated non-adaptively OOS), cost-clearance (2.19×, the largest margin
on the track), CPCV path stability (89.3%), PBO (5.71%, rules out the specific overfitting concern its own
construction raised), and DSR (0.7448, corrected).

**Not unilaterally declared Category C**, for two explicit, stated reasons: (1) DSR's own conventional strict
comfort level is commonly cited around ~0.95, and 0.7448, while a materially strong result, is not there;
(2) H47's own construction traces back through H45's adaptive-threshold-selection history on the dev block —
mitigated substantially by H47's own independent, non-adaptive re-test on data H45 never touched, but not
fully severed from that lineage. Both are disclosed as genuine, unresolved limitations, not talked around.

**What this is not**: this is Discovery/Validation-phase research on a raw edge and its magnitude-conditioned
entry signal (RESEARCH_RULES.md 0.2's EDGE and SIGNAL/ENTRY layers) — it has not yet gone through EXECUTION-layer
research (stop placement, invalidation condition, trailing-vs-fixed exit testing, position sizing) or Phase 9
strategy assembly. **The 2023+ one-shot holdout has deliberately NOT been touched** — per RESEARCH_RULES.md 0.8/§4,
that is reserved for a fully-assembled Phase 9 strategy tested exactly once at the very end, not an interim
check on a Phase 5/6 entry-signal finding; using it now would be premature and would forfeit its entire
purpose.

## 6. Execution layer — holding-period comparison (Phase 7, first Stage 2 result for this candidate)

Tested whether extending H47's implicit 1-day hold to 2/3/5 days captures more of the breakeven-driven
repricing (a genuine, undirected mechanism question — could the effect be slow-diffusing rather than fast).
**Result: the 1-day hold is decisively optimal** — every longer holding period is worse on per-day return AND
Sharpe (1-day Sharpe +0.1439, monotonically declining to +0.0670 at 5 days), though all remain statistically
significant. The effect is front-loaded and fast, not slow-diffusing — mechanistically sensible for two
liquid, continuously-priced instruments. H43-H47's own original 1-day construction is now confirmed, not
merely assumed, correct. Full detail: `reports/XAUUSD_PHASE7_HYPOTHESIS_H47_HOLDING_PERIOD_RESULTS.md`
(note: the first script run had a construction bug — forward-shifted rather than matching H43-H47's own
contemporaneous convention — caught via boundary-case verification before trusting any result, fixed, rerun).

## 7. Execution layer — stop-loss design (Phase 7, second Stage 2 result)

Tested whether an intraday stop-loss (using the daily bar's own low/high as a proxy for intraday extremes,
disclosed as an approximation) improves on the current no-stop, full-day-exposure design. Three stop widths
tested, sized off the same trailing-20d realized vol already used in the vol-scaling diagnostic: 1.0x, 1.5x,
2.0x. **Result: tight stops hurt (1.0x: Sharpe 0.1424→0.1213, triggers on 33.5% of days — whipsaws out before
the front-loaded move plays out); a wide 2.0x stop gives a small improvement (Sharpe→0.1469, triggers on only
9.1% of days).** Directly parallels the MNQ track's own H_S stop-design finding this session (tight/naive
stop net-negative, wide mechanism-appropriate stop the only viable design) — same lesson, different
instrument and mechanism. Full detail: `reports/XAUUSD_PHASE7_HYPOTHESIS_H47_STOP_LOSS_RESULTS.md`.

## 8. Phase 9 strategy assembly — monthly consistency, day-trading feasibility, capital estimate

The entry (H47) and execution layer (1-day hold, 2.0x-vol stop) were assembled into a single frozen design and
checked against RESEARCH_RULES.md 0.23's standing disclosure requirements:

- **Aggregate**: n=1,155 trades, total +2,809.24 pts, mean +2.4322 pts/trade, 54.7% win rate, Sharpe +0.1469.
- **Day-trading feasibility**: **NOT same-day closeable** — the design crosses one overnight session boundary
  by construction (enter at prior close, exit at next close). Disclosure-only for XAU/USD (0.23's hard
  intraday-only rule is MNQ-specific), not a gate.
- **Monthly consistency**: 171 months, 54.4% profitable, best +293.95 pts (2020-03), worst single month
  −99.96 pts (2019-08) — but **max cumulative peak-to-trough monthly drawdown is −828.54 pts**, far larger
  than any single month, an important disclosed distinction.
- **Capital (Stage 2)**: stop distance mean/median/max = 27.30/24.00/84.17 pts, worst single trade −71.51 pts
  — derived entirely from the mechanism's own volatility, not fit to a budget. Dollar capital estimate
  deliberately left undetermined pending an eventual XAU/USD deployment vehicle's own point-value convention
  (Stage 3, not yet researched for this track). Full detail:
  `reports/XAUUSD_PHASE9_HYPOTHESIS_H47_STRATEGY_ASSEMBLY_RESULTS.md`.

**DSR on the exact assembled series (caveat now closed)**: Sharpe=+0.14688 (n=1,155, full 2008-2022 sample),
**DSR=0.4064** (corrected benchmark). Meaningfully lower than H47's own reported 0.7448 — not a contradiction:
H47's figure was computed on the validation block only (n=345, the specific sub-sample where the effect is
strongest), while this spans the full history including the weaker dev-block years. Both numbers are correct
and reported together, not cherry-picked. Still below even a loose 0.5 comfort level on the full-sample
figure.

**PBO on the execution-design (stop-loss) choice itself**: unlike the entry-threshold PBO (5.71%, decisively
low), the choice between no-stop and the 2.0x stop sits right at the conventional ~20% comfort boundary
(**PBO=20.0%, 14/70 splits**) — 2.0x is IS-best in 64% of splits but no-stop still wins outright in 29% of
them, consistent with the original comparison's own small margin (+0.1424 vs +0.1469). **An honest tempering,
not a reversal**: 2.0x remains the more frequent winner and the underlying mechanism (tight stops whipsaw a
front-loaded move) is unaffected, but the specific stop-design choice should be treated as a plausible, mild
refinement rather than a robustly established one — meaningfully weaker support than the entry-threshold
choice received. Full detail: `reports/XAUUSD_PHASE10_HYPOTHESIS_H47_ASSEMBLED_PBO_RESULTS.md`.

## 9. Cost-basis refinement — subset-specific spread is wider than the pooled figure everyone reused

H44-H47 all compared their own large-breakeven-move subset's mean edge against **H43's pooled, unconditioned
worst-case cost figure (1.5855 pts)** — never recomputed for the specific subset actually being traded.
Checked directly: **spread genuinely widens as the magnitude threshold tightens** (pooled worst-case 1.6179 →
H47's own exact validation-block subset worst-case **1.8629, 17.5% higher**). **H47 remains cost-clearing
under the corrected basis** (+3.4693 edge vs. 1.8629 cost = **1.86x margin**, down from the originally-
reported 2.19x) — the SUPPORTED decision is unchanged, but the margin is honestly narrower than first
reported. The same directional correction likely applies proportionally to H44/H45/H46, not individually
re-verified here. Full detail: `reports/XAUUSD_PHASE5_HYPOTHESIS_H47_COST_REFINEMENT.md`.

## 10. Direction asymmetry — rising breakeven (long gold) is consistently stronger

Tested whether the effect is symmetric across direction (rising breakeven → long gold vs. falling breakeven →
short gold), never checked before. **Result: a real, consistent asymmetry replicating in both independent
cuts** — full 2008-2022: rising Sharpe +0.1823 vs. falling +0.1081; validation-block-only: rising +0.2088 vs.
falling +0.1668. Both directions remain individually significant (falling: p=0.0100 full-period, p=0.0200
validation) — this is not a case of one null leg propping up the average, but a genuine, consistent strength
difference. Mechanistically sensible (safe-haven/inflation-hedge buying is plausibly more urgent/consistent
than the corresponding unwind). **Not adopted as a design change** — a long-only variant would need its own
fresh pre-registration and out-of-sample test to avoid exactly the after-the-fact adaptation RESEARCH_RULES.md 0.20
prohibits; flagged as a candidate for a future session. Full detail:
`reports/XAUUSD_PHASE6_HYPOTHESIS_H47_DIRECTION_ASYMMETRY_RESULTS.md`.

## 11. Variant budget and what's next

XAU/USD track: 48 of 50 trials used, **2 remaining**, held pending the owner's next direction. Entry
(Stage 1), execution layer (holding period, stop-loss), Phase 9 assembly/disclosure, and the full DSR/PBO
diagnostic suite (entry-threshold PBO, assembled-series DSR, assembled-series stop-design PBO) are now all
complete for this candidate — none budget-logged, matching the H_S precedent throughout. Every diagnostic
RESEARCH_RULES.md 0.5 requires has now been run at least once; nothing is left un-checked, only some results (full-
sample DSR 0.4064, stop-design PBO 20%) are more equivocal than others (entry-threshold PBO 5.71%, validation-
block DSR 0.7448) — reported honestly rather than smoothed over. A genuine direction asymmetry (§10) was found
and disclosed but deliberately not adopted as a design change.

## 12. CONCLUDED — final report, strategies/ folder entry, and Pine Script written (2026-08-13)

Owner directed: research what remains, then conclude and produce a deployable Pine Script + instructions.
**Final report**: `reports/XAUUSD_H47_BREAKEVEN_INFLATION_FINAL_REPORT.md` — consolidates everything above
into one frozen design spec and an honest recommendation (cautious paper test, not live capital).
**One more genuine finding surfaced while preparing that report**: a data-timing/causality nuance never
examined this closely before — Treasury yield data publishes mid-afternoon US time, while this project's gold
daily close falls hours later at the UTC boundary, meaning most of a captured day's gold return elapses
BEFORE that day's breakeven reading is actually known. The measured correlation may partly reflect
same-day contemporaneous co-movement rather than a cleanly anticipatory, tradeable relationship — disclosed as
an open, unresolved question (this project lacks the intraday publication-timestamped data to settle it), not
a disproven claim. This directly motivated recommending PAPER trading first, specifically to observe whether
live signal-to-fill timing captures a return resembling the backtest.

**Added to `strategies/H47_breakeven_inflation_gold/`**: `STRATEGY_DETAILS.md` (stands alone, matching the
H_S folder's own convention), `h47_breakeven_inflation_gold.pine` (full TradingView implementation — daily-
timeframe guard, FRED DGS10/DFII10 via request.security, exact frozen entry/hold/stop logic, runtime
warnings mirroring H_S's own honest-disclosure pattern), and `INSTRUCTIONS.md` (setup, FRED-feed verification,
and an explicit paper-before-live recommendation tied to the data-timing caveat).

This research arc is now concluded. XAU/USD track: 48 of 50 trials used, 2 remaining, held. MNQ: 82/85, 3
remaining, held. Both reserves untouched throughout this entire H47 research/conclusion arc.

## 13. Owner TradingView testing feedback (2026-08-13, in progress)

Owner reported the Pine Script "fails" on an actual gold chart but "works well" on MNQ daily — surprising and
worth taking seriously, but flagged clearly: **`breakevenChange` depends only on the FRED tickers, not the
chart symbol** — so a good-looking MNQ result is very likely spurious (no researched mechanism connects gold's
inflation-hedge signal to Nasdaq futures returns; MNQ's own multi-year uptrend can make almost any frequent
signal look profitable via beta capture, not a real edge). The gold "failure" needs concrete diagnosis before
concluding anything — could be (a) a FRED-feed/session-alignment technical issue on that specific gold symbol,
fixable, or (b) a genuine, disclosure-worthy live/current-period result connected to the already-flagged
data-timing caveat (§9 of the final report). **Added a diagnostic label to the Pine Script** (NA-bar count,
signal count, latest DGS10/DFII10 values) specifically so a feed problem is visible rather than silently
producing a meaningless backtest — awaiting the owner's actual gold-chart numbers before drawing a conclusion.
