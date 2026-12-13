# PREREG v23.109: The closing-auction window, intraday and right after the close

**Written 2026-10-12, before running.**

**Motivation:** OER1 is carried by the 15:50-15:59 minutes (the closing-auction imbalance is published at 15:50) and reverses overnight. Is there a same-session or immediate post-close effect around that flow?

## Tests
**Two-era** (CFD 2012-19 RTH + MNQ 2020-25; sub-periods 12-15 / 16-19 / 20-22 / 23-25):

| ID | Signal | Trade (entry at the next bar's open) |
|---|---|---|
| C1 | 15:50 → 15:54 move (the first minutes after imbalance publication) | Follow, 15:55 → 15:59 |
| C2 | 15:45 → 15:49 move (before publication) | Follow, 15:50 → 15:59 |
| C3 | 15:30 → 15:49 move (afternoon run-in) | Follow, 15:50 → 15:59 |

**Era B only** (MNQ 24h; only futures trade after 16:00; S2 2026 kept for a single frozen rule):

| ID | Signal | Trade |
|---|---|---|
| C4 | 15:50 → 15:59 move | Fade, 16:00 → 16:14 |
| C5 | 15:50 → 15:59 move | Fade, 16:00 → 16:59 |

## Rules
- Each trade happens only when \|signal\| is in the causal top tercile (prior 250 sessions).
- Costs: CFD 0.942 bp; MNQ 1.5 points (2.0 after 16:00).
- Gross is also reported, because these holds are short (5-60 minutes) and costs may decide.
- Nearest-bar lookups after 16:00 (thin minutes; the v23.100 lesson).

## Pass criteria
- **C1-C3 (Holm across the 3):** rho of the same sign in all 4 sub-periods, Holm p < .05, and the trade net > 0 in all 4 sub-periods.
- **C4-C5 (Holm across the 2):** rho of the same sign in both halves (2020-22, 2023-25), Holm p < .05, the trade net > 0 in both halves, and it beats random.

**No rescue:** windows, horizons and thresholds are fixed now.
