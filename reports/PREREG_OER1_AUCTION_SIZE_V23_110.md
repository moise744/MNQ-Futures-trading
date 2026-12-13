# PREREG v23.110: OER1 mechanism probe: are reversals larger after big closing auctions?

**Written 2026-10-12, before running.** Descriptive mechanism test; OER1 (v23.99) frozen; data MNQ 2020-25 (OER1 trades file).

**Prediction:** if OER1 is the overnight undoing of closing-auction pressure, its per-trade result should be **larger** on nights after unusually big closing auctions.

**Big-auction days (calendar-defined, known in advance):**
- **ME:** the last trading day of each month;
- **QE:** the last trading day of March, June, September and December;
- **QW:** quad witching = the third Friday of March, June, September and December (index rebalances, futures and options expiry);
- **RR:** the Russell reconstitution day = the last Friday of June (2020-2025; the Russell recon date convention);
- **BIG** = the union of all of the above.

**Statistic:** OER1 mean net pt on BIG nights vs other nights (Welch t), plus each sub-group descriptively.

**Support:** BIG > other in both halves (2020-22, 2023-25). Small n; descriptive only. No rule change.
