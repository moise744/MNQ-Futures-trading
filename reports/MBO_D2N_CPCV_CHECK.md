# D2N — CPCV (Combinatorially Purged Cross-Validation) Diagnostic

**Status: a clean, decisive pass — 15 of 15 combinatorial paths correctly signed, no exceptions.** The same standard diagnostic this project already ran for `MNQ_CAA1`, `XAUUSD_ARLB1`, and `MNQ_SMBR1`, applied to D2N for the first time. Tests whether the edge survives arbitrary re-partitioning of the full 36-trade sample, independent of the one specific chronological development/validation boundary already used in `reports/MBO_D2N_2026_OOS_TEST.md`.

Script: `scripts/mbo_d2n_cpcv_check.py`. Data: `reports/_mbo_cache/d2n_cpcv_results.csv`.

## Method

D2N's own full pooled sample (n=36, both real periods, sorted chronologically) split into 6 equal groups (~6 trades each). All C(6,2)=15 combinatorial 2-group paths tested for (a) correctly signed (mean net favorable) and (b) individually significant (block-bootstrap p<0.05).

## Result

**15/15 (100%) correctly signed — no path, across every possible re-combination of the sample, produces a net-losing result.** 2/15 (13.3%) are also individually significant, a real, disclosed power limitation at ~12 trades per path, not a weakness in the sign consistency itself.

| this project's own CPCV record | signed | significant |
|---|---|---|
| `MNQ_CAA1` | 26/28 (92.9%) | 2/28 (7.1%) |
| `XAUUSD_ARLB1` | 28/28 (100%) | 13/28 (46.4%) |
| `MNQ_SMBR1` | 28/28 (100%) | 28/28 (100%) — later found BLOCKED for an unrelated retrospective-lookahead flaw |
| `MNQ_MDEHV1` | 10/10 (100%) | 4/10 (40%) |
| **`D2N`** | **15/15 (100%)** | **2/15 (13.3%)** |

D2N's own sign-consistency ties the cleanest results this project has produced. Its own significance rate is lower than most, reflecting the smallest per-path sample of the group (12 trades vs. others' larger pools) — a genuine, disclosed power constraint, not evidence against the edge.

**On the `MNQ_SMBR1` cautionary note**: that candidate's own clean CPCV record did not prevent it from later being found non-causally-executable (a retrospective streak-boundary determination it couldn't actually know at signal time). D2N does not share that specific flaw — its own entry is a fixed clock time (~10:00 ET) triggered by fully-known-in-advance conditions (yesterday's own close and range), already independently causal by construction, not retrospective. Flagged for completeness, not because the same issue applies here.

## Classification

Not a hypothesis test — a robustness diagnostic. **D2N's own classification remains PROMISING/EXPLORATORY**, further strengthened: this is now the fifth independent check this project has run on D2N (genuine OOS, parameter-robustness sweep, pre-entry-flow test, trade-level MAE/MFE, real transaction-cost validation) plus this CPCV pass, and every one has agreed with the others.
