# Strategy: Monday-RTH Effect (MNQ)

**Status: research-validated, including a genuine out-of-sample confirmation on the project's 2025 one-shot
holdout (2026-08-14) — not yet paper- or live-traded.** **The currently authoritative validation figures are
in §3e (2026-08-23), computed on the precisely-corrected 309-trade `pine_precise` sample — not §3a's original
254/52-trade figures or §3d's own intermediate `pine_fixed` numbers**, both superseded and kept only for the
historical record. Current: **PSR strongly supportive (0.9946) but CPCV somewhat weaker than first reported
(92.9% of combinatorial paths positive, was 96.4%), and thread-level DSR is a *wider*, not narrower, near-miss
(0.9071, was 0.9378)** — the correction made the deployment-blocking bug go away but did **not** resolve, and
in fact slightly widened, the DSR/CPCV near-misses. **Important clarification (§3e)**: the underlying
*research* (n=306, original PSR/DSR figures) was never actually compromised by the stuck-position bug — that
bug was introduced specifically in the Pine deployment's own translation of the research design, not present
in the validated research itself. Read §3c, §3d, §3e, and §8 (Limitations) before trading this.

**⚠ CRITICAL, 2026-08-23 — the deployed Pine Script had two real bugs, now fixed (§3c).** This project's
first-ever Replay Validation pass found the live script did not match its own documented design: a ~10%
fill-timing P&L shortfall, and — far more seriously — a genuine correctness bug that would leave a position
stuck open indefinitely on every US-market-holiday Monday (~9% of trading weeks), directly threatening this
strategy's own zero-overnight-exposure claim. **Both are fixed in the current `.pine` file. If you have an
earlier copy of this script, replace it.** Read §3c before trading this.

## 1. The edge, explained in plain language

MNQ (Micro E-mini Nasdaq-100 futures) tends to drift upward during the regular trading hours (09:30–16:00 ET)
of the first trading session of the week. This is not a weekend-gap effect (the Sunday-reopen-to-Monday-open
move shows no relationship) and not a pre-market effect (Sunday reopen through 09:30 ET shows no relationship
either) — it is specifically a Monday **RTH-session** phenomenon, isolated by successively decomposing a
broader weekday pattern (see §10 for the full discovery chain). No mechanism has been definitively proven;
the working hypothesis is some combination of systematic weekly-rebalancing flow and a "fresh week" positioning
effect concentrated in the most liquid session hours, but this strategy does not depend on that explanation
being correct — the effect is traded on its own statistical merits, not on a proven causal story (RESEARCH_RULES.md 0.6
acknowledges this: the mechanism is plausible, not independently confirmed).

## 2. Exact rules (as tested and as coded)

- **Universe**: MNQ continuous front-month futures, 1-minute bars.
- **Signal**: every Monday (New York calendar day) with a valid RTH session.
- **Entry**: long, at the opening price of the first 1-minute bar with NY time ≥ 09:30 ET. Unconditional — no
  confirmation filter, no delay.
- **Stop-loss**: none, effectively. The design specifies 2×ATR(14, daily, causal) as a nominal stop, but this
  was found (by direct testing, not assumption) to bind on 0/52 holdout trades and just 1/254 development
  trades (0.4%) — two independently-tested stop redesigns (a tighter RTH-only ATR, and a fixed 2×-mean-edge
  stop) were tested head-to-head and **decisively worsened every performance metric**, including drawdown. The
  scheduled RTH close is this strategy's real and only meaningful risk control.
- **Exit**: at the closing price of the last 1-minute bar with NY time < 16:00 ET (RTH close), unless the
  (effectively inert) stop is hit first.
- **Holding period**: same trading session only. Zero overnight exposure by construction — satisfies RESEARCH_RULES.md
  0.23's intraday-only requirement for the MNQ track's final deployed strategy natively, not as an adaptation.
- **Direction**: long only. No short variant has been tested.

## 3. How it actually performed (2020-2025, full sample including the 2025 holdout, net of MEDIUM costs)

