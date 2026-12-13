# MNQ_SMBR1 — Stage 3 Deployment Readiness

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.99)
**Status:** Consolidation document only (Part II §II.9, Stage 3 framing: "given the validated edge and Stage 2 capital estimate, decide the appropriate capital and execution environment"). Not a hypothesis test, not itself evidence, consumes no variant budget. Every claim below is labeled by kind per Part VI's own five-category communication standard.

## 1. Purpose

`MNQ_SMBR1` is the second candidate in this program's history (after `MNQ_CAA1`) to survive Stage 1 discovery/validation far enough to reach Stage 2 strategy engineering, and by several measures the most thoroughly-evidenced Discovery-phase candidate this program has produced. This document consolidates the full evidentiary chain into one place, states plainly what is settled vs. still open, and lays out what genuine deployment readiness would require — without making the deployment decision itself.

## 2. What `MNQ_SMBR1` is (established fact + statistical evidence)

**The mechanism**: a run of 3 or more consecutive same-direction 1-minute closes ("streak") whose own candle bodies progress monotonically — either strictly non-decreasing (accelerating) or strictly non-increasing (decelerating) — tends to fade/reverse. Entry at the streak's own final bar close, in the direction opposite the streak; 15-minute forecast horizon.

**The evidence chain, in the order it was built:**

| Stage | Result | Kind of claim |
|---|---|---|
| Discrimination test | Accelerating and decelerating shapes show nearly IDENTICAL reversal effects (12/12 cells p=0.0000) — shape itself doesn't discriminate, but the pooled monotonic population is much stronger than the original unconditioned streak screen | Statistical evidence |
| Two-gate pass | Dev p=0.0000 (n=8,190), Validation p=0.0000 (n=7,651), same sign | Statistical evidence |
| Year-by-year replication | 6 of 6 years (2020–2025) individually significant, zero dissent | Statistical evidence |
| Trade-level MAE/MFE | Favorable in both blocks (1.552 dev / 1.461 validation) — stronger than `MNQ_CAA1`'s own (1.09-1.14) | Statistical evidence |
| Realistic costs | Net-of-1.5pt-cost significance INDIVIDUALLY in BOTH blocks (dev +3.67pt p=0.0000; validation +3.41pt p=0.0000) — a materially stronger showing than `MNQ_CAA1`'s own pooled-only cost check | Statistical evidence + one disclosed engineering-judgment input (the cost figure itself) |
| "Bets" reframing | Only a 1.15-1.16× reduction factor collapsing overlapping events into non-overlapping bets; significance holds decisively (p=0.0000 both blocks) | Statistical evidence |
| Parameter robustness | Streak-length grid (3/4/5): 5/6 cells significant, same sign; the one miss is a low-power n=88 edge case | Statistical evidence |
| Timing-concentration check | Effect holds evenly across the entire RTH session (opening/midday/closing), all 6 cells significant | Statistical evidence |
| Formal pre-registration | MNQ-OHLC Trial #2 (2/60 used, 58 remaining); PSR ≈1.0000 in every cut, gross and net | Statistical evidence |
| CPCV | 28/28 (100%) combinatorial paths correctly signed AND individually significant — the cleanest CPCV result this program has produced | Statistical evidence |
| DSR | Computed for the first time in this program's history (2 ledger trials) — ≈1.0 but explicitly disclosed as NOT yet statistically meaningful given the thin 2-trial basis | Statistical evidence, explicitly scope-limited |
| Cross-instrument/session generalization | Holds on MNQ's own overnight session and on XAU/USD's own NY session (though not independently tradable on XAU/USD net of its own real spread cost) | Statistical evidence |

**Classification: PROMISING/EXPLORATORY throughout every stage above — never inflated to SUPPORTED.** The itemized gaps are PBO (not run — this candidate's own smaller 1-D robustness grid would make an "as-if" PBO reading even thinner than `MNQ_CAA1`'s already-limited version) and DSR (computed but too thin a basis to trust as a real multiple-testing correction yet).

## 3. What Stage 2 established (statistical evidence + engineering judgment)

