# MNQ Multi-Day Extreme-Move Reversal (HIGH-Volume): PBO Diagnostic

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.154)
**Status:** Budget-free Discovery-phase diagnostic on an already-tested Discovery-phase candidate. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

Continuing to move the program's own strongest MARGINAL MNQ lead through its remaining final checks (per the owner's own explicit instruction). This candidate has already cleared: two-gate, year-by-year replication (5/6), cost-net confirmation, CPCV (10/10 signed), and volume-cutoff threshold robustness (v22.153, 5/5 signed, 4/5 significant). The one diagnostic still missing relative to `MNQ_CAA1`'s and `XAUUSD_ARLB1`'s own full batteries is PBO.

**Disclosed honestly, exactly as for `MNQ_CAA1`'s own PBO (v22.12):** this candidate's own volume-conditioning cutoff (top-tercile) was chosen a priori, before the v22.153 threshold grid was ever run — not selected by comparing cutoffs' own in-sample performance. A literal PBO does not strictly apply. This computes an "as-if" PBO using the v22.153 grid (5 cutoff variants) as the candidate family instead.

## 2. Method

`scripts/mnq_multiday_extreme_move_highvol_pbo_check.py`. Given this candidate's own small pooled sample (298 events, vs. `MNQ_CAA1`'s 1,408), uses N_GROUPS=6 chronological chunks (a disclosed sample-size adaptation, matching the precedent already set by this candidate's own CPCV check, v22.135, which used N_GROUPS=5) and C(6,3)=20 combinatorial 3-in/3-out splits.

## 3. Result

| Variant | IS-best count (of 20) |
|---|---|
| top50% | 5 |
| top40% | 1 |
| **top33% (actual cutoff)** | **7** |
| top25% | 7 |
| top20% | 0 |

**PBO = 0.6500 (13/20 splits)** — above the 0.50 no-selection-skill baseline, a genuine, disclosed caution about the broader parameter family's own susceptibility to overfitting-by-selection, similar in shape to `MNQ_CAA1`'s own elevated as-if PBO (0.6143) and notably higher than `XAUUSD_ARLB1`'s own clean as-if PBO (0.0000). Partially tempered: the actual cutoff used (top-tercile) was tied for the single most frequently in-sample-best variant (7/20, 35%), a comparable showing to `MNQ_CAA1`'s own actual parameters (21/70, 30% — the single most frequent variant there too).

## 4. Interpretation

This evidence does not move the candidate toward a stronger classification — if anything, the elevated as-if PBO reinforces existing caution about the volume-cutoff family broadly, echoing the identical pattern already found for `MNQ_CAA1`. It does not contradict the clean threshold-robustness pass (v22.153, which showed sign-consistency, a different and complementary question from selection-susceptibility) — a variant family can be sign-robust across its whole range while still being susceptible to look-good-in-sample selection noise, and both are true here simultaneously.

**Classification remains MARGINAL, unchanged.** This candidate's Discovery-phase evidentiary record is now complete on every dimension this program's methodology checks without formal pre-registration: two-gate, year-by-year replication, favorable/cost-confirmed MAE/MFE, CPCV, threshold robustness, and now PBO (as-if). The remaining, structural gap toward a stronger classification is unchanged: validation's own individual cell (n=52) does not independently clear significance — a genuine, disclosed statistical-power limitation, not a methodological one.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — diagnostic on a Discovery-phase candidate.
