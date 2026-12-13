# Evidence-Gathering: CFTC COT Trader-Concentration Ratios — A Real, Replicated Volatility Signal (Not Directional)

**Not a pre-registered hypothesis test.** The most promising single result of this session's "find a unique
edge" push. Zero new data-acquisition cost — these are columns in the already-owned
`data/cot/mnq_cot_2020_2025.csv` (87 columns total) that no prior check in this project has used.

## 1. The candidate

Every COT check this project has run (Leveraged Money, Retail/Non-Reportable, Asset Manager — all this
session, all null) used **net positioning direction**. This uses **trader concentration**:
`Conc_Net_LE_4_TDR_Long_All` / `..._Short_All` — the share of total open interest held by the 4 largest
traders on each side, net of spread positions. A structurally different measurement: not "which way is the
market leaning," but "how much of one side's exposure sits in a few large hands."

**Mechanism** (§0.6, independently developed — "crowded trade" is trading-desk language, not a structural
loser as stated): a market where a handful of large traders hold a large share of one side's open interest is
structurally fragile. If one of those few large positions needs to unwind (margin call, risk-limit breach,
redemption), there may not be enough comparably-sized counterparties to absorb it without a disproportionate
price move — unlike the same net exposure spread across many small traders. This predicts **two separately
testable effects**: (1) elevated concentration precedes higher realized volatility (a fragility claim,
direction-agnostic), and (2) extreme concentration on one side precedes a below-average return on that side (a
crowded-trade-unwind claim). **Named loser**: the concentrated large traders, forced to unwind into a market
that can't absorb their size — and other participants who sized their own risk assuming normal liquidity
depth, unaware the visible open interest was concentrated in few hands.

## 2. Results

### Check 1 — concentration vs. forward realized volatility (fragility claim)

| Side | r | p |
|---|---|---|
| Long | −0.185 | 0.0024 |
| Short | **+0.244** | **0.0001** |

**Asymmetric and real.** Short-side concentration significantly predicts *elevated* forward volatility, matching
the fragility mechanism. Long-side concentration significantly predicts *lower* forward volatility — the
opposite sign, unexplained by the stated mechanism, stated honestly rather than only reporting the confirming
half.

### Check 2 — concentration vs. next-week return (crowded-unwind/directional claim)

Both sides null: Long r=+0.026 (p=0.669), Short r=−0.018 (p=0.774). **No directional signal at all.**

### Check 3 — extreme-decile weeks (more direct test, corroborates Check 1)

| Side | n | Fwd vol (extreme vs. overall) | p | Next-week return (extreme vs. overall) | p |
|---|---|---|---|---|---|
| Long | 28 | 0.00931 vs 0.00995 | 0.539 (null) | +50.12 vs +55.27pts | 0.947 (null) |
| Short | 28 | **0.01361 vs 0.00995** | **0.0041** | −33.97 vs +55.27pts | 0.391 (null) |

**Short-side extreme concentration independently reproduces Check 1's volatility finding** (two different
tests, same direction, both significant) — the most internally corroborated result of this entire session.
Neither side shows a significant return effect in the extreme-decile framing either.

## 3. Interpretation — a real finding, but not a trading signal by itself

This is genuinely different from every other result today: **a statistically real, twice-replicated effect**
(full-range correlation and extreme-decile comparison agree), not a clean null and not a wrong-signed
artifact. But it is honestly **not a directional trading edge** — the return checks are null in both
framings. What it is: a **volatility/fragility indicator** — when the 4 largest short-side traders hold an
unusually large share of open interest, the following week is reliably more volatile, though not reliably
directional.

This is a different *kind* of result from anything else tested this session (or arguably in recent project
history): every other candidate was tested as a directional entry signal. This one is naturally suited to a
**risk-management/position-sizing role** — e.g., widening stops or reducing size ahead of weeks flagged by
extreme short-side concentration — rather than a trade trigger on its own. Per RESEARCH_RULES.md's Stage 1/Stage 2
framework (§0.14), this would need its own honest development: does the volatility premium justify a
long-volatility structure (options — currently unowned data), or is its practical value purely as a
conditioning filter on top of some other, still-undiscovered directional mechanism?

**Honest limitations, stated plainly**: n=267 weekly observations is not large; this is a single, un-replicated
(within this project) result that has not been checked for regime-stability (2020 vs. 2021-2023, the caution
this session applied to VIX/SKEW after both showed instability) or robustness to the 8-trader concentration
variant. Both are natural next steps before any claim stronger than "worth developing further."

## 4. Robustness follow-up (`scripts/cot_concentration_robustness_check.py`) — real complications found

Three checks run immediately after the initial finding, before calling it promising:

**Regime stability, short-side concentration vs. forward vol, by year**: 2021 r=+0.328 (p=0.023), 2022
r=+0.338 (p=0.014), 2023 r=+0.286 (p=0.040) — **stable, same-signed, and each independently significant across
all three years of this project's standard 2020-2023 development block** (2020 itself had too few post-warmup
observations to test). This is meaningfully more stable than VIX/SKEW's within-block sign-flipping. **But**
2024 flips negative and non-significant (r=-0.083, p=0.557) and 2025 is positive but non-significant (r=+0.111,
p=0.437) — the relationship does not clearly continue into this project's later years.

**8-trader definition**: replicates the 4-trader pattern almost exactly (short-side r=+0.253, p<0.0001;
long-side r=-0.187, p=0.002) — strong internal consistency across the concentration-breadth parameter.

**Partial correlation, controlling for Leveraged Money's own short-side %OI level** (a simpler, already-tested
alternative explanation — this project's own closed leveraged-funds-momentum check): the raw correlation
(r=+0.244) **flips sign** to r=-0.196 (p=0.0013) once Leveraged Money's aggregate short-side sizing is
partialled out. Both are statistically significant, but they disagree on the sign — meaning concentration and
overall short-side sizing are themselves correlated, and the "pure" concentration effect (independent of how
much is simply short in aggregate) is not cleanly separable from this analysis alone.

## 5. Interpretation, revised in light of the robustness checks

This is **not a clean, trustworthy finding as it currently stands** — genuinely more interesting than every
other clean null this session produced (real within-development-block year stability, real 8-trader
consistency, two independent framings agreeing), but the partial-correlation sign flip is a real, unresolved
specification concern, not a minor caveat. The honest state: something real is likely happening around
short-side concentration and subsequent volatility, but this analysis cannot yet say whether it is a genuine,
independent "crowding" effect or an artifact of its correlation with Leveraged Money's own already-tested
(and already-null-for-direction) short-side positioning level. Untangling that would need a proper multivariate
specification (concentration and level together, ideally with interaction terms) — a legitimate next step, not
done here to avoid multiplying variants without a plan (RESEARCH_RULES.md §0.19).

## 6. Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. **Not closed, and
not confirmed** — the most substantively interesting result of this session's search, but flagged honestly as
unresolved rather than promoted past what the evidence actually supports.
