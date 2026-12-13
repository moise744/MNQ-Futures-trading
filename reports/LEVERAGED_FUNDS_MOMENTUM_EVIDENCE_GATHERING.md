# Evidence-Gathering: Leveraged-Funds ("Smart Money") Positioning-Momentum Candidate — Clean Null

**Not a pre-registered hypothesis test.** Reuses the already-owned, already-verified full weekly CFTC COT
history for MNQ (`data/cot/mnq_cot_2020_2025.csv`, built for the earlier retail/non-reportable contrarian-flow
candidate) — zero new data-acquisition cost — but examines a different population (**Leveraged Funds**:
CFTC's classification for hedge funds, CTAs, and other systematic/leveraged speculators) and a different,
opposite-direction hypothesis (**momentum/flow-persistence**, not contrarian fade).

## 1. The candidate

Leveraged Funds are frequently systematic, trend-following strategies by design. If their own positioning
changes exert additional price pressure (herding among similarly-signaled systematic strategies), a week
where leveraged funds add significantly to a directional position should be followed by continued drift the
following week — distinct from the already-rejected CTA/risk-parity vol-targeting candidate (which was about
volatility-driven deleveraging, not raw directional positioning momentum) and from Hypothesis N (which tested
MNQ's own price momentum directly, not positioning data).

## 2. Results

**Check 1 (premise check)**: leveraged-fund positioning change correlates strongly and significantly with the
*same* week's own price return (r=+0.361, p<0.0001, n=267) — confirms leveraged funds do trade with
contemporaneous price moves, consistent with their known systematic/trend-following character.

**Check 2 (the actual candidate mechanism)**: this week's positioning change vs. the *following* week's
return is a clean null (r=−0.014, p=0.818, n=266) — no forward-looking information at all.

**Check 3 (high-conviction weeks)**: restricting to the top quartile of |positioning change| (n=67), the
following week continues the *same* direction only 41.8% of the time — worse than a coin flip — with a small,
non-significant mean return (+11.84pts, p=0.863).

## 3. Disposition

**Clean null, not carried to pre-registration.** No variant-budget trial consumed. This is the third
"v16.0-unlocked" candidate checked and closed today (after fundamental valuation, blocked by corpus length,
and VIX-level regime conditioning, wrong-signed) — all three independently disconfirmed on their own merits,
none by capital. Budget unchanged: 39/45, 6 remaining.
