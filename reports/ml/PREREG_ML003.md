# PRE-REGISTRATION ML-003: does the P1 meta-model add anything beyond the ODM1 rule?

Written 2026-11-04, before any result. Diligence on the only consistent ML-002 signal: P1 (trade at 09:35 in the direction of the 09:30-09:34 move) at $60 and $120 risk (2R target, stop-first, time barrier 15:59; same labels, features, models and threshold rule as ML-002; `engine/ml/pipeline.py` reuses the ML-002 code unchanged).

**Disclosure:** the $60/$120 P1 cells were chosen after seeing ML-002, and P1 overlaps the ODM1 family (2026 opened). This is a diligence test with a stricter bar, not a confirmation. Trials carry forward (ML-002 240 + this run).

## Comparisons (each in both directions, A→B and B→A, at $60 and $120: 4 cells per model)
- **ODM1 rule:** take P1 only on ODM1 days (|opening move| above the causal 2/3 quantile).
- **OPEN-ONLY model:** the same model class trained on just `open5` and `open5_rank` (the information ODM1 uses).
- **FULL model:** all 26 features (as in ML-002).
- **Within-ODM1:** among ODM1 days only, the FULL model's selection vs taking every ODM1 day.
- **Outside-ODM1:** non-ODM1 days that the FULL model selects (does it find value that ODM1 ignores?).

## Diagnostics
- Feature importance in the training era: permutation importance (the drop in out-of-fold Spearman IC between prediction and net R when a feature is shuffled, 5 repeats) and single-feature IC (SFI), for GBM.
- CPCV within each era (6 groups, 2 test groups, 15 splits, purge + 1-session embargo): FULL-model selection mean net R minus the unfiltered mean, per split. Report the share of splits > 0, and the share where FULL beats the ODM1 rule.

## Bar: "the ML filter adds something beyond ODM1" (all must hold, for the better model class)
1. FULL net R per trade > the ODM1 rule's net R in all 4 cells.
2. FULL > OPEN-ONLY in at least 3 of 4 cells.
3. Within-ODM1 selection > all ODM1 days in both directions (at both risks).
4. CPCV: FULL beats unfiltered in ≥ 80% of splits in both eras.

If it fails, the conclusion is that ML is rediscovering ODM1 and ODM1-T stays the simpler candidate (§4.12, unnecessary complexity). No rescue.
