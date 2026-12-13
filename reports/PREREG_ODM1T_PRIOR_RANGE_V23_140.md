# PREREG v23.140: ODM1-T × entry position vs the prior day's range (overnight loop, angle 1)

**Written 2026-10-18 00:58 Kigali, before running.** The rule is frozen (ODM1-T 1R); this tests a conditioning state only. A pass is a forward-only idea; no rule change.

## Groups
- **State:** at entry (09:35 open), compare the price with the prior session's RTH high and low.
- **OUTSIDE:** the entry is beyond the prior high (long trades) or below the prior low (short trades): a breakout in the trade direction.
- **INSIDE:** everything else.

**Prediction:** OUTSIDE > INSIDE. Breaking into new territory triggers resting stop orders and fresh participation.

## Pass
- the ODM1-T net difference (OUTSIDE − INSIDE) is > 0 in all 4 sub-periods (12-15 / 16-19 / 20-22 / 23-25);
- one-sided Welch p < .05 on the pooled two eras.

**Reported:** counts, means, win rates and Sharpe per group and era.

**Data and checks:** era A frozen-quote sessions are dropped (standing check). The prior session must be a valid session within 4 calendar days. In era B, prior-day pairs that cross a year boundary are dropped (per-year roll adjustment).

**No rescue.**
