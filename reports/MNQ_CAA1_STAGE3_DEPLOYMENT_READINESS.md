# MNQ_CAA1 — Stage 3 Deployment Readiness

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.232)
**Status:** Consolidation document only (Part II §II.9, Stage 3 framing: "given the validated edge and Stage 2 capital estimate, decide the appropriate capital and execution environment"). Not a hypothesis test, not itself evidence, consumes no variant budget. Every claim below is labeled by kind per Part VI's own five-category communication standard. **Updated 2026-09-07 to fold in the overnight-range entry filter (§3a below) as the current recommended execution design — no variant budget spent, classification unchanged. Updated again 2026-09-07 (§3c) with a causal-threshold verification supporting genuine live-implementability.**

## 1. Purpose

`MNQ_CAA1` is the only candidate in this program's entire history to survive Stage 1 discovery/validation far enough to reach Stage 2 strategy engineering. This document consolidates the full evidentiary chain into one place, states plainly what is settled vs. still open, and lays out what genuine deployment readiness would require — **without making the deployment decision itself**, which is explicitly the owner's own call (Part II §II.9, Stage 3: "capital-vehicle selection always follows validation, never precedes or shapes it").

## 2. What `MNQ_CAA1` is (established fact + statistical evidence)

**The mechanism**: at the prior RTH day's own high or low, a heavy-volume test (top-tercile causal volume) that does *not* break the level is followed by continuation in the direction of the test (not a fade) — measured at the 15-minute horizon.

**The evidence chain, in the order it was built:**

| Stage | Result | Kind of claim |
|---|---|---|
| Two-gate pass | Dev p=0.0473 (n=712), Validation p=0.0187 (n=696), same sign | Statistical evidence |
| Year-by-year replication | 6 of 6 years (2020–2025) positively signed, no dissenting year | Statistical evidence |
| Parameter robustness | 12-cell grid (tolerance × volume tercile), all 12 positively signed, 11/12 individually significant | Statistical evidence |
| Realistic costs | Gross ≈+4.0pt/trade; net ≈+2.5pt/trade after a disclosed 1.5pt round-turn cost assumption, stable across dev/val/pooled; pooled net significant (p=0.044), individual blocks not (power limitation) | Statistical evidence + one disclosed engineering-judgment input (the cost figure itself) |
| Formal pre-registration | MNQ-OHLC Trial #1 (1/60 used, 59 remaining); PSR reported (dev 0.988 gross / 0.917 net, validation 0.950 gross / 0.854 net) | Statistical evidence |
| CPCV | 26/28 (92.9%) combinatorial paths correctly signed; only 2/28 independently significant (a disclosed power limitation, not a new concern) | Statistical evidence |
| PBO (as-if adaptation) | 0.6143 — above the 0.50 no-skill baseline, a genuine disclosed caution about the broader parameter family's own overfitting susceptibility | Statistical evidence, explicitly scope-limited (§8.2 of the formal report — not a literal test of the actual, non-selected parameter choice) |

**Classification: PROMISING/EXPLORATORY throughout every stage above — never inflated to SUPPORTED.** SUPPORTED specifically requires surviving "the full formal framework" (§23); the two remaining itemized gaps are DSR (not computable — only one formal trial exists in the ledger, so there is no trial-Sharpe distribution to deflate against) and per-block net-of-cost significance (established at the pooled level only).

## 3. What Stage 2 established (statistical evidence + engineering judgment)

| Question | Finding | Kind of claim |
|---|---|---|
| Fixed-percentile stop (75th pct. of dev MAE) | Hurts expectancy in both blocks (dev +2.487→+1.281pt, validation +2.476→+1.752pt); 25–29% of trades stopped out | Statistical evidence |
| Structural stop (test-bar-range) | Hurts expectancy far more severely (dev goes negative); 62–65% stopped out | Statistical evidence |
| Best exit method found | Pure 15-minute time exit, no stop, for the vast majority of trades | Statistical evidence (comparative, among methods actually tested) |
| Tail risk in the raw MAE distribution | Validation's own worst trade (787.5pt/$1,575) is 7.9× the 95th-percentile MAE (99.8pt/$200); dev's worst case is milder (2.6×) | Statistical evidence (a descriptive fact about the observed sample) |
| Catastrophic-only stop (3× dev-p95 MAE = 276pt/$552) | Never fires in dev (0/712); fires on 2/696 (0.29%) in validation; expectancy unchanged/marginally better | Statistical evidence |
| **Standing risk convention** | Deploy the 3× catastrophic stop + time exit; size 1% of equity against the now-capped $552 max → implied account ≈$55,200/contract | **Engineering judgment**, adopted under the owner's own explicit delegation (2026-09-05) — not itself a statistical claim, though built on the statistical facts above |
| Event overlap | Rare (~1% of events), and always opposite-direction when it occurs — partially offsetting, not compounding | Statistical evidence |

