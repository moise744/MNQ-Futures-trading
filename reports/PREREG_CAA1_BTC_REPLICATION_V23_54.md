# CAA1 mechanism replication on Bitcoin perpetual futures (pre-registered 2026-10-02, before fetching or computing)

**Purpose.** A research-only check of whether CAA1's MECHANISM (heavy volume at a known prior-day extreme that holds → short-term continuation) exists outside MNQ 2020-25.
- Owner OK given 2026-10-02 ("do and do well", in reply to the plan that listed it). **Not a trading plan.**
- A BTC result is evidence about the mechanism's generality, never evidence for MNQ itself (§3).

**Data.** Binance USDⓈ-M BTCUSDT perpetual, 1-minute klines with exchange volume (fapi.binance.com), 2020-01 → 2025-12, 24/7. "Day" = UTC calendar day.

**Construction (CAA1 core, the parameters copied from MNQ, nothing re-tuned):**
- prior UTC-day high/low;
- tolerance 0.10 × prior-day range;
- vol_ratio = bar volume / mean over the prior 20 × 1440 bars;
- heavy = vol_ratio ≥ the 2/3 quantile over the prior 40 × 1440 bars (causal);
- first test per side per day; continuation; exit 15 bars later.
- **No overnight filter** (24/7 market: no clean analogue). Disclosed. This makes it the unfiltered core, like MNQ's registered Trial #1.

**Costs:** gross reported, and net at 6 bp round trip (between maker and taker fees; disclosed assumption).

**Tests (family of 2):**
- **B1:** mean net > 0 (one-sided t-test, α .05), plus both halves (2020-22 / 2023-25) positive.
- **B2 (the mechanism test):** REAL mean > each placebo with the levels shifted by ±0.25 and ±0.5 of the prior range, in both halves.
- **Mechanism replicates** = B2 passes (the level matters) with REAL gross > 0. B1 is economic and secondary.


## RESULT (2026-10-02, `scripts/caa1_btc_replication.py`; Binance monthly archives 2020-01..2025-12; table `reports/CAA1_BTC_REPLICATION_RESULTS.md`): does NOT replicate
- REAL: n=2,265, gross **+0.33 bp** (net -5.67 at 6 bp), win 43%; halves -0.78 / +1.37; years -5.0, +0.3, +1.5, +1.6, +0.5, +2.0.
- Placebos (levels shifted -0.5/-0.25/+0.25/+0.5 x range): -1.25 / -0.58 / -0.16 / -0.99. REAL beats all of them overall and in 2020-22, but NOT in 2023-25 (the +0.25 shift +1.56 > REAL +1.37).
- **B2 FAIL** (narrowly). **B1 FAIL** (economically nil).
- Side asymmetry reversed: BTC LONG +3.16 / SHORT -2.87 bp, vs MNQ where SHORT is strong.
- **Reading:** at most a faint level effect (about +1 bp vs placebos) on BTC, far smaller than MNQ's (about +3.5 bp equivalent, and every MNQ placebo negative), and it does not survive the both-halves bar.
- Mechanistic caveat (disclosed, not a rescue): BTC has no session close/open. A "prior UTC day" extreme is a weaker focal point than an exchange RTH high/low, so a null here does not falsify CAA1 on MNQ.
- But it means **no external replication exists**. CAA1 remains an MNQ-2020-25 phenomenon with strong internal (placebo) support only.