| Question | Finding | Kind of claim |
|---|---|---|
| Fixed-percentile stop (75th pct. of dev MAE = 22.25pt) | IMPROVES mean expectancy in BOTH blocks (dev +3.670→+4.286pt net; validation +3.413→+4.432pt net) — a genuinely different, cleaner result than `MNQ_CAA1`'s own equivalent test | Statistical evidence |
| Cost of the improved stop | Win rate falls (54%→~50%), net median weakens (turns slightly negative in validation) — consistent with a favorable MFE/MAE shape where many trades recover from a large adverse excursion before the 15-minute close | Statistical evidence |
| Tail risk in the raw MAE distribution | Dev max MAE 556.25pt; the derived stop caps worst-case single-trade loss by ~20-28× (dev −461.75→−23.75pt; validation −659.50→−23.75pt) | Statistical evidence |
| Concurrent-exposure check | Over half of events overlap in time (55.1% dev, 52.0% validation); ~47% of overlaps are SAME-direction; maximum 3 concurrent same-direction open positions at any instant — a materially different, higher-risk picture than `MNQ_CAA1`'s own (~1% overlap, always offsetting) | Statistical evidence |
| **Standing risk convention** | Deploy the 75th-percentile stop (22.25pt) + 15-minute time backstop; size 1% of equity against the genuine worst-case 3-position concurrent stack ($142.50, not the naive $47.50 single-position figure) → implied account ≈$14,250/contract | **Engineering judgment**, adopted this session — not itself a statistical claim, though built on the statistical facts above |

## 4. What remains genuinely open before real deployment

1. **PBO has not been run in any form.** This candidate's own parameter-robustness check (streak length 3/4/5) is a smaller, 1-dimensional grid than `MNQ_CAA1`'s own 12-cell grid — even an "as-if" PBO adaptation here would rest on a thinner basis than `MNQ_CAA1`'s own already-disclosed-as-limited version, and was not attempted to avoid manufacturing false rigor from too small a variant family.
2. **DSR is computed but not yet statistically meaningful.** With only 2 formal trials logged on the MNQ-OHLC ledger, the estimated null-dispersion is too thin a basis to treat the ≈1.0 DSR reading as a real multiple-testing correction. This will improve naturally as more formal trials accumulate.
3. **The concurrent-exposure/stacking risk is real and disclosed, not merely a sizing footnote.** Up to 3 same-direction positions can be open simultaneously — the adopted risk convention accounts for this via the $142.50 worst-case-stack sizing basis, but an alternative, not implemented here, would be an explicit position-limit cap (e.g., refuse a 4th same-direction entry once 3 are live) rather than relying on smaller per-position sizing alone.
4. **The 1.5-point round-turn cost assumption is a disclosed engineering judgment, not independently broker-verified** — the same open item already flagged for `MNQ_CAA1`.
5. **No live-data parity check has been performed** (Part II §II.10) — verifying that a genuine live/paper data feed's own bar construction and timestamp conventions match what this research assumed.
6. **No paper-trading or small-size monitoring period has occurred.** Every result to date is backtested; none of it has been observed forward in real time.

## 4a. CRITICAL UPDATE (2026-09-06, RESEARCH_RULES.md v22.100) — the registered edge is NOT causally executable

**This is the single most important item in this document, added after this Stage 3 consolidation was first written.** While preparing live-data parity and paper-trading work, a decisive finding emerged: `MNQ_SMBR1`'s own entry ("at the streak's own final bar's own close") requires knowing, at signal time, that a bar IS the streak's own final bar — which is only knowable in retrospect, once the NEXT bar's own direction confirms the streak did not continue. Two independent, fully causal reformulations of the identical signal (one keeping the EXACT SAME registered event population, entered one bar later) both collapse to a clean, decisive null (p=0.97/0.33). **See `MNQ_SMBR1_LIVE_PARITY_CRITICAL_LOOKAHEAD_FINDING.md` for the full analysis.**

**Practical consequence**: `MNQ_SMBR1` is now explicitly **BLOCKED for live/paper deployment as specified** — not a data limitation, but a structural dependency on retrospective information no causal execution system can access at decision time. The retrospective statistical findings (two-gate pass, replication, CPCV, etc.) remain valid Discovery-phase research of record; only the live-executability claim is affected. No Pine Script or paper-trading harness has been produced for this candidate, and none should be, until a genuinely causal variant of the mechanism is found and independently validated as its own new hypothesis.

## 5. What this document is not

This is not a recommendation to deploy, and not a recommendation to hold. Statistical profitability alone is explicitly not sufficient for deployment (Part II §II.9) — operational-deployment readiness has not been assessed here. The honest state of this candidate is: **an exceptionally thoroughly-scrutinized result — by several measures (CPCV cleanliness, per-block net-of-cost significance, MAE/MFE favorability) even more decisively evidenced than `MNQ_CAA1` at the same stage — with a resolved, capital-efficient risk convention that explicitly accounts for a genuine concurrent-exposure risk `MNQ_CAA1` did not have to contend with, and a short, concrete, itemized list of exactly what stands between here and either a stronger evidentiary classification or a live pilot.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — consolidation document, not a hypothesis test.
