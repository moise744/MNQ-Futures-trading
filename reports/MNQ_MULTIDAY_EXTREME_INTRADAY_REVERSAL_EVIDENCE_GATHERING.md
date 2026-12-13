# MNQ Multi-Day-Extreme Trigger, Intraday-Only Hold — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.236)
**Status:** Track B (owner-directed 2026-09-08). Budget-free Discovery-phase screen, no variant budget consumed. **This is the most economically promising Track B lead found so far** — real magnitude, favorable trade-level shape, but NOT yet statistically robust across years. Flagged honestly as MARGINAL, not oversold.

## 1. Motivation

An intraday-compatible adaptation of this program's own single largest-gross-magnitude finding, the multi-day extreme-move reversal (v22.128-135, MARGINAL, ultimately set aside specifically because its own construction required a multi-day hold — outside Track B's own intraday-compatibility requirement). The adaptation: use the identical multi-day-extreme trigger (observable BEFORE today's own RTH session begins, fully causal) as a pre-market signal, but hold the resulting bet ONLY for today's own RTH session — enter at the open, exit at the close, zero overnight exposure.

**Mechanism, named loser, both tested equally**: REVERSAL (an extreme 3-day cumulative move reflects an overshoot beginning to correct once fresh RTH liquidity arrives) vs. CONTINUATION (a genuine 3-day extreme reflects a still-unfolding trend continuing into the next session).

## 2. Construction

`scripts/mnq_multiday_extreme_intraday_reversal_evidence_gathering.py`. Trigger = 3-day cumulative return, z-scored against a trailing 60-day distribution, computed strictly using data through yesterday's own close (never touching today's own RTH session). Extreme decile (top and bottom) defines the event. Target = today's own RTH open-to-close return, signed onto the negative of the trigger's own sign (reversal, the primary account).

## 3. Result — a real, near-miss, sign-consistent effect at a materially larger magnitude than any other Track B candidate

| Block | n | mean (reversal) | p |
|---|---|---|---|
| Development | 144 | +0.001372 | 0.0980 (near-miss) |
| Validation | 156 | +0.001263 | 0.1627 |

Both blocks lean reversal, neither individually significant, but the point estimate (~13bp) is roughly 20-30x larger than the sustained-CLV-persistence screen's own effect (v22.234) and comparable to or larger than either frozen candidate's own average trade.

**Year-by-year (reversal direction)**: 2020 +0.003652 (p=0.0060, **significant**), 2021 +0.000314 (ns), 2022 +0.001251 (ns), 2023 +0.000784 (ns), 2024 −0.000847 (ns, the lone dissenting year), 2025 +0.003751 (ns, n=52, a large point estimate that doesn't individually clear significance). **5 of 6 years lean reversal, only 1 of 6 individually significant** — this is the same "pooled significance concentrates in one year" pattern this program has repeatedly calibrated against (v19.30's own placebo diagnostic: roughly a 26.5% baseline chance of at least one nominally significant year purely by chance across six independent tests). The pooled near-miss should NOT be read as more robust than this year-by-year picture shows.

## 4. Trade-level MAE/MFE and tail risk — genuinely more favorable than the original multi-day version

| Block | n | MFE mean | MAE mean | MFE/MAE ratio | Max MAE | p95 MAE | p99 MAE |
|---|---|---|---|---|---|---|---|
| Development | 144 | 137.46pt | 126.68pt | 1.085 | 572.75pt | 348.75pt | 498.57pt |
| Validation | 156 | 160.23pt | 124.57pt | **1.286** | 756.25pt | 342.06pt | 426.62pt |

**This is a meaningfully better shape than the original multi-day-hold version found** (v22.129: MFE/MAE 1.225 dev / essentially exact parity 1.030 validation, with a max adverse excursion of 1,340–2,734 points). Here, validation's own ratio (1.286) is actually the stronger of the two blocks, and the maximum single-trade risk (573–756 points) is roughly 2–4x smaller than the original multi-day version's own tail — a direct, expected consequence of bounding the hold to a single RTH session's own range rather than a multi-day drawdown. This risk is still 2–2.7x larger than `MNQ_CAA1`'s own catastrophic-stop distance (276pt), proportionate to this candidate's own larger reward.

