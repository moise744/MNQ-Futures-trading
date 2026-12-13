# PRE-REGISTRATION v24.15 (hunt loop #3): the quarterly roll window, Databento MNQ

Written 2026-11-05, before any number.

**Novelty:** no roll-window test exists in the Null Ledger or the reports (searched "roll week / roll period"). The queue's "day after unusual days" item was skipped as not new (v22.505's 84-cell prior-day screen; all survivors were the capitulation family). Week-level levels were also skipped (CAA1 failed on weekly levels; v23.94 covers prior-level breaks).

**Mechanism (theory-guided, weak prior):** CME equity-index roll date = the Thursday 8 calendar days before the quarterly expiry (3rd Friday of Mar/Jun/Sep/Dec). From then to expiry, index funds, CTAs and dealers roll positions by calendar spreads. Liquidity migrates to the next contract, and opening flows can be dominated by spread trading rather than direction. Prediction: **directional follow-through is weaker in the roll window.**

**Roll window (fixed rule):** the sessions from the roll Thursday through the expiry Friday (7 sessions per quarter).

**Tests (Databento 2020-25 RTH; discovery 2020-22, validation 2023-25):**
- **RW1:** ODM1-T R (frozen, TOP days) — OTHER minus ROLL > 0 in both halves; pooled one-sided Welch p < .05.
- **RW2:** long the RTH session (09:30 → 15:59, 1.5 pt cost) — mean in ROLL vs OTHER; two-sided (no directional prior); pass = same sign of the difference in both halves and pooled p < .05.
- **RW3 (descriptive):** RTH range / ADR20 in ROLL vs OTHER.

**Family:** RW1, RW2; Holm over 2. Power is low (about 24 windows, about 170 sessions, about 50 ODM1-T trades): an UNDERPOWERED reading is possible and is reported as such.

**Use if it passes:** a "skip ODM1-T in the roll window" rule would be a forward-only observation; S2 holds 1 roll window (March 2026), which is too few for a check.
