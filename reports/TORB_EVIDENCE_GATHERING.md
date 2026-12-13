# Evidence-Gathering: Timely Opening Range Breakout (Tsai et al. 2019, IEEE Access) — Clean Null, Doesn't Replicate on MNQ

**Not a pre-registered hypothesis test.** Sourced via a second, intraday-targeted literature-search research
pass, at the owner's explicit direction to keep hunting with intraday-tradeable edges specifically in mind.
Genuinely new to this project (confirmed distinct from the already-closed "Initial Balance + volume
confirmation" candidate, which used a volume filter and a single fixed construction rather than a swept
probe-time parameter).

## 1. The source and claim

Tsai, Wu, Syu, Lei, Wu, Ho & Wang, "Assessing the Profitability of Timely Opening Range Breakout on Index
Futures Markets" (IEEE Access, 2019, DOI 10.1109/ACCESS.2019.2899177, gold open access, fetched and read in
full). Tested DJIA, S&P 500, **NASDAQ 100**, HSI, and TAIEX E-mini/index futures, 2001–2013. TORB rule: set an
"observed period" from the start of active (cash-market) hours to a "probe time" tp minutes later; resistance/
support = the high/low of that window; a subsequent price crossing above resistance (or below support)
triggers a same-direction trade, closed at the end of active hours. **Directly on-topic**: this is the same
underlying index MNQ tracks. Their own NASDAQ result: best probe time = **1 minute**, 17.51% annual return,
p<3%, clearing a comparison daily-bar strategy (TRB) by a wide margin (5.58%). Mechanism (0.6): early-session
volume/volatility peaks (their own PMMV/PMVR measures) reveal informed order flow; their own TAIEX
transaction-level check found TORB signals move with institutional/foreign-investor net buying — named loser:
uninformed participants on the other side of that early flow as the breakout continues.

Natural timeframe (0.16): session dynamics/early informed order flow, minutes to hours. Genuinely
intraday-tradeable — same-day entry and exit.

## 2. Method

MNQ 1-minute OHLCV, 2020–2023 development block, cash session (09:30–16:00 ET). Tested four pre-specified
probe times (1, 5, 15, 30 minutes — not cherry-picked after seeing results, per 0.19) against this project's
own standard round-trip cost tiers (gross, LOW $1.00, MEDIUM $2.00, HIGH $4.00, from
`phase7_hypothesis_s_cost_viability.py`).

## 3. Results

| Probe | Signal days | Gross mean | Gross p | HIGH-cost p | Regime pattern |
|---|---|---|---|---|---|
| 1 min | 1032/1243 (83%) | −3.59pt | 0.455 | 0.234 | 2022 significant negative (p=0.049), others null |
| 5 min | 1032/1243 (83%) | +3.70pt | 0.406 | 0.687 | all four years null |
| 15 min | 1032/1243 (83%) | +0.48pt | 0.934 | 0.720 | all four years null |
| 30 min | 1029/1243 (83%) | −1.64pt | 0.683 | 0.387 | 2020 significant negative (p=0.004), others null |

**No probe time clears significance at any cost level, including gross (no cost).** The two isolated
significant regime cells (2020 at probe=30, 2022 at probe=1) are both negative — i.e., where anything shows
up, it's the wrong direction for a "buy the breakout" rule — and neither is corroborated by an adjacent probe
time or a stable multi-year pattern, the same kind of scattered, non-replicating significance this project has
treated as noise throughout (e.g. the 52-week-high and VIX9D-slope catches).

**A separate, more basic problem, independent of P&L**: across all probe times, **83% of days trigger a
breakout signal.** A construction meant to isolate informed early-session flow shouldn't fire on five out of
six trading days regardless of whether the observation window is 1 minute or 30 minutes — that's consistent
with ordinary intraday price range simply exceeding a narrow early window on almost any day, not with a
selective, information-driven event. This undercuts the mechanism story before even reaching the P&L numbers,
and is the kind of low-selectivity signature RESEARCH_RULES.md §0.7 flags directly ("selectivity is the real
comparative advantage").

## 4. Disposition

**Closed. Clean, multi-parameter null.** A second real academic source, directly on-topic (same underlying
index as MNQ, explicit NASDAQ-futures results in the original paper), still doesn't replicate — consistent
with Gao/Han/Li/Zhou's failure earlier this session and the broader pattern this whole hunt has shown. No
variant-budget cost.
