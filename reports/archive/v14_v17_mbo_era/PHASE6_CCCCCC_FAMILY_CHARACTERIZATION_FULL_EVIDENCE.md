**⚠ SUPERSEDED IN PART, 2026-08-27, and again 2026-08-29**: see `reports/PHASE10_FFFFFF_REPLAY_VALIDATION_
AND_OVERNIGHT_GAP_CORRECTION.md` — 96.7% of the H_CCCCCC/DDDDDD/EEEEEE/FFFFFF unconditioned signal's own
reported edge comes from overnight-gap "touches" not realistically tradable, a finding this document's own
sections did not test for. **A second, later correction — `reports/PHASE10_GGGGGG_FAMILY_OVERNIGHT_GAP_
CORRECTION.md` — found the identical contamination in H_GGGGGG (59-61% gap-driven, its own genuinely
intraday subset a clean null) and H_IIIIII (96-98% gap-driven, essentially a filter for gaps rather than
large intraday moves), and a genuinely new finding in H_HHHHHH's own intraday-only subset (a small but real,
materiality-clearing residual, dev p=0.003/validation p=0.027 — the motivation for Hypothesis RRRRRR).**
Section 9's own execution-realism finding for HHHHHH/IIIIII stands as a separate, additional issue.

# Phase 6 — H_CCCCCC-Family Candidate Decision Characterization: Full Evidence (Sections 1-18)

**Status:** Budget-free (RESEARCH_RULES.md 0.14/0.20). NOT a new hypothesis test. NOT logged against the MNQ variant
budget (164/175 used, unaffected). No frozen hypothesis is modified, re-tested, or reopened by this document —
every number below is a *descriptive characterization* of the already-closed, already-validated H_DDDDDD,
H_EEEEEE, H_FFFFFF, H_HHHHHH, H_IIIIII results (and their own raw-edge precursors H_CCCCCC, H_GGGGGG),
computed from an exact, verified reconstruction of each hypothesis's own frozen signal population, stop, and
hold logic — never a re-derivation, a tune, or a threshold chosen to maximize P&L. Per the owner's own explicit
22-section specification. This document covers Sections 1-18 (the full quantitative evidence); the companion
document `PHASE6_CCCCCC_FAMILY_DECISION_RECOMMENDATION.md` covers Sections 19-22 (practical experience,
scorecard, rules-adherence, and the final plain-English recommendation) and should be read as the primary,
decision-facing deliverable — this document is its supporting evidence base.

**Methodology note, disclosed up front**: the reconstruction (`scripts/characterize_decision_common.py`) was
independently verified to reproduce every one of the 7 already-published hypotheses' own exact dev+validation
trade counts and pooled means byte-for-byte (DDDDDD n=1191/mean+31.03pt, EEEEEE n=1193/+30.74pt, FFFFFF
n=1198/+30.52pt, HHHHHH n=815/+47.43pt, IIIIII n=406/+88.22pt matching the CPCV report's own +88.2198pt
exactly, plus the two raw signals CCCCCC n=1243 and GGGGGG n=839 matching their own RESULTS.md figures exactly)
before any of the 22 sections below were computed — this was not assumed, it was checked directly against
each hypothesis's own dev-window/validation-window-separate construction (never a single continuous rebuild,
which would silently create extra touches at the window boundary that the original, already-validated trade
population never had).

All 5 executed candidates share the identical **stop/hold/execution scaffold** — an ATR(20)-multiple stop and
a fixed-minute time exit reused from `scripts/prior_day_high_low_reversion_evidence_gathering.py`'s own touch
construction — varying only which touch population is traded and how wide/long the stop/hold is:

| Candidate | Signal population | Stop | Hold | Stop-hit rate (already published) |
|---|---|---|---|---|
| H_DDDDDD | H_CCCCCC's unconditioned touches | 1.5×ATR(20) | 30 min | 0.0% |
| H_EEEEEE | H_CCCCCC's unconditioned touches | 0.5×ATR(20) | 30 min | 2.6% dev / 0.9% valid |
| H_FFFFFF | H_CCCCCC's unconditioned touches | 0.5×ATR(20) | 10 min | 0.2% dev / 0.5% valid |
| H_HHHHHH | H_GGGGGG's confirmed touches (overshoot>0) | 0.5×ATR(20) | 10 min | 0.0% |
| H_IIIIII | dev-frozen top-tercile-overshoot touches | 0.5×ATR(20) | 10 min | 0.0% |

---

## Section 1 — Opportunity Frequency (2020-01-02 → 2024-12-31, 1,291 RTH trading days)

