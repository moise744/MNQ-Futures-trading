# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis II Pre-Registration: CPI Release-Day Volatility Impact

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 35 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A direct cross-pair replication of USD/JPY Hypothesis GG
(`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_GG_RESULTS.md`), reusing the now-extended CPI calendar
(`data/external_macro/cpi_release_dates.csv`, 2008-01 through 2024-12, 183 releases) — the third of this
track's own scheduled-event-magnitude family (after FOMC meeting-tier, SUPPORTED, and NFP, NOT SUPPORTED) to
be tested on EUR/USD, closing the gap the consolidated-synthesis document explicitly flagged as pending.

## 1. Candidate and mechanism family — identical construction to USD/JPY-GG, no new data needed

Identical mechanism and design to USD/JPY-GG: does a scheduled CPI release day carry a systematically LARGER
2-day price reaction than an ordinary day, independent of direction — a magnitude/impact-comparison test, not
a directional correlation, matching the same design already used for the FOMC meeting-tier family (Hypothesis
I, SUPPORTED) and the NFP family (Hypothesis O, NOT SUPPORTED — a decisive, essentially-exact-zero null on
USD/JPY). **USD/JPY's own CPI result (Hypothesis GG) was itself a decisive null** — dev block diff=+0.000119,
p=0.9500 (essentially exact zero); validation diff=+0.001294, p=0.3652 (correctly signed but far from
significant) — joining NFP's own null shape rather than FOMC's own strong result. This replication tests
whether that pattern holds for EUR/USD too, or whether — as has happened for several other families this
track has tested (the FOMC-vs-NFP magnitude comparison, the NFP-magnitude test itself) — a different pair
shows a genuinely different result.

**Named participant**: unchanged from this track's own rate-differential and FOMC/NFP-magnitude families —
rate-sensitive global capital repricing ECB (and, secondarily, Fed) policy expectations off a scheduled US
inflation print.

## 2. Construction — frozen, identical to USD/JPY-GG, no quoting-convention flip needed

For each CPI release date, the absolute log return from that day's open to the close 2 trading days later
(`|2-day price reaction|`), reused verbatim from Hypotheses I/O/GG. Compared against the same statistic on
every ordinary (non-CPI) trading day in the same block. **No sign flip is needed for this family** (unlike the
directional-correlation predictors elsewhere in this track) since the statistic being compared is an absolute
magnitude, not a signed return — this matches the FOMC (I/E/E) and NFP (O/Q/Q) families' own precedent.

**Statistical tool**: `block_bootstrap_difference` (`engine.features.significance`), identical to Hypotheses
I/O/GG.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference` on (CPI-day, ordinary-day) `|2-day reaction|`, α=0.05,
predicted sign positive (CPI days show LARGER average reactions). Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2) — a volatility-magnitude finding, not a directional
  trading signal.

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_II_cpi_volatility_impact"`, phase 5, trial 35 of the declared 40. Whether to
replicate on GBP/USD (7 of 40 remaining) will be decided after this result. USD/JPY's own critical scarcity
(3 remaining) means this family is already closed for that pair (Hypothesis GG) and will not be revisited.

## 6. What this pre-registration explicitly does not claim

If supported, this says only that CPI release days carry systematically larger 2-day reactions than ordinary
days for EUR/USD — it says nothing about direction, is not yet cost-net, not execution-tested. Raw edge only
(0.2/0.20). No result from USD/JPY-GG is assumed to transfer here (RESEARCH_RULES.md 0.12) — a genuinely independent
test on this pair's own data.