| Metric | 2020-2024 (dev+validation) | 2025 (one-shot holdout) | 2020-2025 combined |
|---|---|---|---|
| n trades | 254 | 52 | 306 |
| Win rate | 60.2% | 65.4% | 61.1% |
| Net mean per trade | +22.81 pt | +36.54 pt | +25.14 pt |
| Net total | +5,793.79 pt ($+11,587.59) | +1,900.00 pt ($+3,800.00) | **+7,693.79 pt ($+15,387.59)** |
| Profitable months | 68.3% (28/41) | 75.0% (9/12) | **69.4% (50/72)** |
| Max drawdown (equity curve) | −1,067.96 pt | −1,342.00 pt | −1,342.00 pt |
| Worst losing streak | 7 trades | 4 trades | 7 trades |
| Block-bootstrap significance | not independently tested alone | p=0.1968 (n=52, underpowered alone) | **p=0.0028** |

**The 2025 figures are a genuine out-of-sample test** — every rule above was frozen before any 2025 trade was
computed, and 2025 had never been examined by any step in this strategy's own discovery or design process
before 2026-08-14. Every 2025 metric is directionally at least as strong as the 2020-2024 record, and the
combined 6-year sample clears this project's own α=0.05 significance bar for the first time. Full detail:
`../../reports/MONDAY_RTH_STRATEGY_2025_HOLDOUT_RESULTS.md`.

### Full month-by-month table is in `monthly_performance.csv` in this folder (72 months, 2020-01 through 2025-12).

## 3a. PSR/DSR/CPCV/PBO — full validation pass on the assembled strategy (2026-08-14) — ⚠ SUPERSEDED BY §3d

| Check | Result |
|---|---|
| PSR (vs. benchmark 0) | **0.9970** — clears 0.95, strong evidence per-trade Sharpe > 0 |
| Thread-level DSR (7 looks: PP/QQ/RR/UU raw-edge hypotheses + V1/V2/V3 stop-design comparison) | **0.9378** — does NOT clear 0.95, a genuine near-miss |
| CPCV: fraction of 28 combinatorial 2-group paths with mean > 0 | **96.4%** — direction highly stable across sub-samples |
| CPCV: fraction of paths individually significant+material | 32.1% — modest, individual sub-samples (~76 trades) are underpowered alone |
| PBO (V1 vs. V2 vs. V3 stop-design selection) | **0.5429** — near chance, but driven by V1≈V2 being nearly economically identical (both stops rarely bind), not by the underlying pattern being unstable; V3 is robustly and consistently identified as worse |

**Honest read**: strong evidence the per-trade edge is real and directionally stable (PSR, CPCV), but the
thread-level DSR and the stop-variant-selection PBO both fall short of a clean pass — disclosed here rather
than only citing the more favorable PSR/CPCV figures. Full detail, including why the DSR benchmark used here
is thread-level rather than project-wide (a disclosed scope choice, not equivalent to H_S's own project-wide
figure): `reports/PHASE10_MONDAY_RTH_EFFECT_FULL_VALIDATION.md`.

## 3b. Portfolio note: genuinely uncorrelated with H_S (2026-08-14)

Checked directly against this project's own other live MNQ strategy: monthly P&L correlation between
Monday-RTH and H_S over their 48-month overlapping window (2020-2023) is **r=−0.08 (p=0.589)** — statistically
indistinguishable from zero. The combined two-strategy portfolio's risk-adjusted monthly consistency is better
than either strategy achieves alone, and their worst months don't meaningfully coincide. **This is despite,
not because of, avoided overlap**: H_S's 5-day holding window contains a Monday-RTH trade date 97.9% of the
time — the two are almost always simultaneously in the market; their *outcomes* simply don't move together.
Combined capital should therefore be provisioned assuming both strategies' worst-case losses are live risks at
any given time (a conservative simple-sum starting point: ≈$118,350), not on an assumption of non-overlapping
exposure. Full detail: `reports/PORTFOLIO_H_S_MONDAY_RTH_CORRELATION_ANALYSIS.md`.

## 3c. Replay Validation (2026-08-23) — two real bugs found and fixed in the deployed Pine Script

This project's own pipeline (RESEARCH_RULES.md §4) names **Replay Validation** as a distinct step — a bar-by-bar
replay of the exact *deployed* decision logic, testing implementation fidelity rather than signal content.
This had never been done for any strategy in this project before. Doing it for Monday-RTH found two real,
previously-undisclosed gaps between the documented design (above) and what the live Pine Script actually did:

1. **Fill timing**: the script did not set `process_orders_on_close=true`. Pine's default order-fill timing
   fills at the *next* bar's open, not the signal bar's own price — a **~10% mean-P&L shortfall** versus the
   documented design.
2. **A genuine correctness bug, far more serious**: the exit condition required an *exact* match at 15:59 ET.
   On **29 of 313 Mondays** (every US market holiday Monday — MLK Day, Presidents Day, Memorial Day,
   Juneteenth, Independence Day observed, Labor Day), CME halts MNQ trading roughly 13:00–18:00 ET, so no bar
   exists at exactly 15:59. The exit condition could never fire on those days — **a position entered at 9:30
   would remain open indefinitely**, since the Monday-only condition can never become true again once the
   calendar rolls to Tuesday. This directly threatened the zero-overnight-exposure design this strategy's own
   RESEARCH_RULES.md 0.23 compliance depends on, and would have blocked every subsequent Monday's entry too.

**Both are now fixed** in `monday_rth_effect_mnq.pine`: `process_orders_on_close=true` is set, and the exit
condition changed from an exact 15:59 match to `nyHour >= 16` (fires on the first available bar at or after
16:00 ET, robust to the holiday gap, behaviorally identical to the original intent on every normal Monday).

**The fix was verified, not just implemented — and it recovers real edge, not just risk**: on the full
corrected 309-trade sample (2020-2025, recovering all 29 previously-stuck trades), the fixed design performs
+22.601pt mean/trade, *slightly better* than the original 280-trade documented figure (+22.368pt) — within
noise, but confirming the fix is a genuine correctness improvement, not a tuning change. Full detail:
`reports/PHASE10_MONDAY_RTH_REPLAY_VALIDATION.md`.

**Not compile-tested in TradingView from this session.**

## 3d. Corrected PSR/DSR/CPCV re-validation (2026-08-23, same day) — the CURRENTLY AUTHORITATIVE figures

The full pass was re-run, same day, on the corrected 309-trade sample from §3c
(`reports/PHASE10_MONDAY_RTH_CORRECTED_FULL_VALIDATION.md`) — the well-motivated next step named in §3c,
completed rather than left open.

| Check | Original (280/306 trades) | **Corrected (309 trades) — CURRENT** |
|---|---|---|
| PSR (vs. benchmark 0) | 0.9970 | **0.9955** — still clears 0.95 |
| Thread-level DSR (same 7-look population) | 0.9378 | **0.9156** — a *wider*, not narrower, near-miss |
| CPCV: fraction of 28 paths with mean > 0 | 96.4% | **92.9%** |
| CPCV: fraction significant+material | 32.1% | 25.0% |
| PBO (stop-design) | 0.5429 | **not re-derived** — see scope note below |

**Honest, unsoftened result**: fixing the deployment-blocking correctness bug (§3c) did **not** rescue the
DSR/CPCV near-misses — every metric checked moved slightly weaker, despite the corrected sample's own higher
mean P&L (+22.601pt vs. +22.368pt). **CONFIRMED, not merely speculated** (`reports/
PHASE10_MONDAY_RTH_HOLIDAY_TRADE_CHARACTERIZATION.md`): the 29 recovered holiday-Monday trades carry a
materially lower mean (−4.888pt vs. +25.448pt for normal Mondays) and lower win rate (51.7% vs. 59.3%) — not,
as an earlier draft of this section mistakenly stated, a fatter tail (the holiday subset alone is actually
*less* skewed/fat-tailed than normal Mondays; that earlier figure was a misattributed full-sample statistic,
corrected in the cited report). Excluding the 29 holiday trades restores DSR to 0.9440 and CPCV to 96.4% —
both matching or exceeding the original pre-fix figures, directly confirming these trades as the specific
driver. **This does NOT license excluding holiday Mondays from the strategy** — the mean gap isn't itself
significant at n=29, and doing so post-hoc would be exactly the curve-fitting this project's own standards
exist to prevent; the strategy's own rules (§2) are unchanged, trading every Monday unconditionally.

