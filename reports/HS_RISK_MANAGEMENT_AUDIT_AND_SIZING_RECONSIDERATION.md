# H_S — Risk-Management Audit: Two-Gate Split, a Corrected Assumption, and a Genuine Trade-off

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.421 at the start of
this work).
**Status:** Owner-directed audit of the risk-management chain built across v22.419-421
("think deeper and avoid mistakes and errors, and think in all angles" — 2026-09-21), performed
*before* adding any further lever. This is not a new hypothesis test: it re-examines already-built
work for errors, undisclosed weaknesses, and untested assumptions, and reports an honest, corrected
picture — including one place where a prior claim in this session was wrong. H_S's own entry
signal (RTH close below the prior session's own Value Area Low) remains entirely unmodified
throughout. Not logged against any variant budget (H_S predates the current v22.x variant-budget
ledgers).

## 1. Why this audit, and what it found

Every risk-management lever adopted so far this session (volatility-regime FILTER, v22.419;
breakeven ratchet, v22.420; continuous trailing stop, v22.421) was accepted on the strength of a
**pooled** 2020-2025 result — the two-gate dev/validation split this project applies to every
other candidate (Part I §10) had never been run on this specific chain. Separately, in the prior
round's own report I stated, by reasoning rather than by testing, that continuous inverse-
volatility sizing "probably wouldn't beat" the binary filter. Both of these were genuine gaps —
exactly the kind the owner's own instruction asked to be checked. Both checks were run this round.
**One of them overturned a claim I had made.**

## 2. Check 1 — the two-gate split reveals a real, previously-undisclosed disparity

| Design | Block | n | Win rate | Total $ | Max DD |
|---|---|---|---|---|---|
| RAW H_S (2x ATR stop, no risk mgmt) | DEV (2020-2022) | 86 | 53.5% | +$1,334.99 | −$12,753.10 |
| RAW H_S | VALIDATION (2023-2025) | 107 | 60.7% | +$16,155.85 | −$7,760.74 |
| Combined design (FILTER + arm/trail @1.0x, v22.421) | DEV | 40 | 65.0% | +$3,130.75 | −$5,273.23 |
| Combined design | VALIDATION | 61 | 85.2% | +$26,683.08 | −$1,339.57 |

**RAW H_S's own edge is already roughly 10× stronger per-trade in validation than in dev** —
this is a fact about the underlying strategy, not something the risk-management work introduced.
The adopted combined design (FILTER + trail) *does* improve both blocks independently over their
own raw baselines (DEV: $1,335→$3,131; VALIDATION: $16,156→$26,683) — so the improvement is
genuine and holds on both sides of the split, not merely pooled. But the **pooled headline total
is disproportionately validation-driven**: validation supplies ~89% of the combined design's own
total dollar return. This was not disclosed in the v22.419-421 reports and should have been —
consistent with this program's own standing Part I §10 discipline, which every other candidate in
this program is held to and this chain, until now, was not.

## 3. Check 2 — a correction: continuous sizing actually EARNS MORE than the binary filter

The prior round's own claim, restated for the record: *"reasoning that since HIGH-vol trades were
mean-negative, any nonzero allocation to them would dilute the binary filter's own benefit"* — this
was an assumption, never tested. It is **wrong on the total-return axis**:

| Design (trail @1.0x ATR held fixed throughout) | n | Win rate | Total $ | Max DD |
|---|---|---|---|---|
| Trail only, no vol adjustment at all | 193 | 65.3% | +$24,547.29 | −$11,801.48 |
| Trail + binary FILTER (skip HIGH-vol) — **v22.421 adopted** | 101 | 77.2% | +$29,813.83 | −$5,273.23 |
| **Trail + continuous inverse-vol sizing (no skip)** | 193 | 65.3% | **+$40,492.06** | −$9,241.08 |

Continuous sizing (`size = mean(causal_vol) / causal_vol`, applied to every trade's own dollar
P&L, no signal ever skipped) produces **36% more total return than the adopted binary-filter
design**, and its own two-gate split is *more balanced*, not less:

| | n | Win rate | Total $ | Max DD |
|---|---|---|---|---|
| DEV (2020-2022) | 86 | 57.0% | +$9,089.25 | −$9,241.08 |
| VALIDATION (2023-2025) | 107 | 72.0% | +$31,402.81 | −$5,280.75 |

Continuous sizing's own DEV-block total ($9,089) is **nearly 3× the adopted design's own DEV
total** ($3,131) — a materially more robust showing in the harder period. But its pooled drawdown
(−$9,241.08) is worse than the binary filter's (−$5,273.23), and — investigated specifically
because it looked concerning — **the entire pooled drawdown sits inside the DEV block alone**
(validation's own worst intra-block drawdown is only −$5,280.75).

## 4. Why: the binary skip and continuous sizing solve different problems

Breaking both designs down by year explains the trade-off precisely:

| Year | RAW H_S | Binary FILTER + trail (adopted) | Trail + continuous sizing |
|---|---|---|---|
| 2020 | +$4,534 (n=13) | **+$1,973 (n=4)** | +$5,203 (n=13) |
| 2021 | +$8,278 (n=34) | **+$2,205 (n=21)** | +$9,937 (n=34) |
| 2022 | −$11,477 (n=39) | **−$1,047 (n=15)** | −$6,050 (n=39) |
| 2023 | +$10,458 (n=36) | +$10,734 (n=26) | +$15,330 (n=36) |
| 2024 | +$5,809 (n=37) | +$10,668 (n=18) | +$12,678 (n=37) |
| 2025 | −$111 (n=34) | +$5,281 (n=17) | +$3,394 (n=34) |

**The binary filter is a blunt instrument in both directions.** In 2022 (H_S's own only
losing year, and the only year this program has independently, repeatedly identified as an
unusual/stressed regime — the archived `PHASE6_HYPOTHESIS_S_VOLATILITY_REGIME.md` diagnostic, the
already-live H_S's own year-by-year record, and this vol filter itself all agree on this) the
binary skip removes 24 of 39 signals and cuts the loss by 91% (−$11,477→−$1,047) — this is the
filter working exactly as intended. But in 2020 and 2021 — genuinely good years for H_S — the
*same* median-based skip removes the majority of signals too (only 4 of 13 kept in 2020, 21 of 34
in 2021), because both years carried generally elevated realized volatility for reasons unrelated
to H_S's own edge (2020: COVID crash/recovery; 2021: still-elevated post-crash vol) — a real,
quantifiable **false-positive cost**, not previously stated this explicitly.

**Continuous sizing never removes a trade, only resizes it.** This captures far more of the
2020-2021 upside (2020: +$5,203 vs. the filter's +$1,973; 2021: +$9,937 vs. +$2,205) because a
trade is still taken, merely smaller when volatility is elevated. But this same property means
2022's genuinely adverse regime is *dampened, not avoided* — a smaller position in a losing year
is still a losing position (−$6,050 vs. the filter's −$1,047).

**A genuinely useful, disclosed exploratory note, not a third recommendation**: a hybrid tested
this round — skip only the most extreme (90th-percentile) volatility tail, combined with
continuous sizing for the remaining 80% of signals — could not be fairly evaluated on this
specific candidate. A rolling window long enough to estimate a 90th-percentile threshold
meaningfully (60 signals) consumes nearly all of 2020-2021 and part of 2022 as warm-up, since this
strategy produces only ~194 signals across the entire six-year sample (~32/year) — the resulting
DEV-block sample effectively starts in 2022-Q2, an unfair comparison against designs with a full
DEV block. This is disclosed as a genuine data-availability limitation of this specific strategy's
own low signal frequency, not pursued further this round.

## 5. Trade-level and monthly-consistency comparison

| Design | Win rate | Max DD | Losing months | Monthly worst |
|---|---|---|---|---|
| RAW H_S | 57.5% | −$12,753.10 | 33.3% | (not previously reported this granularly) |
| Binary FILTER + trail (v22.421, adopted) | 77.2% | **−$5,273.23** | 23.9% | −$1,612.31 |
| Trail + continuous sizing (no skip) | 65.3% | −$9,241.08 | 31.8% | −$3,078.12 |

The binary-filter design remains cleanly better on every risk-side metric (drawdown, losing-month
rate, worst single month). The continuous-sizing design remains cleanly better on every return-side
metric (total $, DEV-block robustness). **This is a genuine trade-off along exactly the axis the
owner's own stated goal names both halves of** ("earn more when winning, lose less when losing") —
neither design dominates the other on both halves simultaneously, unlike the earlier levers
(volatility filter, breakeven ratchet, trailing stop), each of which improved *both* return and
risk together relative to its own predecessor.

## 6. Honest reconciliation and recommendation

No unilateral choice is made here (Part VI — engineering judgment, not evidence, and the final
call is the owner's own). Both designs are real, causally-verified (self-tested), full-sample-
tested (two-gate split run on both), and improve substantially over raw H_S on every metric that
matters — they differ specifically in *how* they trade off earning more against losing less:

- **If minimizing drawdown/tail risk is the priority**: the already-adopted binary FILTER + trail
  design (v22.421) remains the better choice — max DD −$5,273, 23.9% losing months, but gives up a
  real, quantified amount of 2020-2021 upside to a blunt volatility-median skip.
- **If maximizing total return, with a still-much-improved (vs. raw) but not minimized drawdown,
  is the priority**: trail + continuous inverse-volatility sizing is the better choice — 36% more
  total return, a materially more balanced two-gate split, but a real, disclosed −$9,241
  drawdown concentrated specifically in 2022.
- **A third, not-yet-tested option, disclosed as a reasonable next step, not undertaken this
  round**: a MODEST size-down (not a full skip) specifically in 2022-like extreme regimes, layered
  on top of continuous sizing — i.e., a nonlinear (not purely inverse-linear) sizing function that
  penalizes the most extreme vol readings more aggressively than the smooth `mean/vol` curve does,
  while still never skipping a signal outright. This is a genuinely different, not-yet-explored
  point on the same spectrum and is flagged for a future round if the owner wants to pursue it
  further, rather than tested reflexively here to avoid compounding a fourth untested parameter
  choice in one sitting.

## 7. What this audit corrects, for the record

1. The v22.419-421 reports never ran a two-gate split on the *combined* design — this audit did,
   and found a genuine, previously-undisclosed validation-block concentration in the pooled
   headline numbers (though the improvement over raw *does* hold independently in both blocks).
2. My own prior-round claim that continuous sizing "probably wouldn't beat" the binary filter was
   an untested assumption and is **wrong on the total-return axis** — corrected here, with the
   actual number ($40,492 vs. $29,814).
3. Neither correction invalidates the underlying, already-adopted risk-management work — the
   filter, breakeven ratchet, and trailing stop are all still genuine, causally-verified
   improvements over raw H_S. What changes is that "the binary filter design" is no longer
   presented as the single best design without qualification — it is now understood as one of two
   defensible, real trade-offs along the return/risk axis, with the choice between them depending
   on which half of the owner's own stated dual goal is weighted more heavily.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget.
