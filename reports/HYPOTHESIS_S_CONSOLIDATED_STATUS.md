# Hypothesis S — Consolidated Status (Market Profile Value Area Breakdown Rejection)

## ⚠ CRITICAL UPDATE, 2026-08-12/13 — READ THIS FIRST, BEFORE ANYTHING ELSE IN THIS DOCUMENT

**H_S's own original signal-construction scripts contain a real, verified data bug**, found unplanned while
building a diagnostic to study the mechanism for intraday execution research, then fully re-verified per an
explicit "revalidate first, check very and very well" instruction. Every H_S script builds its daily "trading
day" sequence by grouping 1-minute bars on **raw UTC calendar date** — this silently treats every Sunday's
brief (~60–120 minute) Globex-reopen sliver, plus three US-holiday evenings (Christmas-observed 2022, New
Year's-observed 2023, Christmas 2023) with the identical pure-evening-sliver shape, as their own spurious
independent "trading days." For ~16% of H_S's own signals (the ones falling on a Monday), this means the
breakout threshold (`prior_val`) was computed from Sunday's thin session instead of the real prior trading
day's (Friday's) session — a mean distortion of **+117 points** against a 2.0-point materiality floor.

**Re-applying H_S's own unchanged, frozen decision rule to the fully corrected construction**: n drops from 171
to **141**, mean drops from +84.96pt to **+65.81pt**, and p rises from 0.0044 to **0.0560** — technically **NOT
SUPPORTED** under H_S's own pre-registered α=0.05 bar. The effect is not gone (still positive, still above the
materiality floor, 3 of 4 years still directionally positive, 2023 alone still significant) — this is a
right-at-the-boundary result, not a clean reversal to null, and not a confirmation either.

**The verification process itself caught a second, self-introduced error worth knowing about**: two other
low-bar-count dates (Good Friday 2021, 2023) were initially merged using the same logic as Sunday, but turned
out to be the *opposite* pattern — a day-session tail cut short by an early holiday close, structurally
identical to an ordinary (if truncated) Friday, not an orphaned evening sliver. Merging them was itself wrong
and mechanically failed (it relabeled the orphaned chunk onto a non-trading Saturday). Caught by inspecting the
exact bar structure before trusting the result, corrected, and re-verified clean. Full story: §4b of the report
below — this is exactly the kind of check "very and very well" was meant to catch.

**Full detail, full rigor, nothing softened**: `reports/PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`.
**This is now the definitive, fully-verified core re-validation result.** What remains open, at the owner's
discretion, is whether to pursue the fuller downstream re-checks (Phase 7 cost-viability, the 2024
out-of-sample check, Phase 10's CPCV/DSR/edge-classification) under the corrected construction — these were
validating a result that no longer stands as originally reported, and are not automatically inherited. Every
number below this point in this document reflects the **original, buggy** construction and should be read with
this caveat.

**Follow-up, same session — downstream re-checks under the corrected construction (superseding the three table
rows below marked ⚠SUPERSEDED)**:
- **Cost-viability** (⚠SUPERSEDED row "Phase 7 (cost viability)"): still immaterial to the decision — HIGH-tier
  cost only moves p from 0.0560 to 0.0644, never flipping the (already marginal) result.
- **2024 out-of-sample check** (⚠SUPERSEDED row "Out-of-sample check"): materially improved — was
  **inconclusive** (n=41, mean +42.63pt, p=0.45) under the original construction; now **n=35, mean +131.77pt,
  p=0.0492, REPLICATES** under the corrected one (significant and material, CI=[+0.16,+259.37]).
- **CPCV** (⚠SUPERSEDED row "Phase 10 (CPCV)"): estimate remains directionally stable — mean of 28 path means
  +68.95pt (vs. corrected pooled +65.81pt), 75.0% of paths positive (was 89.3%), every negative-mean path
  traces to the same already-known 2022 H1 weak period, no new instability.
- **DSR** (⚠SUPERSEDED row "Project-wide deflation"): re-run with H_S's corrected series substituted for
  trial 45's. This surfaced a separate, pre-existing, unrelated issue: 5 logged trials (including the prior
  "best trial" candidate) log a realized-volatility ratio/difference as their return series, not P&L — a
  category error in the aggregate DSR script that inflated their Sharpe values to implausible levels
  (SR_ann up to 27.7). Excluded, following existing precedent for trial 43. With that fixed, **H_S is no
  longer even the project's best-observed trial** (H_D_low_adx_breakout, itself already-falsified, edges it
  out at SR_ann=1.028 vs H_S's 0.951) — **corrected project-wide DSR = 0.6975**, DOES NOT clear the 0.95 bar
  (previously reported: 0.9042). Full detail: `reports/PHASE5_AGGREGATE_DSR_ANALYSIS_H_S_CORRECTED.md`.