| Metric | DDDDDD | EEEEEE | FFFFFF | HHHHHH | IIIIII |
|---|---|---|---|---|---|
| Total trades | 1,191 | 1,193 | 1,198 | 815 | 406 |
| Trades/day: mean/median/std/max | 0.923/1/0.461/2 | 0.924/1/0.463/2 | 0.928/1/0.468/2 | 0.631/1/0.537/2 | 0.314/0/0.469/2 |
| % days ≥1 trade | 85.2% | 85.2% | 85.2% | 60.3% | 31.2% |
| % days ≥2 trades | 7.0% | 7.2% | 7.6% | 2.8% | 0.2% |
| Longest no-trade streak | 21 days | 21 days | 21 days | 22 days | 22 days |
| Avg no-trade streak | 1.31 days | 1.31 days | 1.31 days | 1.67 days | 3.15 days |
| Trades/week: mean/median | 4.62/5 | 4.62/5 | 4.64/5 | 3.16/3 | 1.57/1.5 |
| Trades/month: mean/median | 19.85/20 | 19.88/20 | 19.97/20 | 13.58/13 | 6.77/7 |
| Long (resistance) : Short (support) | 659:532 | 659:534 | 661:537 | 463:352 | 247:159 |
| Same-day 2nd-signal frequency | 91 of 1,100 active days (8.3%) | 93/1,100 (8.5%) | 98/1,100 (8.9%) | 36/779 (4.6%) | 3/403 (0.7%) |
| Both resistance+support same day | as above | as above | as above | as above | as above |
| Avg gap between same-day trades | 163.5 min | 160.2 min | 152.9 min | 155.0 min | 102.3 min |
| Max trades in one day | 2 | 2 | 2 | 2 | 2 |

**Reading**: DDDDDD/EEEEEE/FFFFFF fire on 85.2% of all trading days (essentially indistinguishable from each
other in frequency, since they share the identical touch population — only stop/hold differ). HHHHHH cuts
this to 60.3% of days (the confirmation filter removes roughly 30% of unconditioned touches). IIIIII cuts it
further, to just 31.2% of days — meaning on more than two-thirds of all trading days, IIIIII gives no signal
at all, and its longest observed dry spell is 22 trading days (a full calendar month with no trade).

## Section 2 — Daily / Weekly / Monthly P&L (GROSS points — net handled separately in Section 8)

| Metric | DDDDDD | EEEEEE | FFFFFF | HHHHHH | IIIIII |
|---|---|---|---|---|---|
| Daily mean/median | +28.63/+7.75 | +28.41/+7.75 | +28.32/+7.00 | +29.94/+0.00 | +27.74/+0.00 |
| Daily std | 81.66 | 81.67 | 69.72 | 66.54 | 64.52 |
| Daily best/worst | +406.50/−279.75 | +406.50/−278.38 | +636.50/−172.50 | +636.50/−172.50 | +636.50/−81.75 |
| % days profitable/losing/flat | 54.5/30.6/14.9 | 54.5/30.7/14.9 | 56.2/28.9/14.9 | 44.9/15.3/39.8 | 27.3/3.9/68.9 |
| Avg win-day / avg loss-day | +77.53/−44.61 | +77.50/−44.98 | +64.57/−27.47 | +74.83/−24.10 | +105.16/−23.96 |
| Longest winning/losing day-streak | 10/5 | 10/5 | 9/5 | 7/3 | 3/2 |
| Weekly mean/median | +141.07/+123.13 | +139.97/+120.50 | +139.57/+122.88 | +147.53/+125.38 | +136.71/+110.63 |
| Weekly worst | −396.00 | −277.49 | −212.25 | −230.75 | −71.75 |
| % weeks profitable/losing/flat | 80.2/16.8/3.1 | 80.2/16.8/3.1 | 85.1/11.5/3.4 | 87.0/8.8/4.2 | 80.5/6.5/13.0 |
| Longest winning/losing week-streak | 19/3 | 20/3 | 33/3 | 33/3 | 19/1 |
| Monthly mean/median | +616.01/+627.38 | +611.21/+615.01 | +609.44/+545.00 | +644.22/+606.88 | +596.95/+586.63 |
| Monthly best/worst | +1197.75/−134.00 | +1197.75/−134.99 | +1588.75/−60.50 | +1514.50/−60.50 | +1501.75/−10.00 |
| Profitable/losing months (of 60) | 58/2 (96.7%) | 58/2 (96.7%) | 59/1 (98.3%) | 59/1 (98.3%) | 59/1 (98.3%) |
| Longest losing-month streak | 1 | 1 | 1 | 1 | 1 |
| Best/worst 3-month rolling window | +2,961/+678 | +2,894/+634 | +3,179/+1,048 | +3,068/+1,003 | +3,049/+753 |

**Reading**: every candidate's worst 3-month rolling window is still strongly positive (+634pt to +1,048pt) —
no candidate has ever had a genuinely bad calendar quarter across 2020-2024. IIIIII's own daily "flat" rate
(68.9%) directly reflects its low trade frequency — most days simply have no signal.

## Section 3 — Equity Curve and Drawdown

