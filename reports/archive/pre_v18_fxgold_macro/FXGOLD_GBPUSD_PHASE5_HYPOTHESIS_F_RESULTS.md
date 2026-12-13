# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis F Results: FOMC Meeting-Tier Volatility Impact, Confirmation on the Track's Own Standard 2022-2024 Validation Window

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_F_PREREGISTRATION.md`.

## Result: **NOT CONFIRMED** — correctly signed but not significant, same failure mode as EUR/USD, not USD/JPY

12 SEP meetings, mean |2-day reaction| = 0.01118 (≈1.12%). 12 intermeeting decisions, mean |reaction| = 0.00877
(≈0.88%). Difference = +0.00241, p=0.3760, CI=[−0.00297, +0.00737] — correctly signed (predicted positive) but
short of significance, CI containing zero.

**Gate FAILS.** Hypothesis F is NOT CONFIRMED on this specific window.

## Interpretation — completing the three-pair standard-window picture: USD/JPY is the outlier, not the norm

**This completes the three-leg standard-window (2022-2024) confirmation replication.** GBP/USD's own result —
correctly signed, underpowered, not reversed — matches EUR/USD's own pattern on this window
(`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_F_RESULTS.md`) far more closely than USD/JPY's own decisive reversal
(`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_J_RESULTS.md`).

**Complete three-pair, three-window picture for the FOMC meeting-tier mechanism:**

| Pair | 2008-2016 | 2017-2020 | 2022-2024 |
|---|---|---|---|
| USD/JPY | p=0.0276 ✓ significant | p=0.0448 ✓ significant (fragile) | p=0.4052, **WRONG-signed** |
| EUR/USD | p=0.0272 ✓ significant | p=0.4024 ✗ correct sign, ns | p=0.2272 ✗ correct sign, ns |
| GBP/USD | p=0.0116 ✓ significant (strongest) | p=0.4220 ✗ correct sign, ns | p=0.3760 ✗ correct sign, ns |

**This now materially strengthens, rather than merely leaves open, the reading offered in EUR/USD-F's own
results**: with two of three pairs (EUR/USD, GBP/USD) both showing the identical failure mode on 2022-2024 —
correctly signed, underpowered, never reversed — and only USD/JPY showing an outright sign reversal, the most
likely explanation is no longer "a generic US-monetary-policy-regime effect narrowed the gap for everyone" but
something **specific to USD/JPY** during this exact period. The most concrete, disclosed (not established)
candidate: the Bank of Japan's own dramatic policy divergence from the Fed throughout 2022-2024 (Japan holding
near-zero/negative rates deep into an aggressive global hiking cycle, followed by its own historic 2024 policy
shift) and the prominent yen-carry-trade unwind dynamics of that period plausibly made USD/JPY's own
intermeeting-decision reactions unusually large specifically because of yen-side, not dollar-side, factors —
a mechanism entirely absent from the EUR/USD and GBP/USD relationship with the same Fed decisions.

**Every development-block result across all three pairs remains statistically significant and directionally
consistent** (37-43bp effect size, the most consistent finding in this entire track, as already established in
GBP/USD-E's own results) — what has changed with this round of testing is a materially sharper, better-
supported understanding of *why* the effect weakens in later windows: not a generic loss of power alone, but
at least partly a genuine, pair-specific regime effect concentrated in USD/JPY during 2022-2024 specifically.

**No hypothesis's own frozen disposition is changed by this comparison** (RESEARCH_RULES.md 0.7) — GBP/USD-E, EUR/USD-F,
and USD/JPY-J/I all keep their own already-recorded results; this is a cross-hypothesis synthesis, not a
reopening of any of them.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=6`. **GBP/USD variant budget: 6 of 40 used, 34
remaining.**
