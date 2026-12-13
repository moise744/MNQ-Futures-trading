# Evidence-Gathering: Nasdaq-100 vs. S&P 500 Relative Strength ("Tech Leadership") — Marginal Extreme-Subset Hit Fails Gradient + Concentration Checks

**Not a pre-registered hypothesis test.** Genuinely new to this project (confirmed via grep) — distinct from
the already-tested QQQE (internal cap-vs-equal-weight) and SMH (single-sector) candidates: this compares
MNQ's own broader growth/tech universe against the broad market (SPY).

## 1. The claim

A widely-discussed institutional rotation concept: periods of tech/growth outperformance vs. the broad market
are framed as either self-reinforcing (momentum) or stretched/due for reversion — tested honestly for both.
`rel_strength` = MNQ's daily return minus SPY's daily return. 1006 matched days, 2020-2023.

## 2. Results

**Checks 1-2 (pooled, single-day and 20-day accumulated relative strength vs. forward returns)**: clean null
everywhere, p ranging 0.63–0.85.

**Check 3 (extreme subset — top decile of 20-day NQ leadership, 20d forward)**: a marginal hit, mean=+420.19pt
vs. baseline +133.30pt, **p=0.0416** — modest, right at the edge of conventional significance.

**Check 4 (year breakdown)**: **2021 is strongly, individually significant and NEGATIVE** (r=−0.314,
p<0.0001) — directly contradicting the positive pooled/extreme-subset result. 2020 and 2022 flat, 2023
marginal (p=0.066).

**Check 5 (scrutiny of the extreme-subset hit)**: 15 distinct episodes from 99 raw days. **Year concentration
is severe**: 2020 (40) and 2023 (47) together account for 88% of the extreme subset; 2022 contributes almost
none (2 days) despite being roughly a quarter of the sample period. **Decile gradient shows no clean trend at
all** — decile 3 (+237) is higher than several nearer-the-top deciles, decile 8 is actually *negative*
(−68.29), immediately before decile 9 spikes to +424.41. This is the same "spike with no gradient" signature
that closed the SMH and credit-proxy candidates.

## 3. Disposition

**Closed. No genuine, correctly-signed leading relationship.** The marginal extreme-subset "hit" fails both
the gradient check (no trend, one negative decile immediately adjacent to the spike) and the year-concentration
check (88% from two years, essentially absent from a third), and directly contradicts 2021's own strongly
significant opposite-signed result. No variant-budget cost.