**Scope note**: PBO (the V1-vs-V2-vs-V3 stop-design selection check) was **not** re-derived here — it needs
V2/V3's own trade logs rebuilt under this identical fill-timing/exit-condition fix, not yet done, named as a
separate future step rather than silently mixed with corrected V1 data. The published 0.5429 figure still
refers to the pre-fix construction.

**What this means, stated plainly**: this correction closes a real deployment-blocking risk (Finding 2 in
§3c) — that was never optional regardless of which way DSR moved — but it should not be read as also having
strengthened the strategy's own statistical case. Monday-RTH's honest evidentiary position, restated:
strongly-supportive PSR, directionally-stable-but-imperfect CPCV, and a genuine (now slightly wider)
thread-level DSR near-miss — the same kind of nuanced, not-a-clean-pass disclosure this project already applies
to H_S, unchanged in kind by this update, only refined in the specific numbers.

**⚠ This section's own figures are further superseded by §3e below (same day)** — a more precise exit-bar
refinement was found immediately after this pass; §3e's own figures are the currently authoritative ones.

## 3e. Precise exit-bar refinement (2026-08-23, same day) — a further, smaller correction, and an important
clarification about where the stuck-position bug actually came from

Continuing to verify this session's own work (starting on the PBO re-derivation named as the last open item)
surfaced two further things, both directly checked, not assumed — full detail:
`reports/PHASE10_MONDAY_RTH_PRECISE_EXIT_REFINEMENT.md`.

**Important clarification, not a walk-back**: the *original, already-validated Python V1 research*
(`scripts/monday_rth_strategy_backtest.py`) exits at `day_bars["close"].iloc[-1]` — the last AVAILABLE RTH bar
of the day, whatever bar that is — not an exact 15:59 lookup. **All 29 holiday-Monday dates were already
present in the original, already-published n=306 trade logs.** The stuck-position bug (§3c's own Finding 2)
was introduced specifically during the Python-to-Pine translation, not present in the underlying validated
research at all — the original PSR=0.9970/DSR=0.9378 figures were always computed on a correct, complete,
holiday-inclusive sample. §3c's own finding and fix both remain fully valid; only this framing is sharpened.

**A further, smaller bug in the initial fix itself**: `nyHour>=16` is FALSE at the 15:59 bar — it only fires
one bar later, at 16:00, a real ~1-minute-later exit on every NORMAL Monday (up to 1,073.5pt difference on one
volatile occasion, though median only +0.25pt). **Fixed further**: `isExitBar` now reads `(nyHour==15 and
nyMinute==59) or nyHour>=16` — exact match whenever it exists, robust fallback only on the 29 holiday gaps.

**Currently authoritative figures, superseding §3d's own `pine_fixed`-based numbers**:

| Check | Original (280/306, pre-fix) | pine_fixed (v1, §3d) | **pine_precise (v2, CURRENT)** |
|---|---|---|---|
| PSR (vs. benchmark 0) | 0.9970 | 0.9955 | **0.9946** |
| Thread-level DSR | 0.9378 | 0.9156 | **0.9071** |
| CPCV: fraction paths mean>0 | 96.4% | 92.9% | **92.9%** |
| Mean net pts/trade (n=309) | +22.368 (n=280) | +22.601 | **+22.529** |

Holiday-trade characterization re-derived on `pine_precise` too: excluding the 29 holiday trades restores DSR
to **0.9382** and PSR to **0.9965** — both essentially matching the original pre-fix figures exactly — and
CPCV's fraction-positive to an exact 96.4% match, confirming §3d's own core finding even more cleanly.

**What does not change**: the strategy's own rules (§2), the "does not license live holiday-Monday exclusion"
conclusion (§3d), and the entry-timing structural limitation (Pine's own bar-close-evaluated `strategy()`
framework cannot fill at a clock-triggered signal bar's own open — a genuine, disclosed, not-further-fixable
gap between Pine and the idealized research assumption) are all unchanged.

## 3f. PBO re-derivation, CLOSED (2026-08-23) — not needed, and here's why

`reports/PHASE10_MONDAY_RTH_PBO_REDERIVATION_CLOSURE.md`. The "PBO needs re-deriving on a fully fixed
V1/V2/V3" item, named since §3d, assumed V2/V3 might share the deployed Pine Script's own stuck-position bug.
**Directly checked, not assumed**: `scripts/monday_rth_strategy_backtest_v2.py` and `_v3.py` both use the
identical robust `day_bars["close"].iloc[-1]` exit (the same convention V1's own Python research always used,
§3e) — **all three Python backtests were always immune to the bug; only the Pine deployment ever had it.**
**No re-derivation is needed in the sense originally intended — PBO=0.5429 remains exactly as valid as it
always was.** A narrower, genuinely different question remains open (does the stop-design ranking survive
under Pine's own achievable, ~1-minute-later fill timing rather than the idealized Python-open-price fill,
applied uniformly to all three designs) — plausible it wouldn't change the ranking, but not checked; named as
a distinct, separately-scoped future task (would require porting V2/V3's own stop-check logic into the replay
engine), not performed here. **This closes every item from the original 4-point MNQ completion plan.**

## 4. Cost model

This project's own established LOW/MEDIUM/HIGH round-trip cost convention (0.5/1.0/2.0 MNQ points at
$2.00/point). Figures above use MEDIUM (1.0pt RT) as the primary net figure, this project's standard single
representative tier. Survives comfortably at every tier — cost was never the binding constraint for this
strategy (`reports/PHASE7_MONDAY_RTH_EFFECT_COST_VIABILITY.md`).