| Metric | DDDDDD | EEEEEE | FFFFFF | HHHHHH | IIIIII |
|---|---|---|---|---|---|
| Final cumulative gross P&L | +36,960.75pt ($73,921.50) | +36,672.69pt ($73,345.38) | +36,566.38pt ($73,132.76) | +38,653.25pt ($77,306.50) | +35,817.25pt ($71,634.50) |
| **Max drawdown (trade-resolution)** | **712.50pt ($1,425.00)** | **717.74pt ($1,435.47)** | **391.50pt ($783.00)** | **291.00pt ($582.00)** | **85.75pt ($171.50)** |
| # distinct DD episodes | 205 | 207 | 227 | 157 | 47 |
| Avg/median DD depth | 76.12/50.50pt | 77.89/51.00pt | 42.00/25.75pt | 30.25/18.25pt | 25.54/18.25pt |
| Longest recovery (closed episodes) | 38 days | 41 days | 40 days | 40 days | 31 days |
| % days below prior equity high | 53.0% | 53.4% | 47.6% | 33.4% | **15.1%** |
| Worst intra-year DD | 2022: 712.50pt | 2022: 717.74pt | 2022: 391.50pt | 2022: 291.00pt | 2020: 85.75pt |

**The single worst episode for every candidate occurred in the same real-world event window (April-May
2022)**, except IIIIII, whose own worst episode was instead a July 2020 one — IIIIII's own signal population
is thin/selective enough that it wasn't even exposed to April 2022's own worst days. The 712-718pt drawdowns
in DDDDDD/EEEEEE both stem from that identical real market period.

Full top-10-drawdown tables, worst-intra-month breakdowns, and per-candidate detail: see the raw computation
log `reports/_characterization_raw_output.txt` (Section 3), preserved for audit.

## Section 4 — Risk / Reward

| Metric | DDDDDD | EEEEEE | FFFFFF | HHHHHH | IIIIII |
|---|---|---|---|---|---|
| Win rate | 63.1% | 63.0% | 64.0% | 73.0% | 86.9% |
| Avg win (median) | +74.36 (+50.88) | +74.32 (+50.88) | +62.30 (+38.25) | +73.48 (+48.75) | +104.93 (+86.50) |
| Avg loss (median) | −43.29 (−32.62) | −43.67 (−32.75) | −26.27 (−20.00) | −23.36 (−16.00) | −23.50 (−17.12) |
| Largest win / loss | +406.50/−279.75 | +406.50/−221.17 | +636.50/−172.50 | +636.50/−172.50 | +636.50/−81.75 |
| Profit factor | 2.949 | 2.908 | 4.260 | 8.627 | 30.304 |
| Payoff ratio | 1.718 | 1.702 | 2.372 | 3.146 | 4.464 |
| Expectancy/trade | +31.03pt | +30.74pt | +30.52pt | +47.43pt | +88.22pt |
| Std dev of returns | 84.83 | 84.63 | 72.23 | 78.71 | 89.03 |
| Downside deviation | 35.76 | 35.26 | 21.70 | 17.06 | 11.20 |
| Max consecutive wins/losses | 11/6 | 10/6 | 10/5 | 19/5 | 26/2 |

**Note this is GROSS and, for HHHHHH/IIIIII, THEORETICAL (touch-price-entry) expectancy — see Section 9 for
the critical execution-realism correction that changes these two candidates' own real-world figures
substantially.**

## Section 5 — Capital / Position-Sizing View (descriptive scaling table only — NOT a sizing recommendation)

$ figures at $2/point/contract, gross:

| Contracts | DDDDDD avg mo. | EEEEEE avg mo. | FFFFFF avg mo. | HHHHHH avg mo.* | IIIIII avg mo.* | DDDDDD max DD | EEEEEE max DD | FFFFFF max DD | HHHHHH max DD* | IIIIII max DD* |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | $1,232 | $1,222 | $1,219 | $1,288 | $1,194 | $1,425 | $1,435 | $783 | $582 | $172 |
| 2 | $2,464 | $2,445 | $2,438 | $2,577 | $2,388 | $2,850 | $2,871 | $1,566 | $1,164 | $343 |
| 5 | $6,160 | $6,112 | $6,094 | $6,442 | $5,970 | $7,125 | $7,177 | $3,915 | $2,910 | $858 |
| 10 | $12,320 | $12,224 | $12,189 | $12,884 | $11,939 | $14,250 | $14,355 | $7,830 | $5,820 | $1,715 |

*HHHHHH/IIIIII figures above are the **theoretical** (touch-price-entry) view — per Section 9, their
realistically-achievable figures are dramatically different (near breakeven), so these two columns should
**not** be read as achievable capital-scaling numbers without that correction in mind.

## Section 6 — Trade Duration / Scalping Character

