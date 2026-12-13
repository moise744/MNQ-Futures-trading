# PREREG v23.118: ODM1's natural horizon past the close (§10)

**Written 2026-10-14, before running.** ODM1 (frozen) earns about 2/3 of its gain by 11:00 (v23.107). Does the opening-auction move keep going after 15:59, or reverse?

## Setup
- **Entries:** frozen ODM1 days (|09:30 → 09:34| in the causal top tercile).
- **Data:** two eras, RTH prices only:
  - era A: USATECH CFD 2012-19;
  - era B: MNQ 2020-25, RTH cache (per-year roll-adjusted; year-boundary pairs dropped).

## Outcomes (all in ODM1's direction)
- **H1 gap:** 15:59 close (day d) → 09:30 open (day d+1).
- **H2 next RTH:** 09:30 → 15:59 on day d+1.
- **H3 combined:** 15:59 (d) → 15:59 (d+1).

## Pass (each test, Holm across 3)
- mean > 0 in all 4 sub-periods (12-15 / 16-19 / 20-22 / 23-25);
- Holm one-sided p < .05.

The trade versions pay 1.5 MNQ points (0.942 bp on the CFD) for each hold.

**Prediction:** none. The test is two-sided in spirit; continuation counts as a pass. A consistent reversal in all 4 periods is reported as a finding but is not a pass.

**No rescue.**
