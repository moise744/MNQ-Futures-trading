# Volume × price-behaviour states → MNQ next 5/15 minutes (pre-registered 2026-10-02, before computing)

**Why.**
- CAA1 shows that volume information is real but context-specific: heavy volume at the real prior-day extreme → continuation.
- Generic heavy volume with bar-direction continuation LOSES (CAA1 placebo P3, -1.7 pt).
- The owner asked for causally distinct, more frequent mechanisms. The volume × price-behaviour taxonomy has not been tested as a structured family. (v22.508 tested only "volume spike > 4x → continuation".)

**Event:** a heavy-volume RTH minute, vol_ratio ≥ the causal 2/3 quantile (the CAA1 definition, 09:35-15:30).
- At least 30 minutes away from any CAA1 signal and from the prior-day high/low tolerance zone, so the family is **independent of CAA1**.
- First event per state per day.

**States (4, fixed now; range relative to the median 1-minute range of the prior 60 bars; CLV = the bar's close location):**
- **S1 acceptance:** range ≥ 2× median and CLV ≥ 0.8 (up) / ≤ 0.2 (down). Predicted **continuation**.
- **S2 rejection:** range ≥ 2× median and the close opposite to the push (CLV ≤ 0.3 after a higher high, i.e. the bar's high exceeds the prior bar's high; mirror for down). Predicted **reversal**.
- **S3 two-sided absorption:** range ≤ 1× median (tiny) with heavy volume. Direction = the prior-15-minute move. Predicted **reversal** of that move (two-sided trading caps it).
- **S4 information shock:** range ≥ 4× median. Direction = the bar direction. Two-sided (continuation vs overreaction).

**Outcome:** close(t) → close(t+5) and close(t+15) in the predicted direction, net 1.5 pt.

**Family:** 4 states × 2 horizons = 8 tests, Holm. The S4 sign is estimated on 2020-22 and checked on 2023-25.

**Screens:** halves, years, and the number of events per year (frequency matters to the owner).

**Selection bar:** net > 0 in both halves at the same horizon, Holm-adjusted p < .10, and ≥ 50 events per year.

**Sealed:** S2 (MNQ 2026 Jan-May) is clean for this family and reserved for a one-shot confirmation.


## RESULT (2026-10-02, `scripts/volume_price_states.py`): NULL
- Events per year: S1 acceptance 210, S2 rejection 49, S3 tiny-range absorption 237, S4 shock 52.
- **S1 acceptance (continuation):** -1.32 / -2.16 pt (5 / 15 min), negative in both halves. Acceptance bars slightly REVERSE, but the gross fade (about +0.7 pt) is below cost.
- **S2 rejection (reversal):** -2.00 / -0.58.
- **S3 tiny-range absorption (reverse the prior 15 min):** +0.11 / -0.96.
- **S4 shock** (sign from 2020-22): 2020-22 +2.4 / +8.0, but 2023-25 -0.25 / -2.75. It flips.
- Holm .43-1.0. Nothing meets the selection bar. S2 (2026) not spent.
- Reading: away from the prior-day extremes, heavy-volume minutes carry no tradable direction in any price-behaviour state. CAA1's volume information is specific to the real prior-day level (consistent with the v23.53 placebo).
