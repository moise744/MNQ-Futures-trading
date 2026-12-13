# EDLH replication on the S&P 500 CFD (Dukascopy USA500, 2020-2025) (pre-registered 2026-10-02, before computing)

The same frozen EDLH construction (causal top-decile |open → T| / 20-day mean; continue T → T+30), on USA500IDXUSD RTH.
- Windows T = 14:30 and 15:00 (placebo + real).
- Evidence about generality only (the same period as MNQ discovery, a correlated instrument, so it is NOT an independent confirmation).

**Replicates if:** the 15:00 continuation > 0 in both halves (2020-22, 2023-25) AND 15:00 > 14:30 in both halves.


## RESULT (2026-10-02, `scripts/edlh_spx_replication.py`): REPLICATES on the S&P CFD
- 15:00 continuation: +6.71 bp (2020-22, n=62), +4.02 bp (2023-25, n=81).
- 14:30 placebo: +0.97 / -1.03.
- 15:00 > 14:30 in both halves.
- The same clock-specific shape appears on the S&P: generality evidence (not independent of the MNQ period).