| Metric | DDDDDD (30m cap) | EEEEEE (30m cap) | FFFFFF (10m cap) | HHHHHH (10m cap) | IIIIII (10m cap) |
|---|---|---|---|---|---|
| Holding minutes: mean/median/min/max | 30.00/30/30/30 | 29.75/30/0/30 | 9.98/10/0/10 | 10.00/10/10/10 | 10.00/10/10/10 |
| Time-to-MFE (mean/median) | 14.64/14 | 14.60/14 | 4.76/4 | 4.75/4 | 4.70/4 |
| Time-to-MAE (mean/median) | 14.00/13 | 13.90/13 | 4.65/4 | 4.66/4 | 4.73/5 |
| % of eventual profit by minute 1 | 47.2% | 47.1% | 56.8% | **78.3%** | **97.7%** |
| % of eventual profit by minute 5 | 53.3% | 53.4% | 74.4% | 87.5% | 98.2% |
| % of eventual profit by minute 10 | 56.3% | 56.5% | 100% (cap) | 100% (cap) | 100% (cap) |

**Critical, load-bearing finding restated from the stop-hit-rate table above and confirmed here by the
explicit min=max=10 holding-minutes stat**: HHHHHH and IIIIII's own ATR stop **never binds — 0.0% stop-hit
rate, every single trade runs the full 10-minute clock.** This means their exit is purely time-based, not
risk-based — the ATR stop currently included in their construction is, empirically, inert insurance against a
tail event that has not yet occurred in this 5-year sample, not an active part of how these designs actually
realize their edge. DDDDDD (0% stop-hit) shares this property at the 30-minute horizon.

For winning trades, HHHHHH/IIIIII's profit is captured almost entirely within the **first single minute**
(78.3%/97.7%) — directly consistent with, and explained by, Section 9's finding that these two candidates'
own signal population is, by construction, selected on a large price move that has *already happened* within
the triggering bar.

## Section 7 — MAE / MFE (points, aligned direction; negative MAE = adverse excursion)

| Metric | DDDDDD | EEEEEE | FFFFFF | HHHHHH | IIIIII |
|---|---|---|---|---|---|
| MAE mean | −8.32 | −7.62 | +7.75 | +23.42 | +59.93 |
| MAE p25/p50/p75/p90/p95/p99 | −41/−14/+8/+73/+126/+223 | −41/−14/+8/+73/+126/+223 | −22/−5/+14/+85/+127/+243 | −12/+3/+44/+109/+157/+258 | +9/+44/+94/+157/+212/+304 |
| MFE mean | +69.49 | +69.39 | +52.99 | +71.25 | +115.88 |
| MFE p25/p50/p75/p90/p95/p99 | +18/+46/+95/+164/+219/+346 | +18/+46/+94/+164/+219/+346 | +10/+30/+68/+137/+193/+326 | +19/+45/+94/+165/+219/+346 | +53/+92/+150/+220/+280/+419 |
| corr(MAE, trade_return) | +0.898 | +0.900 | +0.940 | +0.948 | +0.949 |
| corr(MFE, trade_return) | +0.859 | +0.861 | +0.925 | +0.930 | +0.928 |

**A striking pattern**: for FFFFFF/HHHHHH/IIIIII, MAE's own *mean* is positive — i.e., on average these
trades are never even underwater relative to entry, consistent with the 0% (or near-0%) stop-hit rate and the
already-in-motion nature of the signal. The very high MAE/MFE-to-outcome correlation (0.86-0.95 across all
five) confirms the outcome of each of these trades is heavily determined within the first few minutes, not a
slow multi-stage process — matching Section 6's front-loading finding.

Full year-by-year and long/short MAE/MFE breakdowns: see raw log Section 7.

## Section 8 — Cost / Economic Viability (per-trade, 1 contract, $2/point)

| Cost tier | DDDDDD net | EEEEEE net | FFFFFF net | HHHHHH net (theoretical) | IIIIII net (theoretical) |
|---|---|---|---|---|---|
| GROSS | +31.03pt | +30.74pt | +30.52pt | +47.43pt | +88.22pt |
| LOW (0.5pt) | +30.53pt (1.6% consumed) | +30.24pt (1.6%) | +30.02pt (1.6%) | +46.93pt (1.1%) | +87.72pt (0.6%) |
| MEDIUM (1.0pt) | +30.03pt (3.2%) | +29.74pt (3.3%) | +29.52pt (3.3%) | +46.43pt (2.1%) | +87.22pt (1.1%) |
| HIGH (2.0pt) | +29.03pt (6.4%) | +28.74pt (6.5%) | +28.52pt (6.6%) | +45.43pt (4.2%) | +86.22pt (2.3%) |
| STRESS (3.0pt) | +28.03pt (9.7%) | +27.74pt (9.8%) | +27.52pt (9.8%) | +44.43pt (6.3%) | +85.22pt (3.4%) |
| Breakeven cost/trade | 31.03pt | 30.74pt | 30.52pt | 47.43pt | 88.22pt |

