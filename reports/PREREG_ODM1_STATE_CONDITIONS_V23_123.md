# PREREG v23.123: ODM1 × market state (two-era)

**Written 2026-10-17, before running.**

**Question:** ODM1 has a daily Sharpe of about 0.04, and the income target is about 0.15. A conditional edge is legitimate if its state is known in advance (§19). Is ODM1 concentrated in a state that can be seen before the 09:35 entry?

**Data:** the frozen ODM1 trades (`reports/odm1_trades.csv`, era A CFD 2012-19 + era B MNQ 2020-25; the rule is unchanged).

## State family (declared now; three states, Holm across 3)
| State | Definition | Prediction | Reason |
|---|---|---|---|
| S1 volatility | Prior-day VIX close (CBOE, PIT) in its causal tercile vs the prior 250 trading days; HIGH vs LOW | HIGH > LOW | Opening imbalances matter more when liquidity is thin |
| S2 trend agreement | Sign of the prior 20-session index return (closes up to the prior day) = ODM1 direction ("WITH") vs not ("AGAINST") | WITH > AGAINST | Opening flow continuing an established trend |
| S3 gap agreement | Sign of today's open vs the prior close = ODM1 direction ("GAP-WITH") vs not | No prediction, so two-sided | Descriptive. v23.102 D3 showed ODM1 survives the gap control |

## Pass (per state)
- the difference between the two groups has the predicted sign (S3: the same sign) in **all 4 sub-periods** (12-15 / 16-19 / 20-22 / 23-25);
- Holm p < .05 (Welch t-test, one-sided for S1 and S2, two-sided for S3);
- the favoured group alone has net > 0 in all 4 sub-periods.

**If a state passes:** it is logged as a candidate filter "ODM1-<state>", a NEW candidate (§12), testable only on S1 forward data. ODM1 itself is not changed.

**Frozen-quote check (v23.122):** era-A ODM1 days on frozen sessions are dropped first (≥ 50 distinct RTH closes required). The count is reported.

**No rescue:** no other states, cut-offs or thresholds.
