# PREREG v23.180: four strategies on one $200 account vs ODM1-T alone (tactics loop, tick 6; DESCRIPTIVE, owner prefers standalone)

**Written 2026-10-19 00:55 Kigali, before running.**

**Data:** daily $ per micro, 2020-25, for ODM1-T, NQES1, CAA1 and OER1 (`reports/book_daily_2020_2025.csv`, v23.164). In-sample only, so this is descriptive.

**Unit per strategy:** its average losing trade-day ($), so a typical losing day = −1 unit (ODM1-T's unit is then close to its 1R).

**Schemes** (risk fraction of current equity per unit, compounding daily):
- **ODM1-T alone:** 5%;
- **BOOK-A:** 4 strategies at 2.5% each;
- **BOOK-B:** 4 strategies at 1.25% each;
- **BOOK-C:** ODM1-T 5% + the other three at 1.25%.

**Report:** 36-month bootstrap (whole months) from $200: median, 10% worst / best, P(end < $200), P(≤ $50), winning months; actual-order final equity.

No pass rule (descriptive). Engineering only.