**Every candidate's GROSS edge dwarfs realistic transaction costs by an order of magnitude** — even at the
STRESS 3.0pt round-trip tier (6× this project's own LOW-tier convention), no candidate loses more than ~10% of
its gross edge. Cost is not the binding constraint for any of these five designs. (HHHHHH/IIIIII's own
theoretical figures here are superseded by Section 9's realism correction — see below.)

## Section 9 — Entry Execution Realism (the single most consequential finding of this characterization)

**Unconditioned family (DDDDDD/EEEEEE/FFFFFF)**: entry is assumed to fill at the exact level price
(`touch_price`) via a resting stop order. This is realistic — a resting order fills at the instant price
first crosses the level, **regardless of what the market does for the remainder of that same 1-minute bar**.
No confirmation is required to *decide* whether to take the trade — the trade is taken the moment the level
is touched, full stop. The overshoot distribution across the raw touch population (mean +30.08pt, 32.5% of
touches actually show overshoot≤0, i.e. no same-bar continuation at all) is reported only as descriptive
color on how much the market can move within one bar — it does **not** invalidate the unconditioned family's
own fill assumption.

**Confirmed/filtered family (HHHHHH, IIIIII): a fundamentally different, and much less realistic,
assumption.** Both candidates' own signal is defined by `overshoot > 0` (HHHHHH) or `overshoot` in the top
tercile (IIIIII) — **and `overshoot` is only knowable once the triggering bar closes.** This means the
*decision* to take a HHHHHH or IIIIII trade at all cannot be made until after the market has already moved the
full overshoot amount past the level. Their own frozen construction nonetheless computes P&L as if entry
happened at the original, pre-move `touch_price` — a price that, for a signal you can only identify in
hindsight of that same bar, was never realistically obtainable.

**Corrected comparison (theoretical touch_price entry vs. the realistically-obtainable confirmation-bar-close
entry, everything else — stop, hold, signal population — held byte-for-byte identical)**:

| Candidate | Theoretical mean/trade | Theoretical win rate | Realistic mean/trade | Realistic win rate | Edge given up by the confirmation delay |
|---|---|---|---|---|---|
| H_HHHHHH | +47.43pt | 73.0% | **−0.56pt** | **53.4%** | 47.99pt/trade (101.2% of the theoretical edge) |
| H_IIIIII | +88.22pt | 86.9% | **−1.97pt** | **52.5%** | 90.19pt/trade (102.2% of the theoretical edge) |

**In plain terms: essentially the ENTIRE apparent edge of both HHHHHH and IIIIII is a mechanical artifact of
assuming a fill at a price that, by the very definition of the filter that selects these trades, is only
identifiable after the market has already moved past it.** Once entry is modeled at the earliest price a real
trader could actually act on (the confirmation bar's own close), both candidates' mean edge collapses to
essentially zero-to-slightly-negative, and win rate collapses from a spectacular 73-87% to a coin-flip
50.6% ballpark (53.4%/52.5%) — the market simply mean-reverts, on average, exactly the same distance that the
selective filter required it to have already moved.

**This does not falsify H_HHHHHH's or H_IIIIII's own frozen, pre-registered result** (their own decision rule,
tested exactly as specified, correctly found the touch-price-entry construction statistically significant on
its own terms — RESEARCH_RULES.md 0.7/0.20 governs that as a closed, valid Discovery/Validation result). What it
**does** mean is that neither candidate, as currently specified, describes an execution design that a real
account could actually trade to realize the reported edge. Converting the underlying "confirmed touch"/"large
overshoot" concept into something realistically tradable (e.g., a genuinely fresh, independently pre-registered
hypothesis entering at the confirmation bar's own close or the following bar's open, tested on its own merits)
is a legitimate, distinct future research candidate — explicitly **not** performed here, per the owner's own
rule against spending further budget or altering a frozen hypothesis in this pass.

## Section 10 — Signal Frequency vs. Edge Strength

| Series | n | Trades/day | Trades/month | Win rate | Expectancy/trade | Expectancy/month | Max DD |
|---|---|---|---|---|---|---|---|
| CCCCCC (raw, unconditioned) | 1,243 | 0.963 | 20.2 | 63.0% | +30.30pt | +627.6pt | 712.5pt |
| GGGGGG (raw, confirmed) | 839 | 0.650 | 13.6 | 69.2% | +45.31pt | +633.6pt | 532.3pt |
| DDDDDD (executed) | 1,191 | 0.923 | 19.4 | 63.1% | +31.03pt | +616.0pt | 712.5pt |
| EEEEEE (executed) | 1,193 | 0.924 | 19.4 | 63.0% | +30.74pt | +611.2pt | 717.7pt |
| FFFFFF (executed) | 1,198 | 0.928 | 19.5 | 64.0% | +30.52pt | +609.4pt | 391.5pt |
| HHHHHH (executed, theoretical) | 815 | 0.631 | 13.3 | 73.0% | +47.43pt | +644.2pt | 291.0pt |
| IIIIII (executed, theoretical) | 406 | 0.314 | 6.6 | 86.9% | +88.22pt | +597.0pt | 85.8pt |

**Directly answering the owner's own specific question**: comparing HHHHHH's and IIIIII's own THEORETICAL
monthly expectancy, they are within 8% of each other (+644.2pt vs +597.0pt/month) despite IIIIII's own
per-trade edge being nearly double — because IIIIII trades half as often. **But per Section 9, neither
candidate's theoretical monthly expectancy is realistically achievable at all** — so this specific
frequency-vs-edge tradeoff, while numerically real on paper, describes a comparison between two designs that
are both currently non-viable as specified, not a genuine choice between two deployable strategies. The
frequency-vs-edge tradeoff that *does* matter for a real decision is DDDDDD/EEEEEE (30-min hold, wider effective
DD) vs. FFFFFF (10-min hold, same frequency and edge, dramatically tighter DD) — see the Recommendation
document.

## Section 11 — Long vs. Short (no side removed — reported as-is)

| Candidate | Side | n | Mean | Win rate | PF | Max DD |
|---|---|---|---|---|---|---|
| DDDDDD | Long | 659 | +29.31pt | 64.6% | 2.95 | 533.75pt |
| DDDDDD | Short | 532 | +33.17pt | 61.3% | 2.94 | 326.50pt |
| DDDDDD | Combined | 1,191 | +31.03pt | 63.1% | 2.95 | 712.50pt |
| EEEEEE | Long | 659 | +29.01pt | 64.5% | 2.91 | 538.99pt |
| EEEEEE | Short | 534 | +32.88pt | 61.2% | 2.90 | 299.74pt |
| EEEEEE | Combined | 1,193 | +30.74pt | 63.0% | 2.91 | 717.74pt |
| **FFFFFF** | **Long** | **661** | **+28.44pt** | **65.4%** | **4.24** | **248.25pt** |
| **FFFFFF** | **Short** | **537** | **+33.08pt** | **62.4%** | **4.28** | **219.50pt** |
| **FFFFFF** | **Combined** | **1,198** | **+30.52pt** | **64.0%** | **4.26** | **391.50pt** |
| HHHHHH | Long | 463 | +43.12pt | 73.4% | 8.36 | 124.25pt |
| HHHHHH | Short | 352 | +53.09pt | 72.4% | 8.93 | 212.25pt |
| HHHHHH | Combined | 815 | +47.43pt | 73.0% | 8.63 | 291.00pt |
| IIIIII | Long | 247 | +75.88pt | 84.6% | 22.79 | 81.75pt |
| IIIIII | Short | 159 | +107.39pt | 90.6% | 48.14 | 69.00pt |
| IIIIII | Combined | 406 | +88.22pt | 86.9% | 30.30 | 85.75pt |

**Both sides are profitable, on their own, for every single candidate — no side is a drag on the other.** The
short side is consistently the somewhat stronger of the two across all five candidates, most pronounced for
IIIIII (+107.39pt short vs +75.88pt long) — a real, disclosed asymmetry, not evidence to drop either side.

## Section 12 — Time-of-Day (descriptive only — no filter proposed)

Every candidate shows the same qualitative pattern: **the opening-bar signal (9:30 ET) carries the strongest
mean edge by a wide margin**, decaying toward roughly flat (occasionally weakly negative) later in the
morning, with a modest recovery in the early-to-mid-afternoon. No candidate has any trades in the literal last
30 minutes of the session (their own 10/30-minute hold windows, combined with signal timing, mean no touch
ever occurs late enough for its own hold window to still be open past 15:30 ET in this sample).

| Candidate | Open-bar (9:30) mean | 0-30m mean | 30-60m mean | 60-120m mean | Late day (>240m) mean |
|---|---|---|---|---|---|
| DDDDDD | +65.85 (n=562) | +2.47 (n=270) | −9.26 (n=90) | +1.16 (n=109) | −3.23 (n=80) |
| EEEEEE | +65.18 (n=562) | +2.38 (n=270) | −5.33 (n=91) | +1.33 (n=109) | −6.32 (n=81) |
| FFFFFF | +62.86 (n=562) | +2.15 (n=275) | +2.66 (n=91) | +4.86 (n=109) | −7.43 (n=81) |
| HHHHHH | +75.60 (n=481) | +4.91 (n=149) | +6.94 (n=43) | +8.18 (n=53) | +4.62 (n=41) |
| IIIIII | +90.08 (n=395) | +38.44 (n=4) | +6.88 (n=4) | −14.75 (n=1) | +30.25 (n=1) |

## Section 13 — Day-of-Week / Calendar (descriptive only — no filter proposed)

Every calendar month (Jan-Dec) and every weekday (Mon-Fri) is positive-mean for every one of the five
candidates — no month or weekday shows a negative average, for any candidate. Wednesday is the consistently
weakest weekday across all five (still positive), Tuesday/Thursday the consistently strongest. Full 12-month
and 5-weekday breakdowns for every candidate: raw log Section 13.

## Section 14 — Volatility Regime (VIX terciles, reusing H_XXXX/H_TTTTT's own established relationship —
descriptive only, not a new hypothesis, not a filter)

VIX tercile cutpoints (full 2020-2024 sample): LOW ≤16.99, MEDIUM 17.01-22.71, HIGH ≥22.72.

| Candidate | LOW mean / win rate | MEDIUM mean / win rate | HIGH mean / win rate |
|---|---|---|---|
| DDDDDD | +27.13pt / 60.9% | +28.94pt / 65.5% | +36.46pt / 62.4% |
| EEEEEE | +26.90pt / 60.9% | +28.39pt / 65.5% | +36.33pt / 62.1% |
| FFFFFF | +28.33pt / 65.9% | +24.67pt / 63.6% | +38.13pt / 62.4% |
| HHHHHH | +43.16pt / 73.1% | +40.75pt / 74.1% | +57.63pt / 71.5% |
| IIIIII | +83.40pt / 88.0% | +72.82pt / 84.6% | +106.70pt / 87.6% |

**Every candidate is strongest, not weakest, in the HIGH-VIX tercile** — consistent with a breakout/
continuation mechanism benefiting from genuine volatility rather than being hurt by it. Trade frequency also
rises modestly with VIX regime (e.g., FFFFFF: 0.866→0.944→0.981 trades/day, LOW→HIGH).

## Section 15 — Year-by-Year Stability (2020-2024)

| Candidate | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| DDDDDD mean/win/PF/maxDD | +33.70/65.0%/3.52/216.5 | +24.65/64.2%/2.91/400.8 | +34.40/62.1%/2.43/712.5 | +22.95/62.9%/2.82/221.5 | +40.90/61.5%/3.56/265.5 |
| EEEEEE mean/win/PF/maxDD | +32.88/64.6%/3.39/189.7 | +25.22/64.2%/3.04/400.8 | +34.37/62.0%/2.44/717.7 | +22.31/62.9%/2.69/222.5 | +40.22/61.5%/3.42/354.7 |
| **FFFFFF mean/win/PF/maxDD** | +36.93/64.3%/6.54/193.0 | +25.08/63.8%/3.68/237.5 | +29.03/59.5%/3.10/391.5 | +21.23/65.6%/3.62/179.8 | +42.78/67.8%/6.26/169.9 |
| HHHHHH mean/win/PF/maxDD | +53.57/73.2%/14.78/118.8 | +41.50/73.8%/7.88/230.8 | +48.14/69.5%/5.86/291.0 | +34.23/74.7%/7.35/126.0 | +60.47/74.2%/12.12/71.8 |
| IIIIII mean/win/PF/maxDD | +89.75/87.2%/43.64/85.8 | +74.53/86.0%/35.37/39.5 | +97.88/84.9%/21.57/81.8 | +64.14/86.3%/20.02/63.0 | +114.51/90.7%/44.10/71.8 |

**Every candidate is mean-positive, win-rate-positive, and PF>1 in every single one of the 5 years — zero
losing years for any candidate.** 2023 is the consistently weakest year across all five (still strongly
profitable); 2024 (the genuinely blind validation year for every hypothesis) is among the strongest for four
of the five.

## Section 16 — Month-by-Month Stability (nothing hidden)

| Candidate | Profitable months | Best month | Worst month | Longest losing-month streak | Top-3-month P&L concentration |
|---|---|---|---|---|---|
| DDDDDD | 58/60 (96.7%) | 2022-06 (+1,197.75) | 2023-04 (−134.00) | 1 | 9.4% |
| EEEEEE | 58/60 (96.7%) | 2022-06 (+1,197.75) | 2023-04 (−134.99) | 1 | 9.5% |
| FFFFFF | 59/60 (98.3%) | 2020-03 (+1,588.75) | 2020-01 (−60.50) | 1 | 11.3% |
| HHHHHH | 59/60 (98.3%) | 2020-03 (+1,514.50) | 2020-01 (−60.50) | 1 | 10.0% |
| IIIIII | 59/60 (98.3%) | 2020-03 (+1,501.75) | 2020-01 (−10.00) | 1 | 9.9% |

**No candidate has ever had two losing months in a row across the full 60-month sample, and no candidate's
own top 3 months contribute more than 11.3% of its total positive P&L** — the income stream is broadly
distributed across time, not carried by a handful of outlier months.

## Section 17 — Robustness

Already-completed formal CPCV/leave-one-month-out diagnostics (cited, not re-run — RESEARCH_RULES.md 0.7/0.20):
- `reports/PHASE10_HYPOTHESIS_FFFFFF_CPCV_ROBUSTNESS.md`
- `reports/PHASE10_HYPOTHESIS_HHHHHH_CPCV_ROBUSTNESS.md`
- `reports/PHASE10_HYPOTHESIS_IIIIII_CPCV_ROBUSTNESS.md` (100%/100% combinatorial stability even on the
  disclosed thin n=75 validation subset, via both 4-group CPCV and leave-one-month-out)

This pass fills the same gap for DDDDDD/EEEEEE/raw CCCCCC/raw GGGGGG (no formal CPCV had been run for these)
via the identical leave-one-calendar-month-out sign-stability convention:

| Series | Leave-one-month-out (60 months) | Full-sample mean |
|---|---|---|
| DDDDDD | 60/60 exclusions stay mean>0 (100.0%) | +31.033pt |
| EEEEEE | 60/60 exclusions stay mean>0 (100.0%) | +30.740pt |
| CCCCCC (raw) | 60/60 exclusions stay mean>0 (100.0%) | +30.296pt |
| GGGGGG (raw) | 60/60 exclusions stay mean>0 (100.0%) | +45.314pt |

Month-by-month sign stability (fraction of the 60 calendar months with mean trade_return>0): DDDDDD/EEEEEE
96.7%, FFFFFF/HHHHHH/IIIIII 98.3% — matching Section 16's profitable-month counts exactly (a mean>0 month and
a net-positive month are the same event here). Long/short sign stability: both sides positive for every
candidate (Section 11). Year-by-year sign stability: every candidate positive in all 5 years (Section 15).

