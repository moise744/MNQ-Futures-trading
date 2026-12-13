# PREREG v23.100: OER1 diligence battery (rule frozen; descriptive)

**Written 2026-10-11, before running.** The owner asked to dive deep into OER1.

**OER1 is frozen** (v23.99): fade the 15:29 → 15:59 return when it is in the causal top/bottom tercile (prior 250 nights); enter at the 16:00 open; exit at the next 09:30 open; cost 2.0 points.

**Nothing below changes OER1.** Any variant that looks better is recorded as a NEW candidate, needing forward (S1) data, because S2 is already used.

**Data:** MNQ 24-hour 1-minute bars, 2020-2025 (discovery, inspected). 2026 S2 is not used again.

## D1 Robustness (is it one lucky setting?)
A grid of neighbouring choices; each cell reports net pt per night in 2020-22 and 2023-25:
- signal window: last 15 / 30 / 45 / 60 minutes before 15:59;
- extremes: terciles / quartiles / quintiles (causal);
- entry: 16:00 / 16:05 / 16:15 open;
- exit: next 03:00 / 06:00 / 08:00 / 09:30 open.

**Pass:** ≥ 70% of cells positive in both halves, and OER1 not an isolated peak.

## D2 Placebos (where should it vanish?)
1. Same nights, random direction (1,000 runs).
2. Earlier signal windows: 13:59 → 14:29 and 14:29 → 14:59 (same rule otherwise).
3. Lagged signal: the PREVIOUS day's last half hour.
4. Close-auction split: 15:29 → 15:49 vs 15:50 → 15:59 (descriptive: which part carries it).

**Pass:** the real rule beats the random 95th percentile; placebos 2-3 are clearly weaker.

## D3 Path risk
- Overnight maximum adverse/favourable excursion (MAE/MFE) between 16:00 and 09:30.
- Catastrophe-stop study, descriptive only: stops at 50 / 75 / 100 / 150 points (stop-first, fill at the stop or worse at gaps).

## D4 Where it lives
By:
- weekday (Mon-Thu vs Fri);
- VIX regime (prior-close terciles);
- day direction (close against vs with the day's move);
- month and year;
- nights before a major US 08:30 release (CPI or payrolls next morning).

## D5 Costs
Net at 2 / 3 / 4 / 6 points per round trip.

## D6 Capital and income
- Monte Carlo (10,000 bootstrapped years of whole weeks): $ per year and per night at 1 micro.
- P(losing year); 1-year drawdown percentiles; capital needed for p99 drawdown ≤ 20%.
- The "realistic" case uses half the edge.

## D7 Portfolio fit
Correlation of OER1's daily P&L with CAA1 and with the v23.96 stack.

**Decision rule:** OER1 stays PROMISING / UNRESOLVED unless D1 or D2 reveals fragility or an artifact. Then it is downgraded (MARGINAL or ARTIFACT). No upgrade is possible without forward data.
