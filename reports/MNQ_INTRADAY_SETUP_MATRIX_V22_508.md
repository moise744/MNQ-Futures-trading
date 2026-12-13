# MNQ intraday setup matrix (v22.508, 2026-09-28)

**Question (owner):** trading academies show many intraday setups; why do we find so few? Is the intraday hypothesis space empty, or have we searched the wrong part of it? No MBO data.

**Design (fixed before any result was seen; `scripts/intraday_setup_matrix.py`):**
- Data: RTH sessions from the Databento MNQ 1-minute corpus 2020-2025, plus the MBO-reconstructed minute bars for Jan-May 2026. 1,572 full sessions.
- 18 standard educator setups, each at most one trade per session: entry at the close of the signal bar, fixed hold, no stop, 1.5 pt round-turn cost.
- Each setup is one test of its continuation-direction gross return. The fade is its mirror, not a second test.
- A separate family of 13 half-hour time-of-day drift buckets.
- **A setup survives only if all of these hold:**
  - DEV (2020-22) and VAL (2023-25) have the same sign.
  - Each block is individually significant (p < .05).
  - It is net-positive after cost in both blocks.
- ATR is causal: the mean of the prior 20 session ranges. Rules that use the prior close skip sessions with a >1.5% open gap, as a roll/splice guard.
- Harness verified by hand-recomputing an ORB15 trade and a morning-afternoon trade from raw bars: exact match.

**Coverage:**
- Opening range (15/30 min): break and failed break.
- Opening drive; gap-and-go / gap fade.
- VWAP stretch; VWAP reclaim.
- Initial balance (first hour): break and failed break.
- Prior-day high/low: break and failed break.
- Trend day at noon.
- Intraday momentum (Gao et al.: prior close→10:00 predicts the last half hour).
- Morning→afternoon; day→last hour.
- Midday compression breakout; volume-spike bar.
- Half-hour time-of-day drift.
- NQ-vs-ES relative strength is **BLOCKED**: there is no intraday ES data in the corpus.

## Result: 0 of 18 setups and 0 of 13 time-of-day buckets survive; Holm-adjusted pooled p ≥ .32 everywhere.

Full table in `reports/intraday_setup_matrix_rules.csv` / `_tod.csv`; trades in `intraday_setup_matrix_trades.csv`.

**Typical shape:** a gross continuation mean of a few points (|mean| < 5 pt on 60-minute holds), with the sign flipping between DEV and VAL. Net win rates are 44-56%. The effect is smaller than the noise and about the size of the cost.

**Near-misses, checked year by year (standing rule):**
- **Morning (09:30-12:00) direction → 12:00-close, continuation.**
  - Blocks: DEV +9.6 pt (p .025), VAL +6.0 (p .22), fresh 2026 +7.6 gross / +6.1 net (n=102).
  - By year: 2020 +9.7, 2021 -0.2, 2022 +19.3, 2023 +1.7, 2024 +0.3, 2025 +16.1.
  - The edge lives only in the three high-volatility years and is ~0 in the three calm ones.
  - Long-side trades average +10.0 vs short +5.2, so part of it is market drift.
  - **NULL as a standalone setup.** It is a volatility-regime texture (Question A/regime), consistent with the known intraday-momentum literature and with our earlier finding that it is weak on MNQ.
- **Trend day at 12:00** (price at the range extreme, range >0.7 ATR, continue to close).
  - DEV +18.1 pt (p .02) → VAL -8.6, 2026 -18.4.
  - Positive 2020-22, negative every year since.
  - **NULL (sign reversal).**
- **Prior-day H/L failed break (fade):** DEV +8.0 net (p .03) → VAL -2.3. **NULL.**
- **Late-morning drift (10:30-11:00):** negative in both blocks (-2.5 / -4.1 pt), but only VAL is significant, and it is below cost on the long side. **NULL.**

## Answer to the owner's question
The part of the intraday space that educators teach has now been searched in one consistent pass, not just piecemeal. It does not contain a setup that is stable across 2020-22 and 2023-25 after cost.

This matches the earlier piecemeal record:
- 4 ORB reports, 22 VWAP, 4 initial-balance, 21 gap, failed-breakout, sweep, midday, lunch and close reports.
- The intraday exit study (v22.486).
- The intraday capitulation / gap-state / first-hour studies (v22.501-504).

What does survive in our record is not a chart pattern. It is a **day-boundary state followed by a whole-session hold**:
- the capitulation family: D2N / NDC2;
- Monday-RTH;
- one level-specific scalp with a volatility filter (CAA1).

Why educator setups can look profitable anyway:
- Examples are chosen after the fact.
- Discretion ("only take the clean ones") is not a rule you can test.
- There is no split between a discovery period and a validation period.
- Costs are usually ignored.
- Performance in a single regime is shown as if it were permanent (exactly the trend-day and morning-momentum shape seen here: good in 2020-22, gone after).

No variant budget consumed; no registered candidate touched.
