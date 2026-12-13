# EDLH mechanism test: WHEN does the continuation happen? (pre-registered 2026-10-02, before computing)

**Mechanism claim (v23.65):** leveraged-ETF rebalancing and dealer hedging into the close. Both are concentrated in the last ~30 minutes (MOC flows).

**Prediction:** on EDLH days (the same causal definition), the continuation in 15:30 → 15:59 (H2) ≥ the continuation in 15:00 → 15:30 (H1), in both eras.

**Falsifier:** if H1 carries the effect and H2 is about 0 or negative, the "close-hedging" mechanism is NOT supported. EDLH then becomes MECHANISM UNRESOLVED and needs two sealed confirmations.

**Reported:** gross continuation in bp for H1 and H2, by sub-period (2012-15, 2016-19, 2020-22, 2023-25).


## RESULT (2026-10-02, `scripts/edlh_mechanism_timing.py`): mechanism prediction NOT supported
- Gross continuation (bp), 15:00-15:30 (H1) vs 15:30-15:59 (H2):
  - 2012-15 3.0 / 2.1; 2016-19 2.1 / 4.8; 2020-22 11.1 / -6.5; 2023-25 7.1 / 0.5;
  - all 5.1 / 1.0.
- H1 carries the effect in 3 of 4 sub-periods. H2 is about 0 overall and negative in 2020-22.
- **Reading:** the continuation happens in the 15:00-15:30 window, BEFORE the MOC/LETF rebalancing window. The close-hedging story is not supported as the main driver. EDLH -> **MECHANISM UNRESOLVED** (anomaly rule: two sealed confirmations, or alpha <= .01 on one). A plausible alternative to investigate later: the 15:00 bond-market close / afternoon institutional flows. Not adopted.
