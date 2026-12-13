# PREREG v23.125: failed opening drive → fade (state → event → reaction; two-era)

**Written 2026-10-17, before running.**

**Idea:** ODM1 shows strong opening moves tend to continue. When one instead **fails**, price closes back through the 09:30 open within the next 10 minutes. Then the traders who bought (or sold) the opening move are trapped and must exit.

**Prediction:** the failure continues: fade the opening direction.

**Not a repeat:** library rules 21/22 (v23.94) used a 0.75% move from the open and a later reclaim at any time before 14:00. This test is conditioned on the ODM1 state (top-tercile first-5-minute move) and a fixed 10-minute failure window.

## Rule
- **State:** |M| = |09:30 open → 09:34 close| above the causal top tercile (prior 250 sessions): the frozen ODM1 condition.
- **Event (failure):** the first 1-minute close between 09:35 and 09:44 that is beyond the 09:30 open on the other side of M.
- **Trade:** enter at the next bar's open AGAINST M's direction; exit at the 15:59 close.
- **Costs:** CFD 0.942 bp; MNQ 1.5 pt.
- **Data:** era A USATECH CFD 2012-19 (frozen-quote sessions dropped, v23.122 standing check); era B MNQ 2020-25.

## Pass
- one-sided t-test p < .05 on pooled net;
- net > 0 in all 4 sub-periods;
- above the 95th percentile of 1,000 random-direction placebos on the same entries.

**Descriptive:** the failure rate; the ODM1 outcome on failure vs non-failure days.

**No rescue:** no other windows, thresholds or exits.