**Entry/exit-timing-specific slippage — analyzed (2026-08-23), no bid/ask data available so a disclosed proxy
was used**: `reports/PHASE10_MONDAY_RTH_OPEN_SLIPPAGE_ANALYSIS.md`. **Real, confirmed effect**: the 09:30 ET
entry bar's own intra-bar range runs ~2.24× an ordinary RTH bar's own mean range (25.79pt vs. 11.50pt); the
exit bar (~1.42×, 16.32pt). A volatility-proportional adjusted round-trip cost estimate (~1.83pt, derived from
these ratios) sits within the already-established HIGH tier and, stress-tested directly on the corrected
309-trade sample, leaves the strategy comfortably significant (mean +21.77pt/trade, p=0.0093) — even a further
stress test to 3.0pt RT (well beyond the proxy-implied level) still holds (p=0.0160). **Genuinely unresolved,
honestly disclosed**: this is a volatility-based proxy, not a direct bid/ask measurement — a live paper-trading
phase remains the way to observe realized entry/exit slippage directly, not yet performed.

## 5. Capital and position sizing

No price stop to size a stop-distance-based position against (the effective absence of a binding stop is a
tested, settled design choice, not an oversight — see §2). Sized instead against the worst historical single
trade across the full 2020-2025 sample (−583.50 pt = −$1,167.00/contract at MEDIUM cost, 2025-03-03 — note this
is worse than the previously-reported 2020-2024-only figure, since the holdout added a new worst trade).

| Capital | Risk per trade | Contracts at worst-trade sizing |
|---|---|---|
| $400 | 3% | 0.010 (not tradeable) |
| $2,000 | 3% | 0.051 (not tradeable) |
| $10,000 | 2% | 0.171 (not tradeable) |
| $30,000 | 2% | 0.514 (not tradeable) |
| $58,350 | 2% | 1.000 (minimum tradeable) |
| $75,000 | 2% | 1.286 (tradeable, some headroom) |

This is a Stage 2 output (capital was determined *after* the edge was validated, never used to decide whether
to test it — RESEARCH_RULES.md 0.14). **This strategy does not fit a $400 account at 1 contract** — the same
conclusion H_S reached, roughly the same order of magnitude of required capital (≈$58K here vs. H_S's ≈$60K),
not a reason either was rejected.

### 5a. Exploratory Stage 2 engineering (2026-08-23): VIX-conditioned position sizing — tested, NOT confirmed

Since this strategy has no meaningfully binding stop, position sizing is its only real risk-management lever
— a natural target for the MNQ track's own newly-validated VIX volatility forecast (Hypotheses XXXX/BBBBB,
`reports/PHASE5_HYPOTHESIS_XXXX_RESULTS.md`). A continuous VIX-scaled sizing scheme (reusing XXXX's own
frozen regression, no new parameter search) was tested against the identical, unchanged entry/exit/stop logic
above: a point-estimate improvement was seen (max drawdown ~12% smaller, total return ~12% larger, Sharpe
0.0641→0.0663), but a same-day paired significance test found **neither the mean-P&L nor the Sharpe
improvement statistically significant** (p=0.59 and p=0.85 respectively, 257 trades). **This section's own
frozen 1x sizing above remains the strategy's documented design — VIX-conditioned sizing is an unconfirmed,
plausible-but-unproven idea, not a validated enhancement.** Full detail:
`reports/PHASE6_MONDAY_RTH_VIX_SCALED_SIZING.md`.