## 3a. Entry-filter refinement: overnight-range conditioning (statistical evidence, 2026-09-07)

Discovered after this document's own original consolidation (v22.206-209), using a magnitude classifier (overnight-range, v22.185) that did not exist during `MNQ_CAA1`'s own original five conditioning attempts. Full record: `MNQ_CAA1_OVERNIGHT_RANGE_ENTRY_FILTER_EVIDENCE_GATHERING.md`.

**Finding**: restricting entries to the LOW-overnight-range tercile (a calm overnight session preceding the RTH absorption event) clears a materially stronger evidentiary bar than the unconditioned candidate at every stage tested:

| Check | Unconditioned `MNQ_CAA1` | LOW-overnight-range subgroup |
|---|---|---|
| Two-gate (15m) | Dev p=0.0473, Val p=0.0187 | Dev p=0.0000, Val p=0.0020 |
| MFE/MAE ratio | 1.09–1.14 | **1.36–1.46** |
| Net-of-cost significance | Pooled only (p=0.044); neither block individually | **Both blocks individually** (dev p=0.0140, val p=0.0047) |
| Year-by-year (6 years) | 6/6 signed, no dissent | 6/6 signed, no dissent, 4/6 individually significant |
| Parameter robustness | 12/12 cells signed (tolerance × volume tercile) | 8/8 cells signed across cutoff {25%,33%,40%,50%}, no loss of significance anywhere |

This is a genuine Stage 2 entry-mechanism improvement per Part II §II.2's own standard (a stated, plausible reason; clears a bar the base candidate could not; improves MAE/MFE; replicates cleanly) — **not** a re-test or a rescue of the base finding, which stands unchanged on its own record regardless.

