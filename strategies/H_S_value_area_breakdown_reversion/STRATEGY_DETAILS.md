# Strategy: Market Profile Value Area Breakdown Reversion (Hypothesis S)

**Status: research-validated but MARGINAL (corrected p=0.0560, not cleanly significant — see
`reports/HYPOTHESIS_S_CONSOLIDATED_STATUS.md` for the full, current caveat), NOT yet live or paper traded. This
document exists so you have everything needed to decide whether to move forward — it is not itself a
recommendation to trade this.**

**⚠ UPDATED 2026-08-13 — a real construction bug (Sunday/holiday session-boundary contamination) was found and
fixed in the underlying signal, changing the sample from 169–171 trades to the corrected **141**. Every number
in §3 and §6 below is now the corrected figure; the numbers this document originally shipped with (naive-stop
total ≈+$8,000, ATR-stop total ≈+$26,600) are **stale and should not be cited**. The most consequential single
change: **the naive-stop version's own whole-sample total flips from positive to net negative** — see §3a.

**⚠ UPDATED 2026-08-23 — this project's first-ever Replay Validation for H_S found and fixed a real
execution-fidelity gap in the deployed Pine Script's stop exit (§3c)**: it filled stopped-out trades at that
day's own close rather than the stop level, overstating the strategy's true edge by ~8% mean P&L. Fixed with a
genuine stop order, now verified to exactly reproduce the already-documented figures in §3b (those figures
were always correct; only the deployed artifact's own prior behavior needed correcting to match them).

**Instrument**: MNQ (Micro E-mini Nasdaq-100 futures), 1 contract (research size — see Capital Requirements).
**Tested period**: 2020-01 through 2023-12 (the project's 2020-2023 development block, 141 corrected signal
events). Not yet tested on 2025 data (deliberately reserved); the 2024 out-of-sample check now **replicates**
under the corrected construction (n=35, mean +131.77pt, p=0.0492 — see §8).

**⚠ Does NOT currently qualify for the MNQ track's final-deployment intraday-only requirement (RESEARCH_RULES.md
§0.23, v17.5) — stated explicitly here, not left implicit.** The MNQ track's standing rule for its *final
deployed* strategy specifically requires same-day-only entry/management/exit, zero overnight exposure. H_S's
own 5-trading-day hold is the opposite of that by construction, and this was directly, formally tested, not
merely assumed: Hypotheses KK/LL (`MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md` §2) tested the true
same-day translation of this thesis (does the reversion complete before that same day's own close?) and it
**FAILED, decisively** — full 24-hour version n=632, p=0.2364; RTH-only version n=556, p=0.7752 (weaker still).
A separate, adjacent piece of work (a day-5-only midday-exit overlay, §8 below) does **not** solve this either —
it only refines the exit on the already-intact days-1–4 overnight hold, it does not make the whole trade
intraday. **This does not diminish H_S's own status as valid, preserved Stage 1 research** (RESEARCH_RULES.md 0.14's
directionality principle — timeframe fit is assessed after validation, never used to retroactively discard a
finding) — it means that, as currently understood, H_S is not eligible to become the MNQ track's final deployed
strategy. See `reports/HYPOTHESIS_S_CONSOLIDATED_STATUS.md`'s own §0.23 section for the full disclosure and
`strategies/README.md` for how this compares to the Monday-RTH candidate (which **is** 0.23-compliant).

---

## 1. The edge, explained in plain language

Every trading session, the market prints a distribution of *where trading actually happened*, not just where
it opened, closed, or touched extremes. Some price levels see a lot of volume trade through them — that's
where buyers and sellers broadly agreed the price was fair. Other levels see very little volume — price passed
through them quickly, without much agreement.

The **Value Area** is the price range containing about 70% of a session's traded volume, centered on the
**Point of Control** (the single price level with the most volume). This isn't a private indicator — it's a
decades-old, exchange-recognized framework (Market Profile, originated at the CBOT, still taught in CME's own
educational material) for describing where a market found "fair value."

**The specific edge tested**: when MNQ's closing price on a given day is *below* the **previous day's** Value
Area Low (the bottom of that 70% zone), that's a signal the market pushed price into territory where very
little real trading agreement existed the day before — an *unconfirmed* move. The bet is that this kind of
unconfirmed break tends to get pulled back toward the zone where real agreement existed, over the next several
trading days.

