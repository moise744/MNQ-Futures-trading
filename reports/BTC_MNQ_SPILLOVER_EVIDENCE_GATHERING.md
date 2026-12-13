# Evidence-Gathering: Bitcoin → MNQ Overnight/Lead-Lag Spillover — Marginal, Doesn't Strengthen, Regime-Concentrated

**Not a pre-registered hypothesis test.** The weakest-evidenced candidate tested this session, disclosed as
such before testing (real BTC-Nasdaq co-movement research exists; no specific lead-lag academic paper was
found backing this directional claim, unlike VRP or the Treasury auction candidates). Tested anyway, with that
limitation stated up front — the same standard applied to the Treasury auction candidate.

## 1. The claim, and its disclosed weaknesses

MNQ already trades nearly 24 hours a day, so the classic "crypto trades while stocks are closed" story doesn't
cleanly apply. Narrower, more defensible version tested: MNQ's own liquidity is measurably thinner outside NY
regular hours; if BTC's continuous market processes information faster during that stretch, BTC's move might
lead MNQ's subsequent regular session. **Data precision loss, disclosed in advance**: Yahoo's free hourly BTC
data is capped at the last 730 days, unusable for 2020-2023 — this tests a coarser daily-lag version (does
BTC's full calendar-day return predict MNQ's next trading day), not the original narrow overnight-hours idea.

## 2. Results

**Check 1 (premise — same-day co-movement)**: r=+0.418, **p<0.0001** — strong, exactly as documented
co-movement literature predicts. BTC and MNQ genuinely move together.

**Check 2 (the actual claim — does BTC's return today predict MNQ's return tomorrow)**: r=**−0.084**,
p=**0.0376** (proper block-bootstrap, learning directly from this session's VRP correction) — marginally
significant, and **the wrong sign** for a "BTC leads MNQ in the same direction" mechanism — this is a mild
reversal relationship, not momentum.

**Check 3 (large BTC moves only, where a real signal should strengthen, not weaken)**: same-direction rate
51.4% (barely above a coin flip), r=−0.164, **p=0.057 — not significant.** A genuine effect should get
*clearer*, not murkier, when restricted to the highest-conviction subset. This one didn't.

**Check 4 (regime breakdown)**: 2020 p=0.005 (the only genuinely significant year), 2021 p=0.072, 2022 p=0.486,
2023 p=0.371 — the already-marginal pooled effect is substantially a 2020 artifact and fades to nothing in
2022-2023.

## 3. Interpretation

Three independent red flags on the same candidate: the effect is only marginally significant to begin with
(p=0.0376, barely clearing the conventional bar), it does not strengthen — it weakens past significance — when
restricted to the largest, most informative moves, and it is concentrated in a single early regime (2020)
rather than holding up across the sample. This is a weaker, less trustworthy result than even VIX/SKEW/VRP's
own unstable findings. Combined with the mechanism's own disclosed weaknesses going in (MNQ's near-24h trading
undercuts the classic rationale; no specific supporting lead-lag literature was found), this does not clear
the bar for further development.

## 4. Disposition

**Closed at the Discovery stage.** No variant-budget cost. The weakest candidate tested this session, tested
honestly anyway, closed honestly. New reusable data asset preserved (`data/btc_daily_2020_2023.csv`,
`scripts/build_btc_dataset.py`) for any future, independently-motivated candidate that needs it.
