# FINRA short-volume state × event interactions (pre-registered 2026-10-01, before computing)

**Why.**
- v23.25 found that a high aggregate mega-cap FINRA short-volume ratio (AGG z, read as buying pressure) is followed by a weaker overnight (rho -0.084, Holm .007) and a stronger next RTH session (+0.058).
- Mechanism hypothesis (stated now): the overnight weakness after heavy-buying days is **inventory/hedge unwinding, not information**, so it should be **bought back during RTH**.
- That predicts a STATE × EVENT interaction: the overnight move reverses more on high-AGG days.

**Tests (family of 3, Holm). Data: MNQ 2020-2025 sessions in `reports/finra_short_volume_sessions.csv`; S2 is not touched.**
- **I1:** high-AGG days (top tercile of z, cut from the PRIOR 250 sessions' z values, causal) with an overnight decline (W0 < 0): long open→close net 1.5 pt. Predicted mean > 0, and > the same trade on the other days with W0 < 0.
- **I2:** HAC regression W1 = a + b·z + c·W0 + d·(z × W0). Predicted d < 0 (stronger reversal of the overnight move when z is high).
- **I3:** D2N trades (`reports/mbo_d2n_trade_log_full_2020_2026.csv`, 2020-2025, breakdown day = FINRA day d): mean net with AGG z > 0 vs z ≤ 0. Predicted higher with z > 0 (buyers already active on the breakdown day).

**Screens:**
- same sign in both halves (2020-22, 2023-25);
- years;
- I1/I3 net of cost.

**Falsification:** if the I1 trade works equally well on low-AGG gap-down days, the effect is just "gaps get faded", not this state. That is checked through the I1 comparison.


## RESULT (2026-10-01, `scripts/fsv_interactions.py`; descriptive checks in a scratch script, numbers below)
- **I1:** high-AGG (causal top tercile) & overnight down, long open->close: **+33.2 pt net**, n=218, p .016 (Holm .047), win 60%, median +40. Other overnight-down days: -11.1 (diff p .013). Halves +18.6 / +45.7; all 6 years positive (+5.5..+109.7).
- **I2:** linear interaction d = +7.5 (**wrong sign**, p .84) -> FAIL.
- **I3:** D2N net with z > 0 +49.9 (n=57) vs z <= 0 +29.9 (n=100); both halves the same direction; one-sided p .22 -> not significant.
- Holm (3): .047 / .842 / .435.

**Checks on I1 (descriptive):**
- **The gap condition is not the driver.** High-AGG & overnight up: +11.5 (median +27.8). Other & overnight down: -11.1. Other & overnight up: -9.9. All sessions: +0.2. The high-AGG state does most of the work.
- **Mechanism prediction fails:** bigger overnight dips rebound LESS (big/mid/small dip terciles +14.5 / +39.5 / +45.8). That contradicts "the dip gets bought back".
- Ex-2025: +19.1 (p .13). 2025 alone is +110.
- Winsorised 5%: +29.8 (p .005).
- Enter at 10:00 instead of the open: +15.1 (p .27), so much of it comes in the first 30 minutes.
- Neighbouring cuts: median cut +20.4 (n=300), top quartile +32.5 (n=152).
- MAE median -74 pt (p10 -262); MFE median +118.

**Classification:**
- I1 is MARGINAL. It does not become a separate candidate: its mechanism prediction failed and it is 2025-leaning.
- It adds descriptive support that the **high-AGG state** (not the overnight event) carries the next-session tilt. That strengthens FSV-EXP's evidence without changing its status (EXPLORATORY; PROMISING / UNRESOLVED: UNDERPOWERED, MECHANISM UNRESOLVED).
- The simpler construction (high tercile vs the rest, regardless of the overnight move) is preferred over the event construction (§4.12, unnecessary complexity).
- I3: D2N works better with buyers active on the breakdown day, but not significantly. Noted as a possible state, not adopted.
- No sealed set spent.