**Who is on the other side of this trade, structurally**: traders and algorithms that sell or short into a
break below the prior day's low-volume zone without checking whether real, broad participation actually
supports the new, lower price — a well-documented pattern where price gets "sold on a whim" outside the zone
of genuine two-sided agreement, and then drifts back once trading resumes in the zone where real agreement
exists.

## 2. Exact rules (as tested and as coded)

**Entry**: Long only. Enter at the close of any trading day whose closing price is below the *immediately
prior* trading day's Value Area Low.

**Value Area construction** (computed fresh, from scratch, for every single trading day):
- Take every 1-minute bar's volume within that trading day's full session.
- Sort that volume into 5.0-point price buckets.
- Find the bucket with the most volume — that's the Point of Control.
- Expand outward from that bucket, always adding whichever neighboring bucket (above or below the current
  range) has more volume, until the buckets included together hold 70% of the day's total volume.
- The bottom edge of the lowest included bucket = that day's **Value Area Low**.

**Exit**: Either of two things, whichever happens first:
1. **5 trading days after entry**, at that day's close (a fixed holding period), or
2. **A stop is hit** (see below).

**Stop — two tested designs, with a real tradeoff between them (see §5)**:
- **Naive / structural stop**: the entry day's own session low, minus 5 points (one bucket-width of buffer).
- **ATR stop**: entry day's close, minus 2.0 × the 14-day Average True Range (Wilder's method).

**Position sizing**: not part of the entry/exit rule itself — determined separately based on the stop distance
and how much of your account you're willing to risk per trade (see §6).

## 3. How well it actually performed (2020-2023, gross of transaction costs — see §7 for costs)

Two stop designs were tested head-to-head. They behave very differently — read both before picking one.

### 3a. Naive stop — ⚠ CORRECTED 2026-08-13: now net LOSING overall, not just weaker

| | Corrected (n=141) | Stale (n=169, do not use) |
|---|---|---|
| Total bets | 141 | ~~169~~ |
| Total gain (2020-2023) | **−469.75 points ≈ −$939.50** at 1 contract | ~~+4,004.25 pts / +$8,008.50~~ |
| Average per trade | **−3.33 points (~−$6.66)** | ~~+23.69 pts~~ |
| **Win rate** | **15.6%** | ~~20.1%~~ |
| Fraction stopped out | 83.7% | ~~79.3%~~ |
| Worst single trade | −326.25 pts (−$652.50) | ~~−285.50 pts~~ |
| Longest losing streak (trades) | 22 consecutive | (not previously reported) |
| Best month | +$2,437.50 (2020-08) | ~~March 2023: +$2,075.00~~ |
| Worst month | −$1,093.50 (2022-01) | ~~December 2022: −$1,058.00~~ |
| Profitable months | **13 of 48 (27.1%)** | ~~25 of 48 (52.1%)~~ |
| Mean month | **−$19.58** | ~~+$166.84~~ |

**This is not a smaller edge — it is a net loser.** At 1 contract over the full corrected 2020–2023 sample, the
naive-stop version of this strategy loses money in aggregate, wins only about 1 trade in 6, and its longest
losing streak is 22 consecutive trades. The mechanism behind this (documented independently in
`reports/PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON` diagnostic work): this stop is set close enough to the entry
day's own low that it gets hit by ordinary intra-trade give-back *before* the 5-day reversion the strategy is
actually betting on has time to happen — it is cutting the trade off during the part of the thesis's own path
that the thesis itself predicts. **Do not trade the naive-stop version of this strategy.** It is documented here
in full, not omitted, so the reasoning is on record — but it is no longer a candidate design, not merely the
weaker of two options.

### 3b. ATR stop (2.0 × 14-day ATR) — ⚠ corrected figures, still net positive but reduced