### 5b. Follow-up (2026-08-28): joint VIX + overnight-range-conditioned sizing — also tested, also NOT
confirmed, despite a materially stronger underlying forecast

The MNQ track's own volatility-forecasting research advanced further after §5a was written: Hypothesis
NNNNNN (MNQ's own overnight/Globex session range predicts same-day forward RTH range) and Hypothesis
OOOOOO (a joint VIX+overnight-range model) together produced a materially stronger forecast than the
single-VIX model §5a used (joint dev R²=0.346, validation R²=0.360, vs. the single-VIX model's own
R²=0.167 — both predictors independently significant in every one of 5 years checked,
`reports/PHASE10_HYPOTHESIS_OOOOOO_YEAR_BREAKDOWN.md`). Re-ran the identical sizing-engineering exercise
using this stronger forecast in place of the weaker one. **Result: every point estimate improved further**
(Sharpe 0.0641→0.0840, total pts 1,482.83→2,060.45, max drawdown −1,179.44→−966.52), **but the paired
significance tests still do not clear this project's own α=0.05 bar** (mean-P&L improvement p=0.2792,
Sharpe improvement p=0.2808 — both closer to significance than the single-VIX attempt's own p=0.59/0.85,
but neither confirmed). **This is now the fourth VIX/volatility-conditioned sizing or stop-width
engineering attempt across Monday-RTH and H_S to find no statistically confirmed benefit**, spanning both
a weak and a strong version of the underlying forecast — per RESEARCH_RULES.md 0.21, this specific engineering
direction is reasonably deprioritized going forward absent a genuinely new construction idea. Full detail:
`reports/PHASE6_MONDAY_RTH_JOINT_VIX_OVERNIGHT_SIZING.md`.

## 6. Regime dependence

Performance is not concentrated in any single year — every year 2020 through 2025 shows a net-positive result
at the MEDIUM cost tier (see the year-by-year breakdown in
`../../reports/MONDAY_RTH_STRATEGY_2025_HOLDOUT_RESULTS.md` and `MONDAY_RTH_STRATEGY_BACKTEST_RESULTS.md`), and
the worst individual months (2020-11, 2021-01, 2022-03/06/07, 2025-03/12) are spread across different years and
market regimes rather than clustering in one crisis period.

## 6a. Audit finding (2026-08-14): thin-holiday-Monday trades, small but real impact

