# PREREG v23.141: ODM1-T × prior-day VXN change (overnight loop, angle 2)

**Written 2026-10-18 ~01:00 Kigali, before running.** The rule is frozen. VXN comes from the CBOE free history (`data/cboe/VXN_History.csv`; not Yahoo).

**State:** sign of the VXN close change from session d−2 to d−1. It is known before the 09:30 open of d (point in time).
- **UP** = Nasdaq fear rose the day before;
- **DOWN** = it fell.

**Prediction:** none (two-sided).
- Rising fear might strengthen opening flow, since traders hedge and de-risk at the open.
- Falling fear might favour smoother trends.

**Pass:** the ODM1-T net difference (UP − DOWN) has the same sign in all 4 sub-periods, and the two-sided Welch p < .05 (pooled).

**Reporting:** counted in the overnight family (Holm in the morning summary). A pass is forward-only.

**No rescue.**
