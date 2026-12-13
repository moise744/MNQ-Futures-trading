# Evidence-Gathering: Intraday Half-Hour Momentum (Gao, Han, Li & Zhou 2018) — Clean Disconfirmation, Plus an Unplanned Secondary Result That Doesn't Survive Scrutiny Either

**Not a pre-registered hypothesis test.** Sourced via a genuine literature-search research pass (the owner
explicitly directed this method after brainstorm-driven candidate generation plateaued at 27 candidates last
round). Genuinely new to this project — confirmed via grep, only ever cited in passing inside another paper's
own reference list (`GENUINELY_NEW_MECHANISM_FAMILIES_2026-08-07.md`), never itself tested.

## 1. The source and claim

Gao, Han, Li & Zhou, "Market Intraday Momentum" (SSRN 2440866, JFE-track). On SPY, 1993–2013: the **first
half-hour return** of the day (from the prior day's cash close to 10:00am ET — capturing overnight information
digestion) **positively predicts the last half-hour return** (15:30–16:00 ET). In-sample R²=1.6%, out-of-sample
R²=1.4%, significant at the 1% level, economically meaningful (Sharpe 1.08 vs. 0.29 buy-and-hold in their
sample), stronger on high-volatility days. **The paper's own footnote 2 states the result is similar using
S&P 500 futures directly** — meaningful prior corroboration in a futures market, not just an ETF, before this
project even tested it. Mechanism (0.6): infrequent portfolio rebalancing (Bogousslavsky 2016) and
late-informed traders acting near the close to avoid overnight risk — both push same-direction flow into the
last half-hour. Named loser: liquidity providers absorbing this late, correlated, directionally-informed flow
without pricing in that it's connected to the morning's move.

Natural timeframe (0.16): session dynamics / institutional rebalancing — minutes to hours. **Genuinely
intraday-tradeable if it had survived**, unlike H_S's 5-day hold.

## 2. Method

MNQ 1-minute OHLCV, 2020–2023 development block. Cash-session (09:30–16:00 ET) boundaries, matching the exact
convention already established for Hypothesis Q / the overnight-reversal candidate (0.11). r1 = price at
10:00am ET minus prior day's cash close (exactly GHLZ's own construction, `p0,t = p13,t-1`). r13 = cash close
minus price at 15:30pm ET. r12 (paper's own secondary predictor) = price at 15:30 minus price at 15:00.

## 3. Results — primary claim (r1 → r13)

**Check 1**: r=**−0.0047**, p=0.9164, n=1024 — essentially zero, and wrong-signed relative to GHLZ's positive
prediction. OLS R²≈0.0000 (vs. the paper's own 1.6%).

**Check 3 (economic significance)**: a sign(r1) timing rule trading the last half-hour loses money on average
(−1.71pts/trade, p=0.219) — not significant, but decisively unsupportive.

**Check 4 (regime breakdown)**: 2020 r=+0.166 (p=0.008, positive, consistent with the claim), **2021 r=−0.167
(p=0.007, significant and WRONG-SIGNED)**, 2022/2023 both null. A sign flip between two individually
significant years is a disconfirming instability pattern, not noise settling around zero.

**Check 5 (volatility-conditioning)**: GHLZ's own finding predicts *stronger* predictability on high-|r1|
days. MNQ shows the opposite shape — top-quartile |r1| is null (p=0.578), while the bottom three quartiles
show a small, significant, negative (wrong-signed) effect (p=0.040).

**Primary claim: clean, multi-dimensional disconfirmation.** Wrong sign in the regime breakdown, wrong shape
in the volatility-conditioning check, no economic significance. Does not replicate on MNQ 2020–2023, despite
real prior evidence in a related futures market (S&P 500 futures per the paper's own footnote).

## 4. Results — unplanned secondary result (r12 → r13), and why it's also closed

Check 2 (testing GHLZ's own secondary predictor, r12, alongside r1) surfaced r12 alone significant (r=+0.105,
p=0.027), and dominant over r1 in the joint regression (r12 p=0.0007, r1 p=0.592). This is a **different,
narrower claim** than GHLZ's own story — adjacent half-hour momentum directly into the close, not "morning
sets the tone for the close" — and per RESEARCH_RULES.md 0.19 is treated as its own candidate requiring separate
scrutiny, not folded into the closed primary result.

**Check 6, the follow-up**: year breakdown is unstable — 2020 null (p=0.41), 2021 marginal (p=0.042), **2022
carries essentially the entire pooled effect** (r=+0.210, p=0.0007), 2023 flips negative and non-significant
(r=−0.094, p=0.13). More decisively: **the actual tradeable version fails** — a sign(r12) rule trading the
last half-hour returns +0.99pts/trade but with p=0.490 and a CI comfortably spanning zero
([−1.79, +3.93]), despite the pooled correlation itself clearing conventional significance. That divergence
(correlation "significant," sign-based P&L not) is a classic sign that the correlation is being driven by a
handful of large-magnitude days rather than a stable, exploitable directional relationship — reinforced by
the extreme-subset check (top-quartile |r12|, r=+0.166, p=0.007) still not translating into year-stable,
tradeable performance.

## 5. Disposition

**Both the primary GHLZ claim and the unplanned r12 secondary result are closed — neither survives scrutiny.**
The primary claim fails on sign stability and the volatility-conditioning shape the paper's own theory
predicts. The secondary result fails on year-stability (one year, 2022, carries it) and on the
correlation-vs-tradeable-P&L divergence. Consistent with this session's broader pattern (RESEARCH_RULES.md §0.21):
a genuine, well-corroborated academic claim (JFE-track, prior futures-market evidence per the paper's own
footnote) still didn't survive MNQ-specific testing — the research-pass method continues to be validated as
a real source of fresh, worth-testing candidates, even though this one, like the two from the prior round,
did not pan out. No variant-budget cost.
