# PREREG v23.149: ODM1-T on days with a high-importance 10:00 NY release (overnight loop, angle 10)

**Written 2026-10-18 ~01:25 Kigali, before running.**

**Event:** any USD "high"-importance item in `data/econ_calendar/Economic_calendar_US.csv` (an investing.com calendar; only release timing is used, not values) whose listed time is 10:00 New York.
- The listed times are interpreted as Europe/Berlin time and converted with tz rules.
- Coverage is 2015-2024.

**Groups:** REL10 days vs OTHER days, among ODM1-T trades from 2015 to 2024.

**Prediction (one-sided): OTHER > REL10.** ODM1-T is usually still open at 10:00. A release then adds a volatility burst that can hit the 1R trail or reverse the opening flow.

**Sub-periods (coverage):** 2015-19, 2020-22, 2023-24.

**Pass:** OTHER − REL10 > 0 in all 3 sub-periods, and one-sided Welch p < .05.

**Reporting:** counted in the overnight family. Forward-only if it passes (a possible skip rule).

**No rescue.**
