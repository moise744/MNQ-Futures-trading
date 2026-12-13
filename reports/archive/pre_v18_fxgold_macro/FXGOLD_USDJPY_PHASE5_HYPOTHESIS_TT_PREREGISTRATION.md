# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis TT Pre-Registration: US Money Supply Growth (M2SL) — Quantity-Theory/Monetary-Expansion Channel

**Status: PRE-REGISTERED, BEFORE ANY RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_fxgold_usdjpy_tt_m2_money_supply_growth.py` is run. Neither the development nor the
validation block has been examined.

## Background

Sixth USD/JPY trial this stretch. Unlike OO/PP/QQ/RR/SS (all completing already-established cross-pair
replications), M2SL is confirmed via full-text search across every pair's variant-budget log, the MNQ log, and
the XAU/USD log to have **never been formally tested on any track or any instrument** — the first genuinely
new predictor introduced this stretch, not a deferred replication.

## Mechanism (RESEARCH_RULES.md §0.6 — name the loser), a genuinely different mechanism type from this stretch's own discount-rate-channel family

M2 money supply growth reflects the pace of monetary expansion — the classic quantity-theory-of-money channel
(MV = PY: holding velocity and real output roughly constant, faster money-supply growth implies faster price
growth and, via purchasing-power-parity-style reasoning, currency depreciation), **genuinely distinct from
every discount-rate-channel predictor already tested this stretch** (which reason from real-economy strength
→ Fed policy path → currency strength). Predicted mechanism: faster US M2 growth → looser monetary conditions
→ currency depreciation pressure → USD weakens → USD/JPY FALLS (JPY-per-USD convention, predicted NEGATIVE —
the opposite sign direction from every real-economy predictor this stretch, since money-supply expansion is a
devaluation-pressure story, not a growth-strength story). Named loser: a trader ignoring the pace of monetary
expansion who is structurally slower to reprice the dollar's own purchasing-power trajectory.

**Disclosed explicitly**: this mechanism, like trade balance (RR), has a genuine theoretical counter-argument
in a modern floating-rate, QE-era context — money-supply growth can also reflect accommodative policy already
being priced in well before the M2 print itself, or can coincide with (not cause) periods of dollar strength
during crisis-driven flight-to-liquidity episodes (M2 spiked sharply in 2020 alongside, not against, dollar
strength during the initial COVID shock). This ambiguity is stated up front, not discovered after the fact.

## Data

`data/external_macro/fred_m2sl.csv` (already owned, full coverage 1959-present — RESEARCH_RULES.md 0.11 reuse).
Monthly resolution, matching this stretch's own established monthly-resample convention.

## Construction

Month-over-month LOG growth of M2SL (a strictly-positive level series, matching the log-growth convention
already used for HOUST/DGORDER/INDPRO/RSAFS rather than the level-change convention used for the
already-bounded-percentage JTSQUR/JTSJOR series) in calendar month *m*, vs. USD/JPY's own forward monthly log
return (month *m* → month *m+1*), Pearson correlation, predicted sign NEGATIVE.

## Decision Rule (frozen, two gates)

- **Gate 1** (dev block, 2008-2021): correlation NEGATIVE and p < 0.05.
- **Gate 2** (validation block, 2022-2024, reported regardless of Gate 1 for transparency): correlation
  NEGATIVE and p < 0.05.
- **Overall**: SUPPORTED only if both gates pass.

## Novelty (RESEARCH_RULES.md 0.19/0.22)

Genuinely new — the first formal pre-registered hypothesis using M2SL on any track (confirmed via full-text
search). Not a reopening of anything.