Full detail: `reports/PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md` §6a.

**Further follow-up, 2026-08-13 — monthly P&L consistency (§0.23 disclosures below) also regenerated on the
corrected construction, and this one is materially WORSE, not just re-dated**: naive-stop profitable months
collapse from 52.1% to **27.1%**, mean flips from positive to **negative** (−$19.58/month); ATR-stop profitable
months drop from 68.8% to **60.4%**, and its own max cumulative monthly drawdown nearly quadruples (−$3,344 →
**−$12,606**). Full corrected table and discussion: §0.23 below.

**CRITICAL, same follow-up pass — the naive-stop version's own AGGREGATE, whole-sample P&L (not just its
monthly distribution) was also re-checked at trade level on the corrected n=141 sample, and it is now
NET NEGATIVE overall — this is a bigger correction than the monthly one above, not a restatement of it.**
Previously reported (stale n≈169): naive stop total +4,004.25pt (+$8,008.50), mean +23.69pt/trade, 20.1% win
rate. **Corrected (n=141): total −469.75pt (−$939.50), mean −3.33pt/trade, win rate 15.6%, worst single trade
−326.25pt, longest losing streak 22 consecutive trades.** The naive-stop version of H_S does not merely have a
worse monthly profile under the corrected construction — **it loses money overall across the full 2020–2023
window.** The ATR-stop version remains net positive but is also reduced: total +8,772.07pt (was +13,331.53pt),
mean +62.21pt/trade (was +78.88pt), win rate 58.9% (was 61.5%), worst single trade −940.75pt (was −768.62pt,
i.e. worse). **§2/§3 of `strategies/H_S_value_area_breakdown_reversion/STRATEGY_DETAILS.md` are being updated to
match — do not cite that document's naive-stop performance figures until that update is confirmed complete.**
Full recomputation: `scripts/hs_regenerate_monthly_performance.py` (extended inline, not yet a standalone
script for the trade-level stats — see this session's memory record for the exact figures and methodology).

**Follow-up, same session — intraday (1-minute) execution-layer investigation** on top of the corrected signal:
RTH characterization, a day-5 profit-taking overlay, and a causal re-entry rule — found directionally consistent
but statistically inconclusive results (every overlay improved its own point estimate, none of the paired
improvements over baseline were significant at n=141). Full detail:
`reports/PHASE8_HYPOTHESIS_S_INTRADAY_EXECUTION_LAYER_INVESTIGATION.md`. Not a validated enhancement — a
Discovery-phase exploration, does not change H_S's own frozen daily-level definition.

---

**Purpose of this document**: H_S's story is spread across nine separate reports, produced across one
continuous research arc. This consolidates them into one place, per RESEARCH_RULES.md §0.11's documentation-
synchronization discipline. Nothing here is a new finding — every number is sourced from the report named
alongside it. **As of 2026-08-12/13, this applies with an important caveat — see the critical update above.**

## The mechanism, in one paragraph

A session's Value Area (the ~70%-of-volume price range around its Point of Control, per CME's own Market
Profile framework) represents where genuine two-sided participation agreed on fair value. Closing below the
*prior* session's Value Area Low is an unconfirmed probe; the named loser is whoever sells or shorts into that
unconfirmed level without genuine participation behind it. H_S tests this specifically at a 5-trading-day
horizon, using long-only entries at the classifying session's close.

## Timeline and result at each stage