**Every one of the 5 executed candidates is robust by every check this project's own methodology has applied**
— none of this characterization pass's findings turn on a fragile, single-period, or single-subsample result.

## Section 18 — Correlation / Redundancy

**Daily gross P&L correlation matrix**:

| | DDDDDD | EEEEEE | FFFFFF | HHHHHH | IIIIII |
|---|---|---|---|---|---|
| DDDDDD | 1.000 | 0.990 | 0.827 | 0.801 | 0.765 |
| EEEEEE | 0.990 | 1.000 | 0.834 | 0.800 | 0.766 |
| FFFFFF | 0.827 | 0.834 | 1.000 | 0.961 | 0.919 |
| HHHHHH | 0.801 | 0.800 | 0.961 | 1.000 | 0.955 |
| IIIIII | 0.765 | 0.766 | 0.919 | 0.955 | 1.000 |

**These are NOT five independent strategies.** DDDDDD and EEEEEE are essentially the same strategy
(r=0.990, 100%/99.8% signal-identity overlap on the identical touch population — the 1.5×ATR vs 0.5×ATR stop
almost never actually binds for either, so they trade almost identically). FFFFFF/HHHHHH/IIIIII form a nested
nesting-doll: **every one of HHHHHH's 815 trades is a subset of FFFFFF's own 1,198** (99.9% overlap), and
**every one of IIIIII's 406 trades is a subset of BOTH FFFFFF's and HHHHHH's own populations** (100% overlap
with each) — IIIIII is not a fourth independent idea, it is the most-restrictive tail of the identical
underlying signal already expressed by FFFFFF and HHHHHH.

