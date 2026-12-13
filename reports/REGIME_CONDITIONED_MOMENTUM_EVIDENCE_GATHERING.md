# Evidence-Gathering: Higher-Timeframe (Daily ADX) Trend Regime Gating Lower-Timeframe (Half-Hour Momentum) Execution — Clean Null

**Owner-directed multi-timeframe research design, second pass**: same higher-timeframe regime signal as
`REGIME_CONDITIONED_ORB_EVIDENCE_GATHERING.md` (daily Wilder's ADX, lagged 1 day, standard textbook
thresholds), applied to a structurally different lower-timeframe mechanism — first-30-minutes-predicts-
last-30-minutes momentum (the Gao/Han/Li/Zhou-style construction, already tested unconditionally and found
null). Regime conditioning didn't rescue the ORB breakout mechanism; this asks the same, genuinely distinct
question of a different mechanism, per RESEARCH_RULES.md 0.19.

## 1. The claim

Mechanism (0.6): intraday momentum (early-session information persisting into the close) is plausibly a
trending-regime phenomenon — in a choppy higher-timeframe regime, intraday price action is more likely to
mean-revert, working against continuation; in a trending regime, directional persistence is more plausible.
Reuses `engine/features/adx.py` and the exact regime thresholds/lag convention from the ORB regime test.

## 2. Results

**Unconditional baseline** (consistency check): n=1020, r=+0.0072, p=0.910 — consistent with the already-known
null from the original half-hour momentum test.

**Check 1 (trending, ADX>25)**: n=397, r=**+0.070**, p=0.426 — not significant.

**Check 2 (choppy, ADX<20)**: n=412, r=**−0.065**, p=0.287 — not significant, but notably opposite-signed from
the trending subset, superficially consistent with the theory (momentum positive in trend, reversing in chop).

**Check 3 (economic significance, trending subset)**: a sign(r_first)-based trading rule shows essentially
zero P&L (+0.067pt, p=0.980) — despite Check 1's nominal positive correlation, there's no exploitable edge at
all once turned into an actual trading rule.

**Check 4 (year breakdown, trending subset)**: **2020 shows a significant positive correlation (r=+0.252,
p=0.0017), and 2021 shows a significant NEGATIVE correlation (r=−0.275, p=0.0090)** — a direct sign flip
between adjacent years. 2022 is flat, 2023 not significant. The pooled trending-subset correlation is not a
stable, generalizable relationship — it's two individually "significant" but opposite-signed years roughly
cancelling into a small, non-significant net positive.

## 3. Disposition

**Closed. The higher-timeframe trend-regime filter does not rescue the half-hour momentum mechanism either.**
The superficially theory-consistent sign pattern (positive in trend, negative in chop) doesn't survive
scrutiny: neither subset is individually significant, the trading rule shows no economic edge, and the
trending subset's own year breakdown flips sign year-to-year rather than holding steady. Combined with the
ORB regime-conditioning result, this closes out the "does an ADX-based trend/chop regime filter reveal a
hidden intraday edge in either of this session's two main intraday mechanisms" question — it doesn't, for
either. No variant-budget cost.