| Stage | Report | Result |
|---|---|---|
| Discovery | `MARKET_PROFILE_VALUE_AREA_EVIDENCE_GATHERING.md` | Exploratory signal found, most robust of 10 candidates tested this session |
| Pre-registration (joint 1d+5d) | `PHASE5_HYPOTHESIS_R_PREREGISTRATION.md` | Decision rule frozen before testing |
| Formal trial R | `PHASE5_HYPOTHESIS_R_RESULTS.md` §1-5 | Initially SUPPORTED (DSR=0.9667) |
| **Self-caught correction** | `PHASE5_HYPOTHESIS_R_RESULTS.md` §6-7 | 76% of "394 bets" were overlapping, not independent. Corrected → **NOT SUPPORTED** (1d arm loses significance) |
| Re-registration (5d only, S) | `PHASE5_HYPOTHESIS_S_PREREGISTRATION.md` | Correct bet-counting built in from the start |
| Formal trial S | `PHASE5_HYPOTHESIS_S_RESULTS.md` | **SUPPORTED**: n=171, mean +84.96 pts, p=0.0044 |
| Project-wide deflation ⚠SUPERSEDED | `PHASE5_HYPOTHESIS_S_RESULTS.md` §3 | DSR=0.9042 (previous best: 0.7682) — **superseded, see critical-update banner above: corrected DSR=0.6975, H_S no longer even the best-observed trial** |
| Phase 6 (regime discovery) | `PHASE6_HYPOTHESIS_S_REGIME_CONDITIONING.md` | Trend-regime explanation for 2022's weak year **disconfirmed** |
| Phase 6 (volatility regime) ⚠NEW 2026-08-14 | `PHASE6_HYPOTHESIS_S_VOLATILITY_REGIME.md` | **2022's weak year now explained**: realized-volatility regime (not trend) is the real driver — reversion effect concentrated in low-vol regimes (+154.60pt, p=0.0000), absent in high-vol regimes (−20.48pt, p=0.696), H1 2022 confirmed as an 89.9th-percentile-vol outlier. Descriptive finding only — NOT a validated volatility-filtered strategy variant (would need its own fresh trial, budget currently exhausted). |
| Phase 7 (cost viability) | `PHASE7_HYPOTHESIS_S_COST_VIABILITY.md` | Transaction costs negligible at every level (HIGH = 2.35% of gross mean) |
| Out-of-sample check | `PHASE5_HYPOTHESIS_S_2024_VALIDATION_REPLICATION.md` | **Inconclusive**: same sign (+42.63 pts), n=41 too small to be significant (p=0.45) |
| Phase 8 (stop/sizing) | `PHASE8_HYPOTHESIS_S_STRATEGY_ENGINEERING.md` | Naive stop is wide (median 51 pts) and hurts mean return (84.96→24.29) but caps tail risk; $400 doesn't clear 1 contract |
| Phase 8 (ATR stop) | `PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md` | ATR stop clearly better risk-adjusted (near no-stop performance, 16% trigger rate) but needs ~$50K, not ~$10K |
| Phase 8 (readiness) | `PHASE8_HYPOTHESIS_S_OPERATIONAL_READINESS.md` | Mechanical/repeatable/low-frequency (favorable); capacity-at-scale and real fill-quality unverified (real gaps) |
| Informal implementation (NOT Phase 9) | `pine_scripts/hypothesis_s_value_area_breakdown_reversion.pine` | An executable Pine Script covering H_S's Phase 5-8 research output, built for owner testing — but it deliberately leaves the stop design as a runtime toggle between both tested candidates (its own header states this explicitly: "Neither is 'the' final answer") rather than committing to one. Per RESEARCH_RULES.md 0.20, Phase 9/Validation requires a single, frozen set of rules — a toggle between two live options is not that. This row previously read "Phase 9 (strategy assembly) ... Frozen" here, directly contradicting §"What would move this forward" below (which correctly states Phase 9 has not been performed) — a real self-contradiction within this same document, caught and corrected 2026-08-10 per RESEARCH_RULES.md 0.11's documentation-synchronization discipline. |
| Informal external check | `HYPOTHESIS_S_TRADINGVIEW_INFORMAL_CHECK.md` | TradingView/MNQ1! 2020-2026: 93 trades, 65.6% win rate, +42.79% return — directionally consistent, not a replication (vendor/window differences, trade count ~1/3 of expectation) |
| Phase 10 (CPCV) | `PHASE10_HYPOTHESIS_S_CPCV.md` | Point estimate stable across 28 combinatorial paths (+84.37 vs pooled +84.96); independently re-localizes the weak period to H1 2022 specifically |
| Phase 10 (stop-design PBO) ⚠NEW 2026-08-14 | `PHASE10_HYPOTHESIS_S_STOP_DESIGN_PBO.md` | Fills the gap the CPCV doc's own text left open ("no tunable parameters" was true of the signal, not the stop choice) — PBO=0.0286 on naive-vs-ATR stop selection, a clean result: ATR was IS-best AND OOS-better in 69/70 combinatorial splits |
| Phase 10 (edge classification) | `PHASE10_HYPOTHESIS_S_EDGE_CLASSIFICATION.md` | Category C (economically tradable); Category D (scalable) not cleared — structural data limitation, not a negative finding |
| Phase 11 (Earn2Trade compatibility) ⚠CORRECTED 2026-08-14 | `PHASE11_HYPOTHESIS_S_EARN2TRADE_COMPATIBILITY.md` | **This row's own prior claim ("naive stop far more compatible") is now WRONG and superseded** — the naive stop is net-losing and no longer a candidate design at all (see the critical H_S bug entry above). The only remaining live answer: ATR stop's worst trade is 171% of GAU50's daily loss limit — would breach it outright. See the report's own correction banner. |
| Phase 8 (hybrid stop, 2026-08-10) | `PHASE8_HYPOTHESIS_S_HYBRID_STOP_COMPARISON.md` | A structural-stop-with-ATR-floor hybrid, hoped to give a capital-efficient middle ground, does NOT: SR/bet 0.1242 (barely above naive's 0.1225) despite needing ~$22.8K, roughly half the pure-ATR stop's ~$45K — the risk-adjusted quality benefit is concentrated in the wide tail of stop distances, not a smooth function of width |
| Phase 8 (delayed-confirmation entry, 2026-08-10) | `PHASE8_HYPOTHESIS_S_DELAYED_CONFIRMATION_ENTRY.md` | First genuine higher-timeframe/lower-timeframe execution test on H_S itself: waiting for next-session confirmation before entering makes results WORSE (+199.39→+71.92pt on the matched subset, p rises to 0.0508) — the "confirmed" subset's strength comes mechanically from the very day-1 move used to define confirmation, so delaying entry gives up the gain. Byproduct: H_S's edge is front-loaded in the first post-signal session (unconfirmed 45% of signals average slightly negative), not spread evenly across the 5-day hold — descriptive only, not an actionable filter |
| Phase 8 (early VAL-recovery exit, 2026-08-10) | `PHASE8_HYPOTHESIS_S_EARLY_VAL_RECOVERY_EXIT.md` | Exiting as soon as price recovers to the reference level (prior VAL) that defined the signal, instead of the fixed 5-day hold, is ALSO worse (+84.96→+53.14pt, paired diff −31.82pt p=0.0376; SR/bet 0.2243→0.1749 despite lower variance) — the reversion move typically overshoots the reference level rather than stalling there. Two natural execution refinements now tested, both worse for mechanistically-understood reasons — the original immediate-entry/fixed-5-day-hold construction looks close to already-appropriate |
| Phase 8 (penetration-scaled stop, 2026-08-11/12) | `PHASE8_HYPOTHESIS_S_PENETRATION_SCALED_STOP.md` | Last item from Phase 8's original stop-design follow-up list: stop scales 2x with the breakout's own VAL-penetration depth. Modest, genuine improvement over naive (SR/bet 0.1260→0.1525, stopped-out 78.9%→49.7%) at ~$21K capital — slightly BETTER than the hybrid ATR-floor stop (0.1242 SR/bet, ~$22.8K) on both dimensions, but still well short of pure ATR (0.2146, ~$45K). Closes out the full stop-design follow-up list: naive/pure-ATR (original), hybrid-floor and penetration-scaled (2026-08-10/12) all now tested and compared |

## RESEARCH_RULES.md §0.23 disclosures (added v17.2, owner-directed) — day-trading feasibility and monthly consistency

**1. Same-day closeout (day-trading) feasibility: NOT FEASIBLE without destroying the mechanism.** H_S's own
thesis is a 5-trading-day reversion following a Value Area breakdown — the edge requires several sessions to
express (confirmed directly by the delayed-confirmation-entry and early-VAL-recovery-exit diagnostics above:
the edge is front-loaded but still meaningfully positive across the full 5-day window, and both tested
same-mechanism-shorter-hold variants performed *worse*, not better). This is the first concrete example of
0.23's "inherently multi-session, disclosed as a limitation, not forced into a same-day close" outcome — H_S is
not deprioritized or considered inferior for this; it is simply not a day-trading candidate, and this is stated
plainly rather than omitted. Positions carry overnight exposure (and, at 5 days, weekend gap exposure too) for
the full holding period; this is a real, disclosed risk factor.

**⚠ Updated per RESEARCH_RULES.md v17.5's own subsequent hard intraday-only requirement for the MNQ track's *final
deployed* strategy specifically (0.23, revised) — settled, not merely inferred.** The direct question ("can
this thesis actually be harvested via a genuine same-day entry/exit translation") was formally tested, not
assumed from the multi-session-hold observation above: **Hypotheses KK/LL**
(`MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md` §2) tested whether a same-day entry (cross below the prior
day's VAL) reverses before that same day's own close — the true same-day translation of this thesis. Result:
**FAILED, decisively** — full 24-hour version n=632, p=0.2364; RTH-only version n=556, p=0.7752 (weaker still).
The day-5-only midday-exit overlay (Phase 8 entry above) does **not** resolve this either — it refines the exit
on the still-intact days-1–4 overnight hold, it does not make the whole trade intraday. **Net: H_S does not
currently qualify for the MNQ track's final intraday-only deployment.** This is a settled, disclosed limitation
of the strategy *as currently understood* — not a discard, and not a reason to stop investigating a translation
later if new evidence or a new approach emerges (0.23's own explicit language) — restated here plainly rather
than left only in the standalone tradability-assessment document, per this project's own "keep documentation
synchronized" standard (0.11), after a routine audit found this document's own §0.23 section had not yet cited
the KK/LL result explicitly.

**2. Monthly P&L consistency — ⚠ UPDATED 2026-08-13, regenerated on the CORRECTED (n=141) construction.** The
table below (and the underlying `monthly_performance.csv`) was originally computed on the **stale, pre-bug-fix
n=171 construction** — regenerated via `scripts/hs_regenerate_monthly_performance.py` after being flagged in
`reports/MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md`. **This is a materially worse picture than
originally reported, a genuine new finding, not just a data-hygiene fix.** 48 months, 2020-01 through 2023-12,
2020-2023 development block only — the same period as every other H_S statistic in this document:

| Stop design | Profitable months | Best month | Worst month | Mean month | Max cumulative drawdown (monthly resolution) |
|---|---|---|---|---|---|
| Naive | 13/48 (**27.1%**, was 52.1%) | +$2,437.50 (2020-08) | −$1,093.50 (2022-01) | **−$19.58** (was +$166.84, **now negative**) | −$6,664.50 (was −$2,428.00) |
| ATR (2.0×14d) | 29/48 (**60.4%**, was 68.8%) | +$3,317.00 (2023-01) | −$2,742.31 (2022-04) | +$365.50 (was +$555.48) | −$12,606.03 (was −$3,344.08) |

**The naive-stop version's monthly consistency effectively collapses under the correction**: profitable months
drop from roughly half (52.1%) to barely over a quarter (27.1%), and the mean month flips from modestly positive
to **negative** (−$19.58/month) — at 1 contract, the naive-stop version of H_S is, on this corrected sample, an
average money-loser on a per-month basis, despite the underlying 5-day signal's own pooled mean remaining
positive (the naive stop's own known tendency to cut winners short before the mechanism's "probe deeper before
reverting" pattern resolves, already documented in Phase 8's ATR-vs-naive comparison work, is the likely
proximate cause — not re-derived here, restated from that finding).

The ATR-stop version remains majority-positive (60.4%) but is now known to be less consistent than previously
reported (was 68.8%) and to carry a materially larger max cumulative monthly drawdown (−$12,606 vs. the
previously-reported −$3,344) — nearly 4x deeper than earlier believed, at its own already-disclosed larger
capital requirement (~$50K vs. the naive stop's ~$10K, Phase 8). **Both stop designs' true monthly-consistency
profile is now known to be worse than this document previously stated** — corrected here per RESEARCH_RULES.md 0.11's
"fix it the same session it's noticed" standard, not silently left stale.

**Not a pass/fail claim** — per 0.23, no specific minimum percentage of profitable months is required by this
project's own standards. But stated plainly: the corrected naive-stop figures no longer support even the
original, already-cautious "loses about as often as it wins in a given month" framing — it is now a net
loser on a monthly basis at 1 contract. The ATR stop remains the more monthly-consistent of the two designs,
consistent with earlier findings, but its own real drawdown profile is now known to be substantially deeper
than previously disclosed.

## What is established, stated at the confidence level it deserves (RESEARCH_RULES.md §6) — updated 2026-08-13

**Statistical evidence (category 2), current state, corrected construction**: a 5-day reversion effect
following Value Area breakdowns is present and **marginal, not cleanly significant** in the 2020-2023
development block (n=141, mean +65.81pt, p=0.0560 — technically NOT SUPPORTED under H_S's own frozen α=0.05
rule, but not a clean null: material, 3/4 years directionally positive, 2023 alone individually significant).
It survives realistic transaction costs (immaterial at every tier) and is not explained by the one regime
hypothesis tested against it. **It now independently replicates on the 2024 out-of-sample block**
(n=35, mean +131.77pt, p=0.0492, significant and material — this reversed from "inconclusive" once the
construction bug was fixed). **It does NOT clear the project-wide, multiple-testing-corrected DSR bar**
(corrected DSR=0.6975, and H_S is no longer even this project's single best-observed trial — see the
critical-update banner above). Taken together: real, plausible, directionally consistent across every
downstream check run — but not decisively proven at either the single-trial or the project-wide level. This
remains the most rigorously stress-tested result in this project's history — the only one to survive not one
but two rounds of self-caught methodological correction (the original bet-independence flaw, and this
session's session-boundary construction bug) and still stand, at the boundary, afterward.

**What is not established**: the cause of 2022's weak year; behavior at any position size beyond 1 contract;
real (as opposed to OHLCV-approximated) fill quality; whether any of the tested intraday execution overlays
(day-5 profit-take, causal re-entry) constitute a genuine improvement (directionally positive, not statistically
decisive at n=141, see `PHASE8_HYPOTHESIS_S_INTRADAY_EXECUTION_LAYER_INVESTIGATION.md`); and — a judgment, not a
statistic — whether a decades-old, professionally well-known framework can still hold a genuine edge (the
staleness concern, unresolved by any test run here).

**What is required and capital-neutral (v16.0)**: the mechanism's own stop is wide regardless of which of the
two tested stop designs is used (51-451 points depending on design), meaning meaningful capital ($10K-$50K) is
required to trade even 1 contract — a Stage 2 output, not a reason the mechanism was disqualified at Stage 1.

## What would move this forward, and what deliberately has not been done

- **The 2025 one-shot holdout remains untouched.** Per RESEARCH_RULES.md §0.8, it is reserved for a frozen, assembled
  strategy (Phase 9), not spent on individual hypothesis engineering. H_S has not reached that stage.
- **Phase 9 (strategy assembly)** has not been performed — H_S is a tested mechanism with two explored stop
  candidates, not yet a single, frozen, fully specified strategy.
- **Phase 12 (forward/paper validation)** has not been performed — the only way to close the fill-quality and
  execution-reality gaps flagged in the operational readiness assessment.
- **The variant budget has 1 trial of genuine headroom remaining.** CORRECTED 2026-08-10, then updated again
  same day after Hypothesis T consumed another slot (this line previously said "45-trial ceiling, plus two
  follow-up trials, 46-47 informally tracked outside the formal count" — both numbers were simply wrong on the
  facts: there was no trial 47 at that time, and trial 46 was formally logged, not informal; it was then
  briefly corrected to "43 genuine, 2 remaining," which itself went stale the same day). Current reconciliation:
  **44 genuine trials** (47 raw log entries — including Hypothesis T, `H_T_lunch_effect_continuation_2024_
  validation`, `reports/PHASE5_HYPOTHESIS_T_RESULTS.md` — minus the same 3 confirmed-accidental Hypothesis A
  duplicate re-logs this project already excludes elsewhere) against the declared 45-trial ceiling —
  **1 remaining**. Hypothesis S's own two most recent self-declarations ("45/45," "trial 46") used the raw
  count without that adjustment, judged an oversight rather than a deliberate convention change; see
  `config/project_config.yaml`'s `variant_budget.cumulative_trial_count` for the full reasoning. **This field
  has now gone stale within the same session twice already** (once from H_S's own reports, once from
  Hypothesis T landing without this file being touched) — a concrete illustration of why a single number
  duplicated across multiple documents is fragile; any further Phase 5 hypothesis should treat 1 remaining as
  a hard near-term constraint, per `PHASE2_SPLIT_DESIGN_AND_VARIANT_BUDGET.md` §3, and whoever logs it should
  update `config/project_config.yaml` as the single source of truth first, this file second.

This document will go stale as fast as any other report if H_S is developed further without updating it —
per RESEARCH_RULES.md §0.11, whoever next works on H_S should update this table, not create a fourteenth freestanding
report that this one fails to reference.
