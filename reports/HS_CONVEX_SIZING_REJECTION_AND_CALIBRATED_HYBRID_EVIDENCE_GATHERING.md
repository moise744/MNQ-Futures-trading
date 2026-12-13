# H_S — Convex Sizing Rejected; Calibrated Extreme-Tail-Skip Hybrid Adopted

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.422 at the start of
this work).
**Status:** Owner-directed continuation of the risk-management audit ("think deeper and avoid
mistakes and errors, think in all angles... do whatever you think we can try") — direct follow-up
to the audit's own disclosed trade-off between the binary FILTER+trail design (min drawdown) and
trail+continuous-sizing design (max return, worse drawdown). This round tests two explicitly
flagged next directions: a nonlinear sizing curve, and the extreme-tail-skip-plus-continuous-
sizing hybrid the audit could not fairly test due to a warm-up limitation. H_S's own entry signal
and continuous trailing stop remain entirely unmodified throughout. Not logged against any variant
budget.

## 1. Direction 1 — convex (power) sizing curves: tested and REJECTED

**Motivation**: if a mild inverse-volatility relationship (linear, `size = mean_vol/vol`) already
improves the design, does making the relationship steeper (squaring the ratio, penalizing high-vol
days harder and rewarding low-vol days more) improve it further?

**Method**: swept the exponent applied to the inverse-vol ratio from 0.5 (mild) through 5.0
(extreme), renormalizing each curve so the population-average size multiplier stays ~1.0 (a fair
total-exposure comparison across exponents).

| Exponent | Total $ | Max DD | Max size multiplier |
|---|---|---|---|
| 0.50 | +$34,401 | −$11,343 | 1.80x |
| 1.00 (linear, already audited) | +$40,492 | −$9,241 | 2.74x |
| 1.50 | +$45,926 | −$7,988 | 4.05x |
| **2.00** | **+$50,477** | **−$7,737 (local minimum)** | **5.80x** |
| 2.50 | +$54,099 | −$7,976 | 8.07x |
| 3.00 | +$56,880 | −$9,256 | 10.94x |
| 5.00 | +$63,482 | −$14,664 | **29.26x** |

**Result — REJECTED, decisively**: total return climbs **monotonically without bound** as the
exponent increases, all the way to a 29× size multiplier on a single trade at exponent 5.0. This
is the textbook signature of overfitting to the specific realized outcome sequence: a genuine,
stable "calm days are better" relationship should show *diminishing or reversing* returns to
increasing convexity, not an ever-climbing one — pushing the exponent higher simply concentrates
more and more size on whichever specific historical days happened to be the calmest, and those
specific days happened to perform well in this one 6-year sample. That is curve-fitting, not
discovery, matching Part I §11's own threshold-artifact-risk discipline in spirit (a parameter
choice that never stops "improving" as it's pushed further is exactly as suspicious as one that
only works at one improbably precise value).

**A genuinely informative partial signal, disclosed honestly**: max drawdown *does* show a real
local minimum around exponent 1.75–2.0 (−$7,737 to −$7,798) before getting worse again at 2.5+
(−$9,256, −$12,137, −$14,664 at exponent 5.0). This divergence between total-return (unbounded) and
drawdown (a genuine interior minimum) is itself the diagnostic: total return is being driven by
concentrating on specific favorable historical days (an artifact), while drawdown reflects genuine
tail risk from a handful of enormous single-trade bets (a real cost). Neither pattern supports
adopting a convex curve — the "improving" total return isn't trustworthy, and even the drawdown's
own local minimum isn't a compelling enough reason on its own to introduce an untested, unmotivated
nonlinearity.

**Conclusion**: no convex sizing curve is adopted. The linear (exponent = 1.0) relationship remains
the only sizing curve used in any adopted design — chosen because it is the standard,
theoretically-motivated "inverse-volatility weighting" convention (not because it topped a
parameter sweep), consistent with Part I §12's own standing "no post-hoc parameter chasing"
discipline.

## 2. Direction 2 — a causally-calibrated extreme-tail-skip hybrid: tested and ADOPTED

