# EDLH x bond state at 15:00 (mechanism probe; pre-registered 2026-10-02, before computing)

**Hypothesis:** if EDLH is tied to the 15:00 ET Treasury settlement, cross-asset (risk-parity / hedging) flows matter. The continuation should be larger when the day's bond move is the "safe-haven" mirror of the equity move (stocks down & bonds up, or stocks up & bonds down) than when stocks and bonds move together.

**Data:** MNQ 2020-2025 EDLH events (the v23.66 definition) and Dukascopy USTBOND CFD (broker quotes, sparse) open → 15:00 move.

**Test:** continuation (15:00 → 15:30, pt, gross) for MIRROR days vs SAME-direction days, with halves reported.
- Mechanism supported if MIRROR > SAME in both halves.
- Data-limited (the bond CFD is sparse): descriptive only.


## RESULT (2026-10-02, `scripts/edlh_bond_state.py`): mechanism prediction NOT supported
- MIRROR (stocks and bonds opposite, flight to safety) +8.8 pt (n=72; halves +15.5 / +2.5) vs SAME direction +19.8 (n=64; +13.3 / +24.2).
- MIRROR > SAME only in 2020-22. The safe-haven / Treasury-settlement cross-asset story is not supported (data-limited: sparse bond CFD).
- EDLH mechanism remains UNRESOLVED. Two plausible explanations (close hedging, bond-settlement cross-asset flows) have now failed their own predictions.
