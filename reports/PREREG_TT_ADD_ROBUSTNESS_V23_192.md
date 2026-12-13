# PRE-REGISTRATION v23.192: TT-ADD robustness, 2026 check and actual-order record

Written 2026-10-19, after the v23.191 PASS and before any of these numbers are computed.

**1. Neighbouring time gates (robustness, not selection).**
- Gates: 15 / 45 / 60 minutes after entry. The tested rule (30 minutes) is kept, whatever these show.
- Each gate gets its own equal-exposure base: 5% / (1 + era-A add rate).
- **ROBUST** if every neighbour has a median ≥ T-ADD 3.5% and ruin ≤ T-ADD + 1pp in both eras (backtest).
- Otherwise: **FRAGILE**, reported as such, and TT-ADD is downgraded to an observation.

**2. 2026 Jan-May descriptive check** (36 ODM1-T trades; v23.185 construction). Actual-order path from $200 for:
- ODM1-T 5%;
- T-ADD 3.5%;
- TT-ADD 4.0%.

**3. Actual-order year-by-year record**, both eras, same three rules:
- final balance;
- worst drop;
- longest losing streak.

Descriptive only.