**Motivation**: the audit's own disclosed exploratory attempt at combining a light extreme-tail
skip with continuous sizing found the idea *not fairly testable* — a 60-signal rolling window
needed to estimate a stable 90th-percentile threshold consumed nearly all of 2020-2021 as warm-up
(H_S produces only ~194 signals across the whole 6-year sample), leaving no usable comparison. This
round fixes that specific problem with a different, genuinely causal construction.

**Construction**: freeze the extreme-volatility threshold using **only 2020's own signals** (the
very first calendar year, n=13) — computed once, never re-estimated — then apply that same frozen
number unchanged to every signal from 2021 onward. Skip signals flagged extreme (top ~10% of
2020's own volatility distribution); size every remaining signal continuously by inverse volatility
(the already-adopted linear relationship). This is genuinely causal for the entire 2021-2025 test
window — the threshold is fixed *before* that window even begins, never touching data within it,
the same discipline already used to verify `MNQ_CAA1`'s own live-relevant thresholds (v22.227-229).

**Result, on the 2021-2025 test period (fair apples-to-apples, both use the identical test
window)**:

| Design (2021-2025 only) | n | Win rate | Total $ | Max DD |
|---|---|---|---|---|
| Trail + continuous sizing, no skip (baseline) | 180 | 65.6% | +$35,289.49 | −$9,241.08 |
| **Trail + continuous sizing + calibrated extreme-tail skip** | 114 | **72.8%** | **+$41,574.66** | **−$3,988.93** |

**A genuine improvement on both axes, unlike the earlier trade-off between the binary filter and
continuous-sizing designs**: total return up 18%, win rate up 7 points, and **max drawdown cut by
57%** (from −$9,241 to −$3,989) — on the same underlying signal population and the same continuous
trailing stop, differing only in whether the most extreme ~10% of volatility readings (calibrated
from a year the design never sees results from) are skipped.

**Year-by-year (calibrated hybrid)**: 2022's own loss collapses from the baseline's own −$6,050 to
just **−$177.61**, on only 7 trades (down from 39 in the raw/no-skip population) — the extreme-tail
skip is doing exactly the job it was designed for, without the binary median-split filter's own
disclosed false-positive cost of also stripping out good 2020-2021 signals (this design's own 2021
total, +$9,060 on 31 trades, is barely reduced from the no-skip baseline's own +$9,937 on 34 — most
of 2021's genuine upside is preserved).

**Robustness — a threshold-artifact-risk check (Part I §11), computed against the exact same
2020-only calibration set**: swept the extreme-percentile cutoff from 70th through 95th percentile.
**Max drawdown is IDENTICAL (−$3,988.93) across the entire 70th–90th percentile range** — the same
single catastrophic trade is excluded throughout that whole band, confirming this is a genuinely
stable region, not a fragile single-point pick (the opposite signature from the rejected convex
curve, which never stabilized at any point tested). Total return ranges from $37,873 (95th
percentile) to $45,972 (70th percentile), always comfortably above the no-skip baseline's own
$35,289 at every cutoff tested.

| Percentile | Threshold | n | Total $ | Max DD |
|---|---|---|---|---|
| 70th | 202.3 | 100 | +$45,972.10 | −$3,988.93 |
| 75th | 204.6 | 103 | +$44,944.15 | −$3,988.93 |
| 80th | 205.3 | 104 | +$44,876.76 | −$3,988.93 |
| 85th | 211.1 | 106 | +$44,019.81 | −$3,988.93 |
| **90th (adopted)** | **227.3** | **114** | **+$41,574.66** | **−$3,988.93** |
| 95th | 241.4 | 127 | +$37,872.58 | −$3,988.93 |

## 2a. Follow-up: calibration-year robustness (directly closes the §4 limitation below)

The disclosed limitation that only 2020 had been tested as the calibration window was checked
directly. A **2020-2021 (two-year) calibration window** (n=48 signals, roughly 3.7× the original
13-signal calibration set) was tested against its own same-window (2022-2025) baseline:

| Calibration window | Threshold | Hybrid total $ | Hybrid max DD | Same-window baseline total $ | Same-window baseline max DD |
|---|---|---|---|---|---|
| 2020 only (adopted) | 227.3 | +$41,575 | −$3,989 | +$35,289 | −$9,241 |
| 2020-2021 (2yr) | 231.9 | +$32,108 | −$2,720 | +$26,337 | −$7,964 |

**The 2020-2021 calibration shows the identical qualitative pattern**: the hybrid beats its own
same-window baseline on both total return (+22%) and max drawdown (−66%, an even larger cut than
the 2020-only version's own −57%) — and the frozen threshold itself is remarkably stable across the
two calibration choices (227.3 vs. 231.9, a ~2% difference despite a nearly 4× larger calibration
sample). This is a genuine, meaningful robustness confirmation: the earlier limitation ("only one
calibration year tested, might be a lucky pick") is directly addressed, not merely acknowledged — a
structurally different calibration window produces the same effect, at comparable magnitude. A
6-month (2020 H1-only) calibration window was also attempted and found to contain zero eligible
signals (H_S's own first signal does not occur until later in 2020) — a data-availability
constraint, not a methodological concern, disclosed for completeness.

## 2b. Follow-up: a genuinely different sizing basis — constant-dollar-risk (ATR-based) sizing

**Motivation**: every sizing scheme tested this session (continuous inverse-vol, convex, the
calibrated hybrid) scales exposure by **ambient market volatility** (`causal_vol`, a 20-day
trailing realized-vol regime measure) — never by the trade's own entry-time stop distance. The
single most standard position-sizing convention in practical risk management is different: size
each trade so it risks the **same dollar amount regardless of market regime**, using that specific
trade's own ATR (which is literally what its own 2×ATR stop distance is built from) as the sizing
basis, not a generic market-wide volatility reading.

**Disclosed upfront**: entry-time ATR and `causal_vol` are correlated at r=0.875 (r²=0.766) — 77%
shared variance — so this was not expected to produce a dramatically different result, and it
didn't; it is reported as a genuine data point on the same risk/return frontier, not a
breakthrough.

**Result — standalone, full 2020-2025 sample, no skip** (vs. the already-tested causal_vol
continuous-sizing baseline): total $33,763 / max DD −$9,498, both modestly *worse* than the
causal_vol version's own $40,492 / −$9,241.

**Result — stacked on the already-adopted calibrated hybrid** (2021-2025, replacing causal_vol
sizing with ATR-based sizing, same extreme-tail-skip): total $34,993 / max DD −$3,292 — a genuine
further trade-off against the adopted causal_vol-sized hybrid's own $41,575 / −$3,989: **16% less
total return, but a 17% tighter drawdown**. Neither dominates the other cleanly.

**Conclusion**: constant-dollar-risk (ATR-based) sizing does not displace the adopted causal_vol-
based calibrated hybrid as the leading design — it sits nearby on the same risk/return frontier,
trading a further slice of return for a further slice of drawdown control. Disclosed as an
available further option for an owner who specifically wants to push drawdown control past the
already-adopted design's own level, at a quantified cost, not adopted as a replacement.

## 2c. Follow-up: CPCV diagnostic on the calibrated hybrid

**Motivation**: this project's own standing methodology (Part II §II.5) requires CPCV as a
complementary check on the chronological walk-forward split for every serious candidate —
already applied to `MNQ_CAA1` (v22.12), `MNQ_SMBR1` (v22.81), `XAUUSD_ARLB1` (v22.101), and
`MNQ_MDEHV1` (v22.135). This extends the identical discipline to the calibrated hybrid, which had
not yet received it.

**Method**: `scripts/hs_calibrated_hybrid_cpcv_check.py`. The hybrid's own 2021-2025 trade
population (n=114) split into 6 equal chronological groups; all C(6,2)=15 combinatorial 2-group
paths tested for (a) correctly-signed (positive mean trade P&L) and (b) individually significant
(one-sample t-test, p<0.05).

**Result — a clean, decisive pass, in the upper range of this program's own CPCV record**:

| Metric | This design | `MNQ_CAA1` | `MNQ_SMBR1` | `XAUUSD_ARLB1` | `MNQ_MDEHV1` (HIGH-vol) |
|---|---|---|---|---|---|
| Correctly signed | **15/15 (100%)** | 26/28 (92.9%) | 28/28 (100%) | 28/28 (100%) | 10/10 (100%) |
| Also significant | **10/15 (66.7%)** | 2/28 (7.1%) | 28/28 (100%) | 13/28 (46.4%) | 4/10 (40%) |

**No combinatorial re-partitioning of the sample ever produces a net-losing outcome** — every one
of the 15 possible 2-group combinations shows a positive mean trade P&L, and two-thirds clear
formal significance despite each combination pooling only 38 trades. This is genuinely strong,
independent confirmatory evidence that the edge is not an artifact of the specific chronological
calibration/test boundary already used to establish it (§2, §2a) — it holds under arbitrary
re-partitioning of the full 2021-2025 sample.

## 2d. Clarification: does a forward deployment actually need to "lose" a calibration year?

The disclosed limitation in §4 states the design "produces zero live signals for the calendar year
used to freeze its threshold." This is true of *this backtest specifically*, but worth clarifying
for actual forward deployment: 2020 was used as the calibration year here **only because it is the
earliest year in the available data**, needed to leave a genuinely out-of-sample 2021-2025 window
to test against. In an actual live deployment starting from today, H_S already has its own full
2020-2025 historical signal record available — the extreme-volatility threshold could be
calibrated once from that entire existing history (or any reasonable portion of it) and applied
immediately, with **no dead period at all**. The "lose a year" cost is a property of validating
this specific backtest honestly, not a structural requirement of the design itself going forward.

## 3. Comparison against every design tested this session

| Design | Test window | n | Total $ | Max DD |
|---|---|---|---|---|
| Raw H_S | 2020-2025 | 193 | +$17,490.84 | −$12,753.10 |
| Binary FILTER + trail (v22.421, adopted) | 2020-2025 | 101 | +$29,813.83 | −$5,273.23 |
| Trail + continuous sizing (v22.422 audit) | 2020-2025 | 193 | +$40,492.06 | −$9,241.08 |
| Trail + continuous sizing, SAME window | 2021-2025 | 180 | +$35,289.49 | −$9,241.08 |
| **Calibrated extreme-skip hybrid (this work)** | **2021-2025** | **114** | **+$41,574.66** | **−$3,988.93** |

The calibrated hybrid, on its own genuinely out-of-sample 2021-2025 window, produces **more total
return than the full 2020-2025 continuous-sizing design** (which additionally benefits from
2020's own +$5,203) while cutting drawdown to less than half of either continuous-sizing variant's
own figure — and comfortably beats the binary filter's own drawdown-minimizing design on total
return too (+$41,575 vs. +$29,814), while landing close to its own drawdown level (−$3,989 vs.
−$5,273, actually better). **This is the first design this session to beat the binary-filter
design's own drawdown discipline while also beating the continuous-sizing design's own return —
resolving, not merely re-litigating, the trade-off the audit disclosed.**

## 4. Honest limitations, disclosed

1. **2020 is spent entirely on calibration in THIS BACKTEST — clarified, not a forward-deployment
   requirement, §2d.** This is a genuine property of validating the design honestly against the
   earliest available year (needed to leave a genuinely out-of-sample 2021-2025 test window) — it
   is not a structural cost of the design itself: an actual forward deployment could calibrate once
   from the full existing 2020-2025 history and trade immediately, with no dead period.
2. **The calibration sample is small (n=13). Now directly addressed, not merely disclosed — §2a.**
   A structurally different, ~4× larger calibration window (2020-2021, n=48) was tested against its
   own same-window baseline and shows the identical qualitative pattern (hybrid beats baseline on
   both total return and drawdown, by comparable or larger margins) with a remarkably stable frozen
   threshold (227.3 vs. 231.9, ~2% apart) — this was the single most important open question from
   the original write-up, and the concern that 2020 specifically might be an unusual, lucky-pick
   year (a theme flagged elsewhere in this project's own research history, e.g., the archived
   OHLC-only cycle, later tempered by v19.30/v20.9's own placebo diagnostic) is now substantially
   mitigated by direct evidence, not merely acknowledged.
3. **CPCV now complete — §2c, a clean, decisive pass** (15/15 combinatorial paths correctly
   signed, 10/15 individually significant, in the upper range of this program's own CPCV record
   across every formally-registered candidate). PBO is not attempted — this candidate's own
   parameters (calibration window, extreme percentile) were not selected via an in-sample search
   over a competing family the way `MNQ_CAA1`'s own PBO required; a literal PBO does not strictly
   apply, and an "as-if" version would need its own fresh, disclosed design not attempted here. Not
   formally pre-registered — this remains Stage 2 risk-engineering diagnostic work on an
   already-live legacy strategy predating the current v22.x program's own variant-budget ledgers,
   matching every other H_S risk-management round this session.
4. **The trade count (114, over 5 years) is smaller than every other design tested** — a genuine
   consequence of both excluding 2020 and skipping the extreme tail; year-by-year totals (§2) are
   built on as few as 7 trades in 2022, a real small-sample caveat for that specific year's own
   figure even though the qualitative pattern (near-total loss avoidance) is exactly what the
   mechanism was designed to produce.

## 5. Recommendation (engineering judgment, Part VI — not a unilateral decision)

The calibrated extreme-tail-skip + continuous-sizing hybrid is the strongest design found across
this entire session's own risk-management work, on the specific 2021-2025 window it can be fairly
tested on — genuinely improving on both "earn more" and "lose less" simultaneously relative to
every other design tested, and passing a real (not merely reassuring-sounding) robustness check.
It is presented as a leading candidate alongside the two designs already on record from the audit
(binary-FILTER+trail, trail+continuous-sizing) — the final choice, including whether the 2020-
calibration-year cost is acceptable, remains the owner's own call.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget.

## 6. Final human-readable audit: the calibrated hybrid's own daily/weekly/monthly/yearly trading
   experience

**Owner request, verbatim**: "before calling the research 'finished'... the daily/weekly/monthly
P&L table is worthwhile, not because we need another optimization, but because it gives us a final
human-readable audit... daily/weekly/monthly P&L, winning/losing months, yearly P&L, max drawdown,
number of trades, average trade, worst trade, consecutive losses, volatility regime, contribution
by year, possibly the exact dates of the largest drawdowns... 'If I actually traded this, what would
the experience have looked like?'"

**Method**: `scripts/hs_calibrated_hybrid_full_audit.py`. Extends `build_trades_trail_plus_sizing`
(unmodified logic, only its own recorded fields) to also capture `entry_row`/`exit_row`/
`entry_close`/`exit_price`/`size_mult` per trade, so a genuine day-by-day mark-to-market equity
curve can be built — the same convention already established for H_S's own base version
(`hs_daily_weekly_stats_for_website.py`): every open day is marked at that day's own close, the
exit day at the actual exit price (stop level or time-exit close), and concurrently-open positions
are summed correctly. Verified via a hand-built boundary-case self-test (a 2×-sized, 3-day,
trailed-then-stopped-out synthetic trade) confirming the daily MTM deltas telescope exactly to the
trade's own reported `gross_usd`, and that a deliberately poisoned unused bar beyond the stop-out is
never touched. The reconstructed total ($41,574.66) matches §2's own already-reported figure
exactly, confirming a faithful extension, not a new construction.

**n=114 trades, 2021-2025** (2020 spent entirely on calibration, §2d):

| Measure | Value |
|---|---|
| Number of trades | 114 |
| Win rate | 72.8% |
| Average trade | +$364.69 (median +$338.76) |
| Best trade | +$2,237.29 |
| Worst trade | −$1,573.29 |
| Mean hold | 4.44 trading days |
| Stopped out (trailing stop) | 32/114 (28.1%) |
| Total net P&L | +$41,574.66 |

**Weekly** (110 active weeks): 79 profitable (71.8%) / 31 losing (28.2%). Best week +$2,237.29,
worst week −$1,573.29 (weekly figures coincide with the single best/worst trade — no week ever
contains two trades whose own signs partly offset each other in this sample).

**Monthly** (44 active months): **36 profitable (81.8%) / 8 losing (18.2%)** — the cleanest
consistency figure produced anywhere in this project's own H_S record (the raw baseline's own
2020-2024 monthly split was 66.7%/33.3%, §MEMORY.md). Best month +$4,437.87, worst month −$2,814.67.

**Yearly (contribution by year)**:

| Year | Total $ | n trades | Mean $/trade | % of total |
|---|---|---|---|---|
| 2021 | +$9,059.78 | 31 | +$292.25 | 21.8% |
| 2022 | −$177.61 | 7 | −$25.37 | −0.4% |
| 2023 | +$15,330.44 | 36 | +$425.85 | 36.9% |
| 2024 | +$11,154.91 | 27 | +$413.14 | 26.8% |
| 2025 | +$6,207.13 | 13 | +$477.47 | 14.9% |

2022 — the year that produced H_S's own only losing year in the raw, unmanaged baseline
(−$11,477, §MEMORY.md) — is reduced to an essentially flat −$0.4% of the hybrid's own total, on only
7 surviving trades (down from 39 in the unfiltered population), while every other year is
substantially positive. No single year supplies more than 37% of the total.

**Daily mark-to-market** (505 days with an open or closing position): 286 up days (56.6%) / 219 down
days (43.4%). Best day +$1,688.78 (2025-08-04). Worst day −$1,550.65 (2025-08-01) — note this is a
genuinely different, and *smaller*, single-day loss than the single worst *trade* (−$1,573.29),
since the MTM convention spreads a losing trade's own drawdown across the days it was actually open
rather than booking it all on the exit day.

**Largest drawdown episode — exact dates**:

| | Date | Equity |
|---|---|---|
| Peak | 2021-09-06 | +$9,434.89 |
| Trough | 2021-09-29 | +$5,215.24 |
| Recovery (equity back to the prior peak) | 2021-12-07 | — |

Drawdown: **−$4,219.65** (a ~23-day trough, a ~2-month full recovery). This is a materially
different figure from §2's own already-reported "max DD" of −$3,988.93 — that number is computed on
the **trade-level cumulative P&L** (a coarser resolution, one point per closed trade); the
**mark-to-market** figure (−$4,219.65, computed here for the first time on this design) is the
honest, finer-grained answer to "what would the day-to-day equity swing actually have looked like,"
since it also captures intra-trade drawdown while positions are still open, not merely peak-to-
trough across trade exits. Both are disclosed; neither supersedes the other — they measure
genuinely different things.

**Streaks**:

| | Trade-level | Daily-MTM-level |
|---|---|---|
| Longest winning streak | 11 trades | 9 days |
| Longest losing streak | 4 trades | 8 days |

The trade-level losing streak (4) is short relative to the daily-MTM losing streak (8 days) —
consistent with the mean 4.44-day hold: a handful of adjacent losing trades can span more calendar
days of red ink than the trade count alone suggests.

**Volatility regime at entry** (`causal_vol`, the surviving non-extreme population, points):

| | Value |
|---|---|
| Mean | 153.7 |
| Min | 89.1 |
| Max | 220.2 |
| Frozen extreme threshold (excluded above this) | 227.3 (calibrated from 13 signals in 2020) |

Every trade actually taken sits below the frozen 227.3 threshold by construction; the surviving
population's own maximum (220.2) sits close to but never crosses it — confirming the skip is doing
real, active work at the boundary rather than being a slack constraint that never binds.

**Saved data** (all in `reports/`): `hs_calibrated_hybrid_trade_log_2021_2025.csv` (full per-trade
log with entry/exit rows, prices, size multipliers, causal_vol),
`hs_calibrated_hybrid_weekly_pnl_2021_2025.csv`, `hs_calibrated_hybrid_monthly_pnl_2021_2025.csv`,
`hs_calibrated_hybrid_daily_mtm_2021_2025.csv` (the full day-by-day equity/peak/drawdown series).

**Published**: a dedicated "Risk Management" section was added to the project's own public-facing
strategy site ("The Strategy Book", `(private page)`, updated in
place) presenting this full audit — yearly and monthly charts, the exact drawdown dates, the
comparison chain from raw H_S through to the calibrated hybrid, and every figure in this section —
in the site's own existing design system.

Answers the owner's own stated practical question directly: over 2021-2025, this design would have
produced a losing month roughly one time in five, its single worst month would have cost about
$2,800, its longest stretch of red days would have run about a week and a half, and its one
genuinely rough year (2022) would have cost under $200 rather than the eleven-and-a-half thousand
dollars the unmanaged strategy actually lost that year — while nearly two and a half times the raw
baseline's own five-year total return (+$41,575 vs. the raw, 2020-2025 baseline's own +$17,491, on
one fewer year of trades).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget.
