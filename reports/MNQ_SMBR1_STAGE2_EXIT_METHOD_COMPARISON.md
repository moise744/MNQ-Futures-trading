# MNQ_SMBR1 — Stage 2: Exit Method Comparison

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.96)
**Status:** Stage 2 strategy-engineering work (Part II §II.9) on the formally-registered `MNQ_SMBR1` (Trial #2, MNQ-OHLC ledger). Not a new formal trial — no variant budget consumed.
**Script:** `scripts/mnq_smbr1_stage2_exit_comparison.py`

## 1. Method

Mirrors the exact methodology already applied to `MNQ_CAA1` (v22.15): the stop distance is derived from the DEVELOPMENT block's own 15-minute MAE distribution ONLY (75th percentile), frozen, then applied unchanged to validation — the same two-gate discipline already used for the entry construction itself. Two exit methods compared head-to-head (Part II §II.2): (A) the baseline fixed 15-minute time exit used throughout Stage 1; (B) the derived stop, with the same time exit as a backstop.

## 2. Derived stop

Development block's own 15-minute MAE distribution (n=8,190): median 10.00 points, p75 22.25 points, p90 41.00 points, **max 556.25 points**. Frozen stop distance = 22.25 points (the 75th percentile).

## 3. Results

| Block | Method | n | net mean | p | win rate | net median |
|---|---|---|---|---|---|---|
| Dev | A — baseline (no stop) | 8,190 | +3.670 pt | 0.0000 | 54.0% | +2.000 |
| Dev | B — stop 22.25pt + time backstop | 8,190 | **+4.286 pt** | 0.0000 | 50.1% | +0.250 |
| Val | A — baseline (no stop) | 7,651 | +3.413 pt | 0.0000 | 54.3% | +2.250 |
| Val | B — stop 22.25pt + time backstop | 7,651 | **+4.432 pt** | 0.0000 | 49.5% | −0.250 |

Stopped-out rate: 25.1% (dev), 28.0% (validation).

### Worst-case single-trade loss (net of cost)

| Block | Method A worst case | Method B worst case |
|---|---|---|
| Dev | −461.75 pt | **−23.75 pt** |
| Val | −659.50 pt | **−23.75 pt** |

## 4. Interpretation

**A genuinely different, and cleaner, Stage 2 result than `MNQ_CAA1`'s own** — there, every tested stop (a fixed-percentile stop, a structural stop) hurt expectancy, and only a catastrophic-only stop set far outside normal variation left expectancy unchanged while capping tail risk. Here, **the derived 75th-percentile stop IMPROVES mean expectancy in BOTH blocks** (dev +3.670→+4.286pt; validation +3.413→+4.432pt) while simultaneously capping the worst-case single-trade loss by roughly 20-28× (dev −461.75→−23.75pt; validation −659.50→−23.75pt) — a rare case where a single design choice improves both average outcome and tail risk together, rather than trading one for the other.

**The cost, honestly disclosed**: win rate falls (54.0%→50.1% dev; 54.3%→49.5% validation) and the net median trade weakens, even turning slightly negative in validation (+2.250→−0.250) — consistent with this candidate's own favorable MFE/MAE shape (1.55 dev/1.46 val): a meaningful share of trades experience a large adverse excursion before ultimately recovering to a modest profit by the 15-minute mark, and the stop correctly identifies and caps the minority of trades that do NOT recover, at the cost of also capping some that would have. Given the mean (not the median) is the correct criterion for expected value under repeated betting, and both methods remain decisively significant in both blocks regardless, **this reads as a genuine improvement, not merely a different trade-off**.

Both methods stay statistically significant throughout — this Stage 2 work refines, rather than rescues, an already-validated Stage 1 mechanism (Part II §II.2's own edge-before-entry-mechanism-before-execution sequencing).

## 5. Concurrent-exposure check — a materially different picture than `MNQ_CAA1`

`MNQ_CAA1`'s own overlap check (v22.18) found concurrent exposure was rare (~0.7-1.3% of events) and, where it occurred, always opposite-direction (offsetting, not compounding) — so a naive "1 contract per signal" sizing convention was safe there. **This candidate's own much higher event frequency (~7-10/RTH day) produces a materially different result, disclosed honestly rather than assumed away:**

- **Over half of all events overlap with at least one adjacent event** within the 15-minute holding window (55.1% dev, 52.0% validation) — a sweep-line analysis of the full event stream.
- Of pairwise overlaps, only about half are opposite-direction (52.6-52.8%, offsetting); **the remainder (47.2-47.4%) are SAME-direction, meaning genuine stacked exposure, not merely coincidental timing.**
- **Maximum concurrent SAME-direction open positions at any single instant: 3** (both long and short, in both blocks). Maximum total open positions (both directions combined): 4.

**This means a naive "1 contract per signal" sizing convention understates real worst-case risk by up to 3×.** The genuine worst-case aggregate loss, if three concurrent same-direction positions all hit their own stops together (a realistic scenario, since concurrent same-direction signals plausibly share a common underlying adverse move), is 3 × $47.50 = **$142.50**, not the $47.50 a single-position view would suggest.

## 6. Position sizing (revised for concurrent exposure)

| Basis | Max loss | Implied account at 1% risk |
|---|---|---|
| Single position (naive, does NOT account for stacking) | $47.50 | $4,750 |
| **Worst-case 3-position concurrent stack (the genuine basis)** | **$142.50** | **$14,250** |

**Standing convention adopted, disclosed as engineering judgment (Part VI), not evidence**: size against the $142.50 worst-case concurrent-stack basis (≈$14,250 implied account at 1% risk), not the single-position figure — sizing against the single-position basis alone would understate real tail risk under this candidate's own genuine, disclosed overlap pattern. An explicit position-limit cap (e.g., never allow a 4th same-direction position to open once 3 are already live) is a reasonable alternative or complement, not implemented here.

## 7. Standing convention

**Recommended for adoption**: the 75th-percentile derived stop (22.25 points) with the 15-minute time exit as backstop, sized against the $142.50 worst-case 3-position concurrent-stack basis (≈$14,250 implied account at 1% risk per the stack, not per signal). This is a more capital-efficient profile than `MNQ_CAA1`'s own (≈$55,200/contract against its own catastrophic-stop basis), even after accounting for this candidate's own genuine concurrent-exposure risk.

`MNQ_SMBR1`'s own Stage 1 classification (PROMISING/EXPLORATORY) is unaffected — this is Stage 2 execution/risk engineering, not a re-test of the mechanism.

Full pytest suite reconfirmed 270 passed. No variant budget consumed — Stage 2 work on an already-registered Stage 1 trial.