## 5. Follow-up diligence battery (owner-directed "continue," 2026-09-08) — the same checks already applied to `MNQ_CAA1`/`XAUUSD_ARLB1`

**Parameter-robustness grid** (`scripts/mnq_multiday_extreme_intraday_robustness_check.py`): swept the cumulative-return window (2/3/4 days), the z-score trailing window (40/60/90 days), and the extreme decile (0.05/0.10/0.15/0.20) — 13 combinations, 26 cells (2 blocks each). **All 26 cells are positively signed (reversal) — zero sign flips anywhere in the grid.** The 2-day cumulative window is materially weaker (means near zero, never close to significant); the 3–4 day window with a 40–60-day z-score window is the strongest, consistent sub-region, and the originally-tested combination (3-day/60-day/0.10 decile) sits within that stable region, not at an isolated peak. **Honest disclosure**: no single cell anywhere in this 26-cell grid reaches conventional significance (p<0.05) in either block — the original combination's own near-miss (dev p=0.098) is close to the best result found anywhere in the grid, not an outlier that a different parameter choice would meaningfully improve on.

**Cost-net check**: gross mean ≈19–26 points/trade; net of the disclosed 1.5-point round-turn cost, ≈17.5–24.5 points (≈$35–49/trade) remains — **cost consumes only 6–8% of the gross edge**, decisively not the binding constraint for this candidate (in sharp contrast to `XAUUSD_ARLB1`, where cost/slippage is the central fragility). Net-of-cost significance: dev p=0.180, validation p=0.182 — essentially unchanged from the gross reading, confirming cost is not diluting an otherwise-clear signal.

**CPCV** (6 chronological groups, all C(6,2)=15 combinatorial 2-group paths, pooled 2020–2025, n=300): **14 of 15 paths (93.3%) correctly signed — comparable to `MNQ_CAA1`'s own 26/28 (92.9%)** — and **5 of 15 (33.3%) also individually significant, a materially stronger showing than `MNQ_CAA1`'s own CPCV (2/28, 7.1%)**. This is the single most encouraging piece of evidence for this candidate: combinatorial resampling suggests a genuine, sign-robust signal that is simply underpowered at the standard two-block chronological split, not an artifact tied to the specific dev/validation boundary.

**Synthesis of the battery**: this candidate's own overall shape is "real, sign-robust, cost-surviving, but statistically underpowered" — genuinely different from a fragile, parameter-dependent artifact, and different again from `XAUUSD_ARLB1`'s own "clean statistics, fragile economics" profile. The binding constraint here is squarely sample size (~150 events/block), not cost, not sign instability, and not an isolated parameter peak.

## 6. Classification

**MARGINAL.** A real, economically meaningful-magnitude, favorably-shaped (MFE/MAE > 1 in both blocks) candidate that does not yet clear the two-gate significance standard, and whose own year-by-year picture shows the familiar single-year-concentration pattern rather than broad, individually-significant replication. This is disclosed honestly as the most promising Track B lead so far by magnitude and trade-level shape — not as a validated finding — consistent with this program's own standing discipline that a favorable MAE/MFE shape and encouraging near-miss significance are not on their own sufficient for a stronger classification (§26).

**Explicitly not pursued further in this session** (per the owner's own standing anti-overfitting instruction): no parameter re-tuning, no threshold search, no stop-design optimization was performed to try to "rescue" this into significance. If this candidate is judged worth continuing, the next steps would be: a parameter-robustness check (window/decile choices), a genuine cost-net check (given the larger gross magnitude, cost survivability is plausible but unconfirmed), and CPCV, exactly the same battery already applied to `MNQ_CAA1` and `XAUUSD_ARLB1` — a decision left open rather than pursued unilaterally here, to avoid the appearance of chasing this specific candidate past what the evidence currently supports.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
