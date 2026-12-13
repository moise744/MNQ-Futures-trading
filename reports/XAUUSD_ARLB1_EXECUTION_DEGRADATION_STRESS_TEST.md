# XAUUSD_ARLB1: Execution-Degradation Stress Test (Entry Delay x Slippage)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.105)
**Purpose:** Phase 3 of the owner's own standing directive — "investigate the robustness of the existing edge under realistic execution degradation." `XAUUSD_ARLB1`'s own registered hypothesis (Trial #1) is entirely unmodified — this characterizes execution robustness of the identical frozen construction.

## 1. What this adds beyond the existing cost-sensitivity sweep

The v22.103 audit's own cost-sensitivity sweep (`xauusd_arlb1_cost_sensitivity_sweep.py`) already characterized robustness to a single dimension: the SPREAD-COST MAGNITUDE (a multiplier on the corpus's own real historical spread). This screen adds a genuinely different dimension: **TIMING degradation** — a realistic delay between the breakout bar's own close (the registered signal) and the bar whose own close is actually used as the entry fill (simulating detection + order-routing latency) — tested jointly with an independent **SLIPPAGE** dimension (a fixed additional point-cost per trade beyond the real spread, simulating adverse fill versus the intended price).

## 2. Construction

`scripts/xauusd_arlb1_execution_degradation_stress_test.py`. Reuses `find_breakouts`/`build_labeled` from the registered `XAUUSD_ARLB1` construction verbatim. Grid: entry delay ∈ {0, 1, 2, 3} minutes × slippage ∈ {$0.00, $0.10, $0.25, $0.50}, at the registered 60-minute horizon, both dev and validation blocks.

## 3. Result

**Entry delay (0-3 minutes) does NOT hurt the edge** — at zero slippage, point estimates hold or even mildly IMPROVE with delay in both blocks (dev: +0.2015 → +0.2466 → +0.2590 → +0.2365; validation: +0.5782 → +0.6244 → +0.6361 → +0.6831). Consistent with the "Judas swing" mechanism's own theory (v22.68): the fade continues developing for some minutes after the initial breakout reversal, so a realistic few-minute detection/order-routing lag does not miss the bulk of the move. This is a genuinely reassuring robustness finding — the mechanism is not fragile to modest execution latency.

**Slippage is the dominant sensitivity, and it interacts asymmetrically with the two blocks** — matching the already-disclosed dev-margin-is-thin finding from the cost-sensitivity sweep (breakeven spread multiple 1.49x dev vs. 2.36x validation). At $0.50 slippage (a meaningful fraction of gold's own typical tick-level movement), every development cell flips significantly NEGATIVE (p=0.004-0.017); validation stays directionally positive at every delay but loses significance (p=0.56-0.83).

**Worst-case combined scenario (3-minute delay + $0.50 slippage) vs. baseline**:

| Block | Baseline mean | Worst-case mean | Degradation |
|---|---|---|---|
| Dev | +0.2015 | −0.2635 | 0.4650 pts/trade |
| Validation | +0.5782 | +0.1831 | 0.3951 pts/trade |

## 4. Interpretation

The edge is robust to TIMING degradation (a few minutes of latency) but sensitive to SLIPPAGE MAGNITUDE, particularly in the already-thinner-margin development block. This is consistent with, and sharpens rather than contradicts, the existing cost-sensitivity finding: it isolates which dimension of realistic execution friction actually matters (fill quality/slippage, not detection speed), directly informing what a live deployment needs to prioritize — a broker/venue with tight, reliable fills matters more here than fast signal-to-order latency.

## 5. Classification

Diagnostic/robustness work, not a re-test — `XAUUSD_ARLB1`'s own classification (PROMISING/EXPLORATORY) is unaffected. Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
