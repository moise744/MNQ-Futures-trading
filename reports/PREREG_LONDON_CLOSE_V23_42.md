# London close → MNQ (pre-registered 2026-10-02, before computing)

**Why.** European cash markets close at 16:30 London time. European participants' closing flows and their exit from the US session could create a reversal (or continuation) of the overlap-period move. Untested on MNQ (novelty grep). Mechanism two-sided.

**Natural-experiment falsification.**
- In the weeks when US and UK daylight-saving dates differ, 16:30 London falls at 10:30 or 12:30 ET instead of 11:30.
- **A real London-close effect must follow London's clock.** The same window measured at 11:30 ET in those weeks (the placebo) should show nothing.

**Definitions (America/New_York and Europe/London via a timezone library).**
- T_L = 16:30 Europe/London converted to ET, per day.
- PRE = MNQ open(09:30) → close(T_L − 1 min): the overlap-period move.
- POST = close(T_L) → close(T_L + 60 min).
- Event every RTH day (2020-2025; S2 not computed on).

**Tests (family of 2, Holm).**
- **L1:** HAC regression POST ~ PRE over all days, two-sided on the slope.
- **L2:** a trade (fade or follow, sign chosen on 2020-22 only, checked on 2023-25): enter at T_L, exit T_L + 60, net 1.5 pt.

**Falsification:**
- (a) Mismatch-week days analysed with the TRUE T_L vs a fixed 11:30 ET: the effect should hold at the true T_L and weaken at the fixed time.
- (b) The same regression at 13:30 ET as a non-event placebo time.


## RESULT (2026-10-02, `scripts/london_close_mnq.py`): NULL
- 1,490 days (100 in DST-mismatch weeks).
- **L1:** POST ~ PRE slope +3.79 pt/SD (p .10); halves -1.0 / +7.6; years -11.2 ... +10.6.
- **L2:** fade (sign from H1) -2.6 / -4.3.
- Holm .10 / .10.
- **Falsification:**
  - (a) Mismatch days at the TRUE London close: +1.58 (p .86), vs the fixed 11:30 ET time -9.87 (p .02). The effect does NOT follow London's clock.
  - (b) The 13:30 placebo time: +5.04 (p .05), about the same as at the London close.
- Reading: no London-close-specific effect. What exists is the generic morning -> afternoon drift, already in the Null Ledger.
