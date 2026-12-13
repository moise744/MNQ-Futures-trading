# MNQ_CAA1: Overnight-Range Entry Filter — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.206)
**Status:** Stage 2 (entry-mechanism) work on an already-registered Trial #1 candidate (`MNQ_CAA1`). Not a new hypothesis. No variant budget consumed (MNQ-OHLC ledger unaffected, 3/60 used).

## 1. Motivation

A genuinely new conditioning of `MNQ_CAA1` (continuation-after-absorption) using the overnight-range magnitude classifier (v22.185, PROMISING/EXPLORATORY) — a variable that did not exist during the candidate's own original five conditioning attempts (v22.19 clustering-ratio level, v22.20 acceleration, v22.21 GEX regime, plus two more), so this is genuinely new ground, not a re-run of already-closed work. Not a rescue attempt (Part I §12) — `MNQ_CAA1` remains PROMISING/EXPLORATORY on its own already-established record regardless of this result; this asks whether the candidate's own edge concentrates in a particular overnight-volatility regime, a legitimate Stage 2 entry-mechanism question per Part II §II.2.

**Mechanism, named loser, both tested equally**: HIGH-OVERNIGHT-RANGE (a day following an unusually active overnight session may see different RTH absorption dynamics) vs. LOW-OVERNIGHT-RANGE (a quiet overnight session may precede calmer, more orderly RTH absorption events) — no direction assumed in advance.

## 2. Construction

`scripts/mnq_caa1_overnight_range_conditioning_evidence_gathering.py`. Reuses `MNQ_CAA1`'s own identical, frozen event population (`find_absorption_tests`) verbatim; conditions on the overnight-range ratio (v22.185's own construction) for the absorption event's own trading day; events split into within-block overnight-range terciles.

## 3. Result — a genuine, decisive two-gate pass

| Block | Group | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Development | High overnight-range | 230 | −0.000039 (p=0.800) | −0.000092 (p=0.978) | +0.000026 (p=0.659) |
| Development | Low overnight-range | 230 | +0.000233 (p=0.419) | **+0.000472 (p=0.0007)** | **+0.000612 (p=0.0000)** |
| Validation | High overnight-range | 232 | −0.000197 (p=0.119) | −0.000180 (p=0.266) | −0.000120 (p=0.540) |
| Validation | Low overnight-range | 232 | **+0.000189 (p=0.0060)** | **+0.000333 (p=0.0053)** | **+0.000356 (p=0.0020)** |

**The LOW-overnight-range subgroup clears the full two-gate standard at both 10m and 15m — both blocks independently significant, same sign.** The HIGH-overnight-range subgroup shows no edge in either block (near-zero, inconsistently signed). This is a genuine discrimination, not merely a directional lean.

## 4. Trade-level MAE/MFE and realistic-cost check (15-minute horizon)

`scripts/mnq_caa1_overnight_range_mae_mfe_evidence_gathering.py`, net of the disclosed 1.5-point round-turn cost:

| Block | n | MFE mean | MAE mean | MFE/MAE ratio | Gross mean | Net mean | Gross p | Net p |
|---|---|---|---|---|---|---|---|---|
| Development | 230 | 35.007 pt | 23.985 pt | **1.460** | +8.990 pt | +7.490 pt | 0.0000 | **0.0140 (SIG)** |
| Validation | 232 | 36.592 pt | 26.876 pt | **1.361** | +7.493 pt | +5.993 pt | 0.0007 | **0.0047 (SIG)** |

**This is a materially stronger showing than `MNQ_CAA1`'s own unconditioned cost check (v22.10)**, where net-of-cost significance was cleared only at the pooled level, never in either block individually. The filtered subgroup's own MFE/MAE ratio (1.36–1.46) is also more favorable than the unconditioned candidate's own (1.09–1.14, v22.7).

## 5. Year-by-year replication (15-minute horizon)

| Year | n | mean_signed | p |
|---|---|---|---|
| 2020 | 70 | +0.000382 | 0.613 |
| 2021 | 79 | +0.000347 | **0.0080** |
| 2022 | 83 | +0.000763 | **0.0000** |
| 2023 | 82 | +0.000024 | 0.474 |
| 2024 | 73 | +0.000369 | **0.0020** |
| 2025 | 78 | +0.000598 | **0.0000** |

**6 of 6 years lean continuation, no dissent, 4 of 6 individually significant.**

## 6. Classification and interpretation

This is a genuine, well-corroborated **entry filter improvement to `MNQ_CAA1`**, per Part II §II.2's own standard for when an entry mechanism earns its own place: it (1) has a stated, plausible reason (calmer overnight conditions plausibly precede more orderly, informative RTH absorption events), (2) clears the two-gate standard the unconditioned candidate's own net-of-cost check could not clear individually, (3) improves the trade-level MAE/MFE profile, and (4) replicates cleanly across 6/6 years. `MNQ_CAA1`'s own base classification (PROMISING/EXPLORATORY) is unchanged — this is Stage 2 execution refinement on an already-registered Trial #1, not a new hypothesis, and consumes no additional variant budget. Not yet formally re-registered as a filtered variant; presented as a strong candidate for the owner's own consideration should further formal work on `MNQ_CAA1` be authorized (e.g., a parameter-robustness check on the range-tercile threshold, or incorporating this filter into the standing Stage 2 execution design alongside the already-adopted 15-minute time exit and catastrophic stop, v22.33).

## 7. Addendum: parameter-robustness check (v22.207)

`scripts/mnq_caa1_overnight_range_filter_robustness_check.py`. Swept the bottom-cutoff threshold across {25%, 33% (original), 40%, 50%} — 8 cells (4 cutoffs × 2 blocks), 15-minute horizon:

| Cutoff | Development | Validation |
|---|---|---|
| Bottom 25% | n=173, mean=+0.000737, **p=0.0007** | n=174, mean=+0.000299, **p=0.0007** |
| Bottom 33% (original) | n=230, mean=+0.000612, **p=0.0000** | n=232, mean=+0.000356, **p=0.0020** |
| Bottom 40% | n=276, mean=+0.000518, **p=0.0000** | n=279, mean=+0.000326, **p=0.0047** |
| Bottom 50% | n=345, mean=+0.000419, **p=0.0033** | n=349, mean=+0.000277, **p=0.0100** |

**All 8 cells are significant, same sign (continuation), across the entire tested range from the bottom quartile through the bottom half** — a clean, decisive pass of the threshold-artifact-risk check. The effect size decays gradually and monotonically as the cutoff widens (as expected — a looser filter admits progressively less-selected days) but never loses significance even at the bottom-half cutoff. The original tercile choice sits comfortably within a stable region, not an isolated peak.

## 8. Final classification

This robustness result, combined with the two-gate pass (§3), the favorable and cost-confirmed MAE/MFE (§4), and the clean 6/6-year replication (§5), makes the overnight-range entry filter one of the most thoroughly-corroborated Stage 2 refinements this program has produced — comparable in evidentiary completeness to the diligence batteries behind `MNQ_CAA1` and `MNQ_SMBR1` themselves at their own equivalent stage. `MNQ_CAA1`'s own base classification (PROMISING/EXPLORATORY) remains unchanged; this filter stands as a strong, ready-to-consider candidate for formal re-registration or incorporation into the standing execution design, pending owner authorization.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Stage 2 work on an already-registered Stage 1 trial.