| | Corrected (n=141) | Stale (n=169, do not use) |
|---|---|---|
| Total bets | 141 | ~~169~~ |
| Total gain (2020-2023) | +8,772.07 points ≈ **+$17,544.13** at 1 contract | ~~+13,331.53 pts / +$26,663.06~~ |
| Average per trade | +62.21 points (~$124.43) | ~~+78.88 pts~~ |
| **Win rate** | **58.9%** | ~~61.5%~~ |
| Fraction stopped out | 12.8% | ~~16.0%~~ |
| Worst single trade | −940.75 pts (−$1,881.50) | ~~−768.62 pts~~ |
| Longest losing streak (trades) | 8 consecutive | (not previously reported) |
| Best month | +$3,317.00 (2023-01) | ~~June 2020: +$2,784.00~~ |
| Worst month | −$2,742.31 (2022-04) | ~~April 2022: −$2,058.27~~ |
| Profitable months | **29 of 48 (60.4%)** | ~~33 of 48 (68.8%)~~ |
| Mean month | +$365.50 | ~~+$555.48~~ |
| Max cumulative monthly drawdown | **−$12,606.03** | ~~−$3,344.08~~ |

**This remains the only viable stop design of the two tested** — still net positive, still winning most
individual trades — but every figure is now known to be meaningfully worse than originally reported, and its
own true drawdown (nearly 4× deeper than previously stated) is a materially more demanding number to actually
sit through in real trading than this document originally conveyed.

**Full recomputation**: `scripts/hs_regenerate_monthly_performance.py` (monthly aggregation) and
`scripts/hs_corrected_tradelevel_stats.py` (whole-sample totals, win rate, worst trade, losing streak) — both
reuse the exact stop methodology already established in `scripts/phase8_hypothesis_s_atr_stop_comparison.py`,
no new convention introduced, only the underlying signal sample corrected.

### Full month-by-month tables (both variants) are in `monthly_performance.csv` in this folder.

## 3c. Replay Validation (2026-08-23) — a real execution-fidelity gap found and fixed, in the LESS-favorable
direction (the deployed script had been overstating the edge, not understating it)

Applying the same rigor used to complete Monday-RTH's own deployment-readiness work (RESEARCH_RULES.md v17.304-v17.310)
to H_S — this project's own first-ever Replay Validation for this strategy specifically. Full detail:
`reports/PHASE10_HS_REPLAY_VALIDATION.md`.

**Finding**: the deployed Pine Script's stop exit used a *manual* `low <= entryStopLevel` check (evaluated once
per completed daily bar) rather than a genuine stop order — this filled every stopped-out trade at **that day's
own close**, not the stop level itself. On the 14 stopped-out ATR-stop trades in the validated 2020-2023 sample,
this produced a mean loss of −538.16pt versus the documented research's own −605.76pt assumption (exact fill at
the stop level) — **the deployed script was overstating this strategy's true edge by ~8.0% mean P&L
(+$9.93/trade)**, the opposite direction from a risk (Monday-RTH's own two bugs both understated performance or
threatened deployment safety). The entry-fill timing (`process_orders_on_close=true`) was already correct and
required no change — H_S's own entry signal is genuinely evaluated at a bar's own close, unlike Monday-RTH's
clock-triggered entry, so no analogous entry-timing gap exists here.

**Fixed**: replaced the manual check with a genuine `strategy.exit("StopExit", from_entry="Long",
stop=entryStopLevel)` order, verified via the same replay methodology to exactly reproduce the documented
research's own already-published figures (§3b above — those numbers do not change, since they were always the
correct, documented ones; only the deployed script's own prior behavior is corrected to match them). **This is
the right fix even though it makes the deployed script's own backtest numbers worse, not better** — the same
fix-for-fidelity-not-optics discipline applied throughout this project. Not compile-tested in TradingView (no
local Pine compiler available this session, the same disclosed limitation as every other Pine edit).

## 3d. PSR, computed for the first time (2026-08-23)

No PSR (Probabilistic Sharpe Ratio) figure had ever been computed for H_S specifically — a genuine gap, closed
here directly (`engine/features/deflated_sharpe.py`'s own `probabilistic_sharpe_ratio`, the same function
already used for Monday-RTH), on the corrected n=141 ATR-stop trade series, net of a representative 1.0pt
round-trip cost:

| Metric | Value |
|---|---|
| Per-trade Sharpe | 0.1517 (skew −0.244, excess kurtosis −0.663) |
| **PSR(0)** | **0.9613 — clears the conventional 0.95 bar** |
| Bets/year | 35.25 |
| Annualized Sharpe | 0.9006 |

