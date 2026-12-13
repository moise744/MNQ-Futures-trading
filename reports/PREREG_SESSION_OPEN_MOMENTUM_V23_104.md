# PREREG v23.104: Session-open momentum around the clock (generalising ODM1)

**Written 2026-10-11, before running.**

**Hypothesis:** ODM1 shows that a big first-5-minute move at the New York cash open continues through the session (opening price discovery). If the mechanism is "a session's opening minutes reveal that session's order flow", the same should hold at the other session opens MNQ trades through.

**Data:**
- Discovery: MNQ 24-hour 1-minute bars 2020-2025, split into halves 2020-22 and 2023-25.
- Sealed confirmation: S2 = MNQ 2026 Jan-May, never touched by this family. It is used once, only for the single frozen rule.
- Lookups use the nearest bar (closes ≤ t; entries/exits ≥ t; within 15 minutes; the v23.100 lesson).

## Windows (first 5 minutes; local opening times converted with timezone libraries)
| ID | Window | Exit | Note |
|---|---|---|---|
| G1 | Globex reopen 18:00-18:04 ET | 02:59 ET | Asian evening |
| G2 | Tokyo cash open, 09:00-09:04 Asia/Tokyo | 02:59 ET | |
| G3 | London cash open, 08:00-08:04 Europe/London | 09:29 ET | |
| G4a | US data minute 08:30-08:34 ET | 09:29 ET | |
| G4b | US data minute 08:30-08:34 ET | 15:59 ET | Crosses into RTH |

## Rule (for each window)
- M = window close ÷ window start price − 1.
- If \|M\| > the causal top-tercile cut (prior 250 sessions), **follow** sign(M).
- Enter at the next bar's open; exit at the stated time.
- Cost: 2.0 points (outside regular trading hours).
- $ = points × 2 per micro.

## Discovery pass (per window; Holm across the 5)
- Spearman rho(M, forward) > 0 in both halves;
- Holm-adjusted one-sided p < .05;
- the trade is net > 0 in both halves;
- beats the 95th percentile of 1,000 random-direction placebos.

## Freeze and S2
- **If any pass:** freeze the one with the largest pooled t, unchanged.
- Test it **once** on S2 (2026 Jan-May; roll guard: nights/sessions 2026-03-10..20 excluded, calendar-based).
- **S2 pass (sign check, underpowered):** net > 0 and rho > 0.

## Also reported
- **Overlap:** correlation of each window's P&L with ODM1 and OER1.

**No rescue:** windows, exits and thresholds are fixed now.