A full re-audit (owner-requested) found that **23 of the 306 trades (7.5%) fall on US market holidays that
land on a Monday** (MLK Day, Presidents Day, Memorial Day, Labor Day) — days when the NYSE/NASDAQ cash market
never opens, contradicting §1's own stated mechanism (a concentrated cash-equity-open information event).
These sessions are genuinely thinner (confirmed directly: MLK Day 2023 traded only 210 of a normal 390 RTH
1-minute bars, at roughly 8% of a normal day's volume). **Net impact is small and roughly neutral**: these 23
trades contribute +$41.00 combined (+20.50pt) against a +$15,387.59 total — about 0.27% of the strategy's
entire P&L, not a meaningful driver in either direction. **Neither the historical backtest nor the live Pine
Script has any holiday-awareness logic** — both trade these thin sessions identically, so this is a genuine,
ongoing characteristic of the deployed design, not merely a stale backtest artifact. Disclosed here rather than
silently left for a future user to discover; not fixed (adding a holiday filter would be a new, separately-
logged strategy variant per RESEARCH_RULES.md 0.19, and the historical impact does not currently justify spending
further effort on it).

## 6b. Operational Deployment Readiness (RESEARCH_RULES.md 0.14) — restored 2026-08-23, a genuine documentation gap
found and fixed

**This section previously existed** (added 2026-08-14, per RESEARCH_RULES.md's own v17.41 revision-log entry) but was
found, on direct verification while working on this file this session, to be **entirely absent from the
current file** — no trace of it anywhere, confirmed via a full-text search, not merely a missing heading.
Rather than assume the old entry's own summary was still accurate and skip re-writing it, this section is
rebuilt here, grounded in what has actually since been established (materially more evidence than existed at
the original 2026-08-14 pass, given this session's own Replay Validation and slippage-stress-test work).
RESEARCH_RULES.md 0.14's own named dimensions, addressed directly:

- **Execution consistency**: fully mechanical, no discretion — entry: unconditional long at the 09:30 ET
  Monday open; exit: unconditional close at the first bar at/after 16:00 ET. No confirmation filter, no
  judgment call, no conditional logic beyond the fixed clock triggers. **Directly tested, not merely assumed**:
  this session's own Replay Validation (§3c) found that consistency genuinely depends on correct implementation
  — a naive exact-time exit match silently failed on every US-market-holiday Monday — but once fixed and
  verified via a genuine bar-by-bar replay, the corrected design closes all 309 valid entries with zero stuck
  positions. **Favorable**, with the explicit caveat that implementation fidelity must be re-verified after any
  future code change, not assumed correct by inspection alone.
- **Reaction-time requirements**: minimal to none. Two fixed, calendar/clock-anchored trigger times per week
  (09:30 ET Monday entry, ≥16:00 ET exit) — no need to react to unpredictable real-time price action or make a
  fast-market decision. **Favorable.**
- **Operational complexity**: low. Single instrument, single unconditional signal, no stop-loss to monitor or
  adjust (the effective absence of a binding stop is itself a tested design choice, §2), no scaling or
  multi-leg structure. The one genuine operational subtlety — holiday-Monday exit robustness — is now
  explicitly documented and fixed (§3c), not a hidden trap for a future implementer. **Favorable.**
- **Repeatability**: high. An unconditional, rules-based signal requires no subjective judgment to execute
  identically every week, the opposite of a discretionary strategy — once correctly implemented, the corrected
  Pine Script can run unattended. **Favorable.**
- **Execution quality under realistic conditions**: directly addressed this session (§4,
  `reports/PHASE10_MONDAY_RTH_OPEN_SLIPPAGE_ANALYSIS.md`) — a real, quantified entry-bar-volatility effect
  (~2.24× an ordinary bar's own range) was found, stress-tested, and confirmed not to threaten net
  profitability even under a conservative cost assumption. **Favorable, and now materially more evidence-based
  than the original 2026-08-14 pass** (which had flagged this dimension as a genuinely open item — since
  substantively advanced, not merely re-asserted).
- **Capacity at larger size**: **first quantified estimate added 2026-08-27** (`reports/PHASE6_MONDAY_RTH_HS_
  CAPACITY_VALIDATION.md`), using real MNQ 1-minute exchange volume at this strategy's own actual entry (09:30
  ET Monday) and exit (last RTH bar) — a real-data-grounded estimate, not a live market-impact simulation or a
  sizing recommendation. At the median historical day, a conservative 5-10%-of-bar-volume ceiling implies
  roughly 316-632 contracts at entry, 219-438 at exit — far beyond 1 contract. On the worst observed day in the
  5-year sample (the true binding constraint, not the average), this collapses to roughly 8-16 contracts at
  entry and 4-9 at exit (§3b of the capacity report resolves exactly WHICH days these are, and the news is
  good: 30 of 30 worst-liquidity days checked are known CME early-close half-sessions — a small, 3.4%-of-days,
  fully calendar-predictable set, not a random or unpredictable risk; on the other ~96.6% of Mondays, capacity
  sits comfortably in the hundreds of contracts. This also converges with this strategy's own already-known
  holiday-Monday P&L finding, PHASE10_MONDAY_RTH_HOLIDAY_TRADE_CHARACTERIZATION.md/v17.306 — the identical
  dates are both the lower-performing and the lower-liquidity Mondays) — the exit bar is consistently the tighter bottleneck (thinner than the entry bar on
  every percentile checked). Still not a full capacity validation (no slippage simulation, no smarter-execution
  modeling, no capital/sizing recommendation, per RESEARCH_RULES.md 0.14) — but no longer purely "untested."
- **Never compile-tested in TradingView** (repeated from §3c/3d): the Python-based Replay Validation strongly
  substitutes for verifying decision LOGIC correctness, but does not substitute for confirming the Pine
  compiler accepts the current syntax or that live `process_orders_on_close` behavior genuinely matches the
  semantics this session's own Python replay assumed. A genuinely remaining gap, not resolved by any of the
  work above.

**Overall**: favorable on every dimension that has actually been checked (consistency, reaction-time,
complexity, repeatability, execution quality); capacity-at-size now has a first, real-data-grounded estimate
(above) rather than being purely untested, though it remains short of a full validation (no slippage
simulation); a live TradingView compile check is the one dimension still fully open.

## 7. Limitations — read this before deciding anything

- **The full PSR/DSR/PBO/CPCV pass (§3a) produced a mixed, honestly-disclosed result, not a clean pass.** PSR
  and CPCV directional-stability are strongly supportive; thread-level DSR (0.9378) and stop-variant PBO
  (0.5429) both fall short of the conventional 0.95/low-PBO bar. This is evidence of a real, material,
  directionally-stable effect — not proof of a clean, unambiguous statistical validation in the strictest sense
  this project's own DSR standard demands.
- **The underlying discovery chain's own individual steps have mixed evidentiary strength**: QQ (the 2024-only
  test of the raw pattern) itself missed significance at p=0.077; RR and UU's own results reused already-
  examined data and are not independent confirmations in isolation. The 2025 holdout confirms the *assembled
  strategy* as a whole, not each individual decomposition step.
- **No mechanism has been definitively proven** (§1) — the effect is traded on statistical merit, not a
  confirmed causal story.
- **Long-only, single strategy, single instrument.** No short variant, no portfolio-level interaction with
  other strategies (e.g. H_S) has been tested.
- **The 2025 one-shot holdout is now permanently spent** — no future re-test of this or any other candidate can
  ever use it again, per RESEARCH_RULES.md 0.8.
- **Never paper- or live-traded.** This is research validation, not a deployment track record.
- **Never compile-tested in TradingView** (§3c/§6b) — the Python replay verifies decision logic, not the actual
  Pine compiler or live `process_orders_on_close` behavior.
- **Capacity at position sizes beyond 1 contract has only a first, rule-of-thumb estimate** (§6b,
  `reports/PHASE6_MONDAY_RTH_HS_CAPACITY_VALIDATION.md`) — real historical volume at this strategy's own entry/
  exit bars, translated via a conservative 5-10%-of-bar-volume convention, not a live market-impact simulation.
  No specific contract count is recommended.
- PBO (V1-vs-V2-vs-V3 stop-design selection, 0.5429) is confirmed still valid — never affected by the
  Pine-deployment bug (§3f) — but does not account for Pine's own achievable fill timing vs. the idealized
  Python-open-price fill assumption; a narrower, distinct question named in §3f, not tested.

## 8. Files in this folder

- `STRATEGY_DETAILS.md` — this file.
- `monday_rth_effect_mnq.pine` — TradingView Pine Script implementation, 1-minute chart required (see the
  script's own header for a runtime timeframe-mismatch warning).
- `monthly_performance.csv` — full month-by-month P&L, 2020-01 through 2025-12 (72 months).

## 9. Where the underlying research lives

Discovery chain: `reports/PHASE5_HYPOTHESIS_PP_RESULTS.md` → `_QQ_` → `_RR_` → `_UU_`. Consolidated status:
`reports/MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`. Strategy design/backtests: `MONDAY_RTH_STRATEGY_
FROZEN_DESIGN.md` (V1) through `_V3.md` and their results. Cost viability:
`reports/PHASE7_MONDAY_RTH_EFFECT_COST_VIABILITY.md`. **2025 one-shot holdout**:
`reports/MONDAY_RTH_STRATEGY_2025_HOLDOUT_RESULTS.md` — read this one first for the single most important
recent update.