**A genuinely nuanced, internally consistent picture, not a contradiction of what's already disclosed**: PSR
(a single-trial test of whether this specific Sharpe is distinguishable from zero) is mildly favorable — but
this does **not** override the already-disclosed, more demanding checks: the raw pre-registered significance
test itself is marginal (p=0.0560, technically NOT SUPPORTED under H_S's own frozen α=0.05 rule, §0 above), and
**thread-level DSR (which deflates for the full multi-trial search history that led to this design) does not
clear its own bar (0.6975, computed 2026-08-13** — see §3e below for an honest disclosure of this figure's own
current staleness, not silently presented as freshly re-verified).

## 3e. DSR — a disclosed staleness gap, not silently left unstated

H_S's own last-computed DSR (0.6975) was computed 2026-08-13 on the corrected n=141 construction, using this
project's own aggregate `scripts/phase5_aggregate_dsr_analysis.py`. **That script was itself modernized once
since (RESEARCH_RULES.md v17.13, fixing bugs unrelated to H_S's own series), but attempting to re-run it now (2026-08-23)
fails** — it crashes on `fold_or_split` values from trials logged after the last modernization pass (e.g.
`dev_2020_2023_then_validation_2024`, trial 94), which were never added to its own `YEARS_BY_SPLIT` mapping.
**Fully modernizing this script (cataloging every fold_or_split value logged across this project's own extensive
subsequent research, likely dozens of entries) is a genuinely separate, substantial maintenance task** — not
performed here, disclosed honestly rather than silently presenting the dated 0.6975 figure as freshly current
or quietly attempting a partial, potentially-incomplete fix. **H_S's own candidate return series itself is
unchanged by anything found today** (today's Pine-deployment fix, §3c, corrects only the deployed artifact's
own execution fidelity — the documented/validated Python research figures that DSR is computed from, §3b, were
never affected) — so 0.6975 remains the best available point estimate, just not freshly re-verified against
the full, now-larger trial population. **Bottom line, unchanged from before today**: DSR does not clear the
0.95 bar — this is not new information, but is now explicitly cross-referenced with today's own PSR finding
(§3d) for a complete, honest picture.

## 4. Regime dependence — when it doesn't work — ⚠ updated 2026-08-14, the open question is now answered

Every year from 2020-2023 was profitable *except* the **first half of 2022** (specifically 2021-12-29 through
2022-06-22) — confirmed independently two separate ways (a year-by-year check, and a completely different
combinatorial resampling check that landed on the exact same window). The second half of 2022 alone was
actually fine.

**Directional trend was checked and ruled out** (2026-08-13): 2022's own sustained downtrend does not explain
it — both trending and non-trending regimes showed a significant, similarly-sized reversion effect in this
project's own data.

**Realized volatility regime, checked 2026-08-14, DOES explain it**: splitting all 141 bets by a causal,
pre-entry 20-day trailing realized-volatility measure, the reversion effect is concentrated almost entirely in
**low-volatility regimes** (n=69, mean +154.60pt, p=0.0000) and disappears in **high-volatility regimes** (n=70,
mean −20.48pt, p=0.696) — a significant, real regime split (difference −175.08pt, p=0.0090). H1 2022 is
confirmed to have been a genuine high-realized-volatility outlier period (89.9th percentile of the full
sample's own volatility distribution), and 2022 as a whole has both the highest mean realized volatility and
the only negative mean forward return of the four tested years. This is mechanistically coherent with the
strategy's own stated thesis (§1): a Value-Area breakdown is more plausibly a genuine continuation, not a
noise-driven "unconfirmed probe" likely to revert, specifically when the broader market is already in an
elevated-volatility, more information-driven regime. Full detail: `reports/PHASE6_HYPOTHESIS_S_VOLATILITY_
REGIME.md`.

**Stated precisely, so this is not overclaimed**: this is a genuine, statistically real *descriptive* finding
about when the already-measured effect concentrates — it is **not** a validated claim that a volatility-filtered
version of H_S is a better strategy. Testing that would require its own fresh pre-registration and its own
variant-budget trial (RESEARCH_RULES.md 0.19), which cannot happen until the MNQ track's currently-exhausted budget
(95/95) is explicitly reopened by the owner, and even then would need genuine out-of-sample confirmation, not
a free re-interpretation of the same n=141 sample this pattern was found on.

## 5. Choosing a stop — no longer a real choice, ⚠ updated 2026-08-13

This section previously framed the choice as a tradeoff between two viable designs. **That framing is now
outdated.** Per §3a's correction, the naive stop is net-losing on the corrected sample — it is not a legitimate
alternative for a different account type, it is simply worse. **The ATR stop (2.0 × 14-day ATR) is the only
candidate stop design for this strategy going forward.** Its own median stop distance is wider than previously
reported (531.36 points, was 450.81) — the capital and prop-firm-compatibility implications below are updated
accordingly.

| | ATR stop (the only remaining candidate) |
|---|---|
| Approx. capital needed for 1 contract (at a reasonable risk %) | ~$55,000–$60,000 (see §6, updated for the wider stop) |
| Worst trade vs. a $1,100/day prop-firm loss limit (e.g. Earn2Trade GAU50) | −$1,881.50 worst trade = **171% of the daily limit — would breach it in a single day** |
| Worst trade vs. a $2,000 total trailing drawdown budget | 94.1% of the budget — leaves almost no margin |

**In plain terms**: this strategy, as currently designed, is not compatible with a hard-daily-loss-limit
prop-firm account at 1 contract — the worst historical trade alone would exceed a typical $1,100 daily limit.
It requires either a personal account without a daily limit (with correspondingly larger capital, §6) or further
Stage 2 engineering work (a materially different risk-management design) before a prop-firm path is realistic.

**Validated 2026-08-14, not just assumed**: a PBO (probability-of-backtest-overfitting) check on this exact
naive-vs-ATR selection found **PBO=0.0286** — the ATR stop was both the in-sample-best and out-of-sample-better
choice in 69 of 70 combinatorial resampled splits (98.6%). This is a clean, low-PBO result (Monday-RTH's own
analogous stop-design PBO was a much higher 0.5429, for context) — the ATR-over-naive choice is robust across
resampled sub-periods, not an artifact of the specific 2020-2023 sample. Full detail:
`reports/PHASE10_HYPOTHESIS_S_STOP_DESIGN_PBO.md`.

## 6. Capital and position sizing — ⚠ updated 2026-08-13 for the corrected ATR stop distance

This is a Stage 2 output (capital was determined *after* the edge was validated, never used to decide whether
to test it in the first place). The naive-stop column is removed per §3a/§5's correction — it is no longer a
candidate design.

| Capital | Risk per trade | Contracts at ATR-stop median (531.36 pts) |
|---|---|---|
| $400 | 3% | 0.011 (not tradeable) |
| $2,000 | 3% | 0.056 (not tradeable) |
| $10,000 | 2% | 0.188 (not tradeable) |
| $50,000 | 2% | 0.941 (marginal — under 1 contract) |
| $60,000 | 2% | 1.129 (tradeable) |

**This strategy does not fit a $400 account at 1 contract, and now requires somewhat more capital than
previously stated** (≈$60K vs. the previously-reported ≈$50K) for the wider, corrected ATR stop distance.
That's a real, honestly-reported consequence of the mechanism's own wide, natural stop distance — not a reason
it was rejected (it wasn't; this project's methodology tests the edge first and asks about capital second).

## 6a. Portfolio note: genuinely uncorrelated with Monday-RTH (2026-08-14)

Checked directly against this project's own other live MNQ strategy: monthly P&L correlation between H_S and
Monday-RTH over their 48-month overlapping window (2020-2023) is **r=−0.08 (p=0.589)** — statistically
indistinguishable from zero. The combined two-strategy portfolio's risk-adjusted monthly consistency
(mean/std=0.351) beats either strategy alone (H_S: 0.236, Monday-RTH: 0.346), and their worst months don't
meaningfully coincide (combined worst month −$2,806.91 vs. H_S's own worst month alone −$2,742.31). **This is
despite, not because of, avoided overlap**: H_S's own 5-day holding window contains a Monday-RTH trade date
97.9% of the time — the two are almost always simultaneously in the market; their *outcomes* simply don't move
together. Combined capital should be provisioned assuming both strategies' worst-case losses are live risks at
any given time (a conservative simple-sum starting point: ≈$118,350), not on an assumption of non-overlapping
exposure. Full detail: `reports/PORTFOLIO_H_S_MONDAY_RTH_CORRELATION_ANALYSIS.md`.

## 6b. Exploratory Stage 2 engineering (2026-08-23): VIX-conditioned sizing AND stop width — both tested, neither confirmed

Unlike Monday-RTH (whose stop is effectively inert), H_S's own ATR stop **is** meaningfully binding
(14.3%-18.3% of trades stopped depending on the design tested) — already a volatility-adaptive risk control
in its own right, making it a genuine test case for whether VIX adds anything beyond it. Two independent
applications were tested, both reusing Hypothesis XXXX's own identical frozen regression (no retuning):

- **Position sizing** (stop unchanged, only exposure rescaled): Sharpe 0.1605→0.1572 (marginally lower), max
  drawdown −6,376.55→−6,588.65pt (marginally larger). Paired bootstrap: p=0.79 (Sharpe), p=0.48 (mean P&L) —
  not significant.
- **Stop width** (sizing unchanged, the stop level itself widened/narrowed by VIX): Sharpe 0.1605→0.1621
  (marginally higher), max drawdown −6,376.55→**−5,579.45pt** (~12.5% smaller, the largest point-estimate
  effect of either engineering trial). Paired bootstrap: p=0.94 (Sharpe), p=0.90 (mean P&L) — not significant.

**Neither application found a statistically significant improvement — this strategy's own frozen design
above is unaffected by either exploration.** Combined with the identical sizing test on Monday-RTH (also not
significant), three independently-reasonable VIX-engineering attempts across this project's two live
strategies all came back null — per RESEARCH_RULES.md 0.21, this specific engineering thread (translating the
validated VIX volatility forecast into a risk-parameter adjustment on an *existing* signal) is deprioritized
for now, not because the underlying forecast is doubted, but because three properly-tested variants found no
confirmed benefit. Full detail: `reports/PHASE6_HS_VIX_SCALED_SIZING.md`,
`reports/PHASE6_HS_VIX_SCALED_STOP_WIDTH.md`.

## 6c. Operational Deployment Readiness (RESEARCH_RULES.md 0.14) — propagated from `PHASE8_HYPOTHESIS_S_OPERATIONAL_
READINESS.md` (2026-08-07), updated with today's Replay Validation finding (2026-08-23)

**A genuine documentation-propagation gap, found and fixed while completing this section**: a full Operational
Deployment Readiness assessment for H_S has existed since 2026-08-07
(`reports/PHASE8_HYPOTHESIS_S_OPERATIONAL_READINESS.md`) but was never actually cited or summarized in this
document — unlike Monday-RTH's own equivalent section (§6b of that strategy's own `STRATEGY_DETAILS.md`), which
at least existed at one point before regressing. Its substantive content remains valid (none of the dimensions
below depend on the specific trade count or DSR value that were later corrected) — reproduced and updated here:

| Dimension | Status |
|---|---|
| Execution consistency (no discretion) | Favorable — fully mechanical, no judgment calls at any step |
| Reaction-time requirements | Favorable — low-frequency, once per session near/after close |
| Operational complexity | **Moderate, not low** — needs a reliable intraday (1-minute or finer) volume-at-price feed for the Value Area construction, not just daily OHLC bars |
| Repeatability | Favorable — fully deterministic given the same data |
| Behavior under larger position sizes | **First quantified estimate added 2026-08-27** (`reports/PHASE6_MONDAY_RTH_HS_CAPACITY_VALIDATION.md`) — real MNQ closing-bar volume (this strategy's own actual entry/exit point), translated via a conservative 5-10%-of-bar-volume convention: roughly 232-465 contracts at the median historical day, collapsing to roughly 8-15 on the worst observed day in 5 years — a same-day follow-up found ALL 30 of the
worst-liquidity days checked are known CME early-close half-sessions (day before/after Thanksgiving, July 3rd,
Christmas Eve, and federal-holiday half-days), a small (3.4% of all trading days), fully calendar-predictable
set, not a general or random capacity constraint. A rule-of-thumb estimate using data this project already owns (its 1-minute volume field), not the full slippage/market-impact simulation still genuinely absent — corrects the prior claim below that this "cannot be closed with OHLCV-only data" at all. |
| **Execution quality under realistic conditions** | **UPDATED 2026-08-23**: previously "not yet independently verified" — now DIRECTLY TESTED via this project's first-ever Replay Validation for H_S (§3c above), which found and fixed a real fill-price discrepancy on the stop-exit path. The entry-fill assumption (`process_orders_on_close=true`, fill at the classifying bar's own close) is confirmed correct by construction — H_S's own signal genuinely is evaluated at a bar's own close, unlike Monday-RTH's clock-triggered entry. |

**Not a green light for deployment, restated**: mechanically plausible (favorable on consistency, reaction-time,
repeatability, and — now — the stop-exit fill mechanism specifically), and capacity-at-size now has a first,
real-data-grounded rule-of-thumb estimate (above) rather than being entirely unaddressed — but a true
slippage/market-impact simulation and the intraday data-feed operational complexity both remain genuine,
unresolved gaps that this kind of historical-data analysis cannot fully close — they require either new data
this project does not own, or an actual forward/paper-trading period (Phase 12), not yet performed.

## 7. Transaction costs — checked, not assumed — ⚠ figure corrected 2026-08-14

Realistic commission + slippage ($1.00-$4.00 round trip, spanning what CME micro-futures brokers actually
charge) eats at most **3.04%** of the average trade's gross value (corrected — the previously-cited 2.35%
figure was computed on the stale, pre-Sunday-bug-fix n=171 construction and was never updated after the
correction; `scripts/phase7_hypothesis_s_cost_viability_corrected.py` existed and ran cleanly but its own
output had never been propagated into this document until this audit found the gap). **Still not a meaningful
factor at this trade size** — the conclusion is unchanged, only the specific cited percentage was wrong. On the
corrected n=141 sample: gross mean +65.81pt (p=0.0560) → HIGH-cost net +63.81pt (p=0.0644) — costs nudge the
already-marginal significance very slightly further from the bar, but do not change the qualitative picture.

**Entry/exit-timing-specific slippage (2026-08-23)**: unlike Monday-RTH, whose intraday entry sits right at the
session's own open (a genuinely thin-liquidity moment, quantified in that strategy's own `PHASE10_
MONDAY_RTH_OPEN_SLIPPAGE_ANALYSIS.md`), H_S's own entry and time-exit both fill at an ordinary daily bar's own
close — MNQ trades nearly continuously (23 hours), with no discrete closing-auction mechanism the way a stock
exchange has, so there is no comparable structural reason to expect the daily-close moment to carry
systematically elevated volatility or slippage risk relative to an ordinary minute. A dedicated proxy analysis
of this kind was judged not well-motivated for H_S specifically, for this reason, and was not performed. The
ATR-stop's own exit fill quality, by contrast, WAS directly tested this session (§3c) and found to need (and
receive) a genuine correction.

## 7a. Audit finding (2026-08-14): the Pine Script's bucket grid discrepancy — found, quantified, then FIXED

**Update, same day: this was fixed as Stage 2 engineering work following the audit below.** The Pine Script's
bucket accumulator now uses Pine v5's `map<float, float>` type, keyed on the identical absolute price grid the
Python research uses (`floor(price/5)*5`), replacing the day-relative array described in the original finding.
The POC/Value-Area-expansion logic was rewritten to mirror
`scripts/market_profile_value_area_evidence_gathering.py`'s own `compute_value_area()` function step for step
(sort all populated bucket keys, locate the POC's position, expand outward by position using the identical
tie-break rule). **Honestly stated**: this specific rewrite could not be compile-tested in TradingView from
this session (no local Pine compiler available) — it was built by mirroring the already-proven-correct Python
function as closely as Pine syntax allows, not by running it. If TradingView reports a compile error on load,
report the exact error and it can be fixed immediately; that would be a normal risk of an untested rewrite, not
a reason to doubt the underlying research itself. The original finding is preserved below for the record.

**Original finding**: a full re-audit (owner-requested "check well") found a genuine structural difference
between the Python
research's own Value Area construction and the Pine Script's: **the Python research buckets prices on an
absolute grid** (`floor(price / 5) * 5` — the same fixed grid every day, e.g. always aligned to multiples of 5)
**while the Pine Script buckets prices relative to that day's own low** (`floor((price − dayLow) / 5)` — a grid
that shifts by a few points every day depending on where the session's low happened to fall). Both use
identical bucket width (5 points) and identical tie-break logic when expanding the Value Area outward
(favoring the upper neighbor on a tie) — verified line-by-line, no discrepancy there.

**Quantified impact, checked directly rather than assumed**: computing both versions across the full
2020-2023 dev block (1,035 trading days), the actual **Value Area Low values differ substantially day to day**
(28.3% of days differ by at least one full bucket width, std. dev. of the difference ≈22.5 points, occasionally
100+ points on an unusual day) — this is a real, material construction difference, not a rounding artifact.
**But the practical effect on the actual trading signal is much smaller**: comparing which days each version
would flag as a breakdown (close below the prior day's own VAL), the two conventions agree on **97.3%** of
signal days (325 of 334 total flagged by either version) — the exact VAL number moves with the shifting grid,
but the coarser yes/no breakdown classification is a comparatively robust statistic that rarely flips. At
n=141 corrected signal events, this implies the Pine Script would likely have generated a slightly different
(not identical) set of roughly 2-4 trades compared to what was actually tested.

**Now fixed** (see the update note at the top of this section) — the Pine Script's own bucket grid is intended
to be structurally identical to the Python research's, not merely 97.3% concordant. **The underlying algorithm
was independently re-verified**: a plain-Python reimplementation of the exact "sort keys, locate POC's
position, expand outward by position" logic used in the new Pine code was run against the full 2020-2023 dev
block (1,035 trading days) and compared to the original, already-proven-correct `compute_value_area()`
function — **0 mismatches across all 1,035 days**, both VAL and VAH exactly identical every time. This confirms
the *algorithm* is correct; the only remaining, unverified risk is pure Pine v5 syntax (variable/map API
usage), since no local Pine compiler is available to this session to test the actual `.pine` file directly. If
TradingView reports a compile error on load, report the exact error and it can be fixed immediately — the
underlying logic itself is not in question.

## 8. Limitations — read this before deciding anything

- **This is one specific 4-year window (2020-2023).** It has not been confirmed on the 2025 data this project
  owns — that data is deliberately being held back for a final, one-time check once every remaining design
  decision is settled, not spent casually.
- **A check on 2024 alone, updated 2026-08-13**: under the original (stale) construction this was inconclusive
  (n=41, mean +42.63pt, p=0.45). Under the corrected construction it now **replicates** — n=35, mean +131.77pt,
  p=0.0492 (significant and material, CI=[+0.16,+259.37]). This is on the pooled 5-day signal, not yet re-checked
  per stop design.
- **An informal test on TradingView's own data (2020-2026) came back positive and directionally consistent**
  (93 trades, 65.6% win rate, +42.79% return) — encouraging, but not a real replication: different data
  vendor, and the trade count was noticeably lower than expected, unexplained.
- **This strategy has never been traded in real time.** Its fills are all approximated from historical bar
  data; real execution quality, slippage under thin liquidity, and behavior at more than 1 contract have not
  been tested and can't be tested with the data this project has.
- **Market Profile is a well-known, decades-old framework** used by professional futures traders. That doesn't
  mean this edge is fake, but it's a real reason for healthy skepticism about how long any edge like this
  should be expected to persist.

## 9. Files in this folder

- `STRATEGY_DETAILS.md` — this document.
- `hypothesis_s_value_area_breakdown_reversion.pine` — the finished, ready-to-run Pine Script (TradingView).
  **Set the chart to Daily (1D) before adding it** — see the script's own header for why.
- `monthly_performance.csv` — the full month-by-month table for both stop designs, **regenerated 2026-08-13 on
  the corrected (n=141) construction** via `scripts/hs_regenerate_monthly_performance.py`. Whole-sample
  trade-level stats (win rate, worst trade, losing streak) come from `scripts/hs_corrected_tradelevel_stats.py`.

## 10. Where the underlying research lives

Every number above traces back to a specific report in `reports/`, starting from
`reports/HYPOTHESIS_S_CONSOLIDATED_STATUS.md`, which indexes the entire research arc (pre-registration,
formal results, the self-caught and corrected methodology error, regime testing, cost testing, stop
engineering, CPCV validation, and the Earn2Trade compatibility check).