Winning/losing-trade outcome agreement on shared entries: DDDDDD vs EEEEEE 99.9% (near-identical, as expected);
EEEEEE vs FFFFFF only 74.7% and DDDDDD vs FFFFFF only 74.6% — **the stop/hold choice genuinely changes roughly
1 in 4 trade outcomes** even on the identical entry, a real, substantive design difference between the
30-minute-hold and 10-minute-hold family members. HHHHHH vs IIIIII: 100.0% agreement (expected, since IIIIII
is a strict subset of HHHHHH's own touches).

Daily overlap: DDDDDD/FFFFFF share 100% of each other's active days (same signal). FFFFFF/HHHHHH share 100% of
HHHHHH's own active days but only 70.8% of FFFFFF's (HHHHHH is the more selective sub-population).
HHHHHH/IIIIII and DDDDDD/IIIIII both show 100% of IIIIII's own active days contained within the other, but only
51.7%/36.6% the other direction.

**Practical conclusion**: choosing among {DDDDDD, EEEEEE} is choosing a stop width on one signal. Choosing
among {FFFFFF, HHHHHH, IIIIII} is choosing a progressively narrower filter on a second, related-but-distinct
(10-minute-hold) signal. There are genuinely only **two underlying signal families** here (the 30-minute
unconditioned family and the 10-minute unconditioned/confirmed/tercile family), not five independent edges —
and, per Section 9, the confirmed/tercile filtering within the second family does not survive realistic
execution, further narrowing what is actually distinct and viable to essentially **one signal, tested at two
hold lengths** (30 min: DDDDDD/EEEEEE; 10 min: FFFFFF).

---

**Continue to `PHASE6_CCCCCC_FAMILY_DECISION_RECOMMENDATION.md` for Sections 19-22 — practical trading
experience, the final scorecard, rules-adherence statement, and the plain-English recommendation.**