**Scope-tested, not a generic trick**: the same "reference-level activity-regime" filter idea was independently validated a second time on `XAUUSD_ARLB1` (see that candidate's own final report) and then deliberately tested for over-generalization — it failed on a third, structurally different candidate (sweep-failure-reclaim, v21.3), at intrabar granularity (round-number crossing), and via a fourth conditioning channel on `MNQ_CAA1` itself (VPIN order-flow toxicity, v22.213: real development-block discrimination, lost entirely in validation). The pattern holds specifically when the conditioning variable is mechanistically coupled to the SAME reference level the candidate's own event is built around (here: the overnight session immediately preceding the tested prior-day level) — see `REFERENCE_LEVEL_ACTIVITY_REGIME_FILTER_SYNTHESIS.md` for the full cross-candidate synthesis.

**Recommended standing execution design, updated**: `MNQ_CAA1`, restricted to the LOW-overnight-range tercile, combined with the already-adopted 15-minute time exit and 3× dev-p95 catastrophic stop (§3, v22.33). This does not change the position-sizing convention (§3) mechanically, since the catastrophic-stop distance is unaffected — but it does mean roughly one-third of the base candidate's own signal population (the low-overnight-range days) carries essentially all of the demonstrated edge, which should inform expected trade frequency in any deployment plan.

**Status: not formally re-registered.** Per the owner's own explicit direction (2026-09-07), this is consolidated as the current recommended design and held here — no MNQ-OHLC variant budget (3/60 used) has been spent on it, and none will be without a separate, explicit go-ahead.

## 3c. Causal-threshold verification: is this actually live-implementable? (statistical evidence, 2026-09-07)

While preparing this candidate for eventual live/paper deployment, a genuine live-parity issue was found and checked immediately, before building anything further: `find_absorption_tests`'s own high-volume threshold has been supplied, in every prior use of this construction, as a single quantile computed from the ENTIRE dev or validation block's own vol_ratio distribution at once — look-ahead relative to any individual signal within a block (though not across the dev/validation boundary, so the original statistical finding itself is not invalidated). Full record: `MNQ_CAA1_CAUSAL_THRESHOLD_VERIFICATION.md`.

**Result — unlike its sibling `MNQ_SMBR1` (confirmed BLOCKED for live deployment, v22.100), this candidate survives translation into a genuinely causal form, and slightly more strongly**: replacing the block quantile with a trailing rolling quantile (tested at 20/40/60 trading days) reproduces significance at the registered 15-minute horizon in all 6 cells (3 windows × 2 blocks), every one positively signed, matching sample sizes (654–695 vs. the original 696–712) and p-values that are, if anything, slightly stronger than the original (e.g. dev 0.0093–0.0240 vs. the original 0.0473).

**This is a genuine, positive live-readiness finding**: a real-time decision function for `MNQ_CAA1` can be built using a trailing rolling quantile in place of the research-only block quantile, with no expected loss of edge — directly unblocking progress toward the owner's own stated live/paper-deployment goal.

**Follow-up (immediately after): the overnight-range filter's own additional threshold checked the same way, also decisively positive.** Full record: `MNQ_CAA1_OVERNIGHT_FILTER_CAUSAL_VERIFICATION.md`. The filter's own LOW/HIGH tercile cutoff was likewise a whole-block quantile; replacing it with a causal trailing rolling quantile (60/90/120-day windows tested) reproduces significance at the registered 15-minute horizon in all 6 cells (3 windows × 2 blocks), every one correctly signed — only one cell in the entire grid (validation's own 5-minute horizon at the 60-day window) misses significance, and it is a near-miss, still correctly signed. **Both of `MNQ_CAA1`'s own live-relevant thresholds are now confirmed causally implementable** — the last open causal-implementability question for this candidate before building actual live-signal code.

**A dedicated economic viability and scaling analysis (2026-09-08)** answers the owner's own concern that the absolute economic return looked too small: `CAA1_ARLB1_ECONOMIC_VIABILITY_AND_SCALING_ANALYSIS.md`. Filtered candidate: annualized ROI on the 1%-risk implied capital ($35,700) is **2.63%/year**, and scaling cannot change this ratio (dollar P&L and required capital scale together). Profit factor 1.523, but the top 5% of trades account for 89.9% of total net P&L (the most balanced of the four runs analyzed there, but still concentrated). Cost consumes 19.6% of gross edge; breakeven round-turn cost is 7.64 points (current assumption 1.5pt, comfortable headroom).

## 3d. Sizing-convention comparison (Stage 3, no mechanism change, 2026-09-09)

Owner-directed capital-allocation revisit: `CAA1_ARLB1_SIZING_CONVENTION_COMPARISON.md`. A genuinely useful finding, discovered without touching the mechanism at all: the LOW-overnight-range filter (§3a) historically screened OUT every trade in the filtered population that would have reached the catastrophic stop (0 stopped-out trades in 459). Consequently, sizing 1% of equity against the empirical worst observed loss of the filtered population ($357.00 → ≈$35,700 account) gives **2.84%/year ROI with zero historical exceedances** — MORE capital-efficient than sizing to the fixed catastrophic-stop distance ($552.08 → 1.84%/year), the opposite of the usual pattern where the stop-based basis is more efficient. The honest caveat: this describes the past, not a structural guarantee — the catastrophic stop caps risk by construction against any future outlier, while the empirical basis would let a never-before-seen filtered trade that does reach the stop consume ≈1.55% of equity instead of the planned 1%. Recommended (engineering judgment, not evidence, final call is the owner's): adopt the empirical worst-observed-loss basis for the filtered population as a real, quantified improvement over both the catastrophic-stop-sized filtered candidate and the already-reported base candidate's own 2.16%/year.

**The live-signal code itself now exists**: `engine/live_signals.py::mnq_caa1_signal`, verified byte-for-byte against the vectorized ground truth at the exact bar level (`tests/test_live_signals_parity.py`, 4 passing tests). Full record: `LIVE_SIGNALS_MODULE_AND_PARITY_TESTS.md`. This is the concrete deliverable ready to connect to a genuine feed whenever the owner sets one up (§4 item 6 below is otherwise unchanged — an actual feed connection is still required).

## 4. What remains genuinely open before real deployment

These are not "nice to have" — they are the concrete, itemized gaps between the current state and an honest SUPPORTED classification or a real-money go-live, stated plainly rather than glossed over:

1. **DSR is not computable.** This program's own standard (Part II §II.5) calls for DSR after PSR — doing so honestly requires a distribution of *other* trial Sharpe ratios to deflate against, and `MNQ_CAA1` is still the ledger's only formal trial. This will resolve naturally as more formal trials accumulate over time; it cannot be manufactured on demand without fabricating comparison trials, which was explicitly rejected earlier in this program's own record (v22.11) as worse than disclosing the gap.
2. **Net-of-cost significance is pooled-only, not per-block — for the UNCONDITIONED candidate.** The LOW-overnight-range-filtered subgroup (§3a) already clears this bar in both blocks individually (dev p=0.0140, val p=0.0047); this item remains open specifically for anyone relying on the base, unfiltered signal population. The point estimate is real and stable (≈+2.5pt in every cut), but this is a genuine statistical-power limitation at ~700 trades per block, not a sign-instability problem. A larger combined sample (more years of data, if the underlying corpus is ever extended) or a cheaper, better-verified real cost figure (§4.3 below) are the two paths that could resolve this. **A cost-sensitivity sweep (2026-09-05, `MNQ_CAA1_COST_SENSITIVITY_SWEEP.md`) now characterizes this precisely**: the breakeven round-turn cost (where mean net expectancy hits zero) is ≈3.98 points in every cut — remarkably consistent across dev/validation/pooled. Validation stays individually significant through a 0.5-point cost (p=0.036), losing it at 1.0 point (p=0.077); development is more fragile, losing individual significance already at 0.5 points (p=0.073). Pooled significance survives through 1.5 points (p=0.049) but not 2.0 (p=0.111). The originally-assumed 1.5-point figure sits at only 38% of the true breakeven — genuine headroom exists if real costs turn out to be at or below that figure.
3. **The 1.5-point round-turn cost assumption is a disclosed engineering judgment, not independently broker-verified.** This remains the most concrete, actionable open item — if you can provide your actual commission, exchange-fee, and typical-slippage figures for MNQ, the exact point on the sensitivity grid above (§2) tells you immediately whether individual-block or pooled significance would be expected to hold, without needing to re-run anything.
4. **PBO's elevated reading (0.6143, as-if) is a genuine, unresolved caution**, not a clean pass — it does not indict `MNQ_CAA1`'s own specific, non-selected parameter choice, but it is evidence that the broader parameter family this candidate came from carries real overfitting risk, and that context should not be set aside just because the specific chosen cell performed well within that family.
5. **The catastrophic stop's own protection is not absolute.** It is bounded by ordinary fill assumptions (Part II §II.4) — a fast, gapping market could in principle produce a fill worse than the 276-point trigger level. This is disclosed, not modeled away.
6. **No live-data parity check against an actual live feed has been performed** (Part II §II.10) — verifying that a genuine live/paper data feed's own bar construction, timestamp conventions, and volume reporting actually match what this research assumed still requires an actual feed connection, which this offline research environment does not have. **Substantial progress made (§3c)**: BOTH of the candidate's own live-relevant thresholds (the core volume threshold and the overnight-range filter's own tercile cutoff) are now confirmed causally implementable — a real, positive finding, not merely unresolved. What remains is verifying an actual external feed's own conventions match this research's own assumptions, and building/testing the actual live decision-function code end to end — not whether the underlying logic itself could work causally, which is now settled.
7. **No paper-trading or small-size monitoring period has occurred** (Part IV's own standard pipeline step, between "net expectancy and trade-level analysis" and "deployment decision"). Every result to date is backtested; none of it has been observed forward in real time.

## 5. What this document is not

This is not a recommendation to deploy, and not a recommendation to hold. Statistical profitability alone is explicitly not sufficient for deployment (Part II §II.9) — operational-deployment readiness (execution consistency, realistic reaction-time requirements, behavior at larger size) has not been assessed at all here, because none of items 6–7 above have been done yet. The honest state of this candidate is: **the strongest, most thoroughly-scrutinized result this program has ever produced, with a resolved and reasonably capital-efficient risk convention, and a short, concrete, itemized list of exactly what stands between here and either a stronger evidentiary classification or a live pilot.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — consolidation document, not a hypothesis test.
