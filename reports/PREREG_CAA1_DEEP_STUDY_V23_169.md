# PREREG v23.169: CAA1 deep study (owner: "study CAA1, all angles"): new angles only

**Written 2026-10-18, before running.** CAA1 is frozen (rule card v23.48 / v23.50). Already studied, so not repeated:
- the parameter grid (v23.41);
- about 100 exits (v22, v23.49);
- order placement (v23.50);
- minute-level entry delay (v23.55);
- 25 anatomy features (v23.52);
- placebo levels (v23.53);
- regimes (v23.48);
- the overnight-level and round-number versions;
- bar-based VPIN;
- repeat tests;
- replications on BTC, FX and gold.

## C1: profit concentration (descriptive; 2020-25 limit-entry log)
- Share of total P&L from the top 5% and 10% of trades.
- Mean without the best 5 / 10.
- Longest stretch without a new equity high (trades and days).
- Win/loss size.

## C2: second-resolution execution realism (descriptive; MBO 1-second trade-price panel; owner decision v23.129 allows the owned MBO data)
- **Signals:** the frozen filtered CAA1 events in 2020 (corpus) and 2026 Jan-May (the v22.483 replay pipeline; the same roll guard). The decision time is the end of the signal bar (bar open + 60 s).
- **Raw prices only:** the signal-bar close = the last trade price in the panel at or before the decision second.
- **Ideal reference:** enter at the signal-bar close, exit at the last trade 15 minutes (900 s) later. This matches the minute engine's market-entry construction.
- **Market entry at delay Δ** ∈ {1, 2, 5, 10, 20, 30, 60} s: fill at the first traded price at or after decision + Δ; exit 900 s after the fill; cost 1.5 pt.
- **Limit 1 tick better** (the v23.50 spec): fills at the first second within 60 s whose last trade is ≥ 1 tick through the limit; exit 900 s later; cost 1.10 pt.
  - Disclosed: the panel stores only the last trade per second, so fills are undercounted. This is a conservative fill model.
- Reported: the mean net per signal for each method, the fill rate, and the decay curve.
- **Reading rule (fixed now):** the "edge-carrying latency" is the largest Δ whose mean net stays ≥ 50% of the Δ = 1 s value in both years. If even Δ = 1 s is ≤ 0 in both years, CAA1 is flagged EXECUTION-LIMITED at retail latency.

## C3: order flow at the touch (new MBO family "CAA1-OF"; discovery 2020, 2026 sealed one-shot)
- **Events:** **unfiltered** CAA1 absorption tests (the frozen detection, without the overnight filter) for power, on 2020 RTH.
- **Feature F:** aggressor imbalance during the signal bar, (buyer-initiated − seller-initiated volume) / total, signed by the trade direction. +1 means aggressors pushed in the continuation direction.
- **Outcome:** ideal 15-minute gross in the trade direction (C2's reference).
- **Hypothesis (two-sided):**
  - aggressor-driven tests continue (F > 0 better), **or**
  - absorbed aggression reverses (F > 0 worse).
- **Discovery PASS (2020):** Spearman |rho(F, outcome)| with two-sided p < .05, **and** the top-minus-bottom tercile difference has the same sign in both halves of 2020 (Jan-Jun, Jul-Dec).
- **If it passes:** freeze the sign and a tercile rule (trade only the favourable tercile). Run one shot on **2026 Jan-May unfiltered events** (the MBO fields are sealed for this family). Pass there = the favourable tercile's mean gross > the other two terciles', with one-sided p < .10 (low power, disclosed). Forward data are still needed.
- **If discovery fails:** NULL; 2026 untouched.

**No rescue. CAA1 itself is not changed by C1-C2. C3 could only become a new candidate (CAA1-OF), never a silent rule change.**
