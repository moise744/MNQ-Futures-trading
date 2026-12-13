# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis HH Pre-Registration: CPI Release-Day Volatility Impact

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 34 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). The third and final leg of the CPI-volatility-impact replication
begun with USD/JPY Hypothesis GG (a decisive null, both gates) and EUR/USD Hypothesis II (a genuinely
interesting split — Gate 1 fails weakly wrong-signed, Gate 2 passes decisively at p=0.0004). This trial
completes the 3-pair picture for the CPI leg of this track's own scheduled-event-magnitude family (alongside
the already-completed FOMC and NFP legs).

## 1. Candidate and mechanism family — identical construction to USD/JPY-GG and EUR/USD-II, no new data needed

Identical mechanism and design: does a scheduled CPI release day carry a systematically LARGER 2-day price
reaction than an ordinary day, independent of direction. Reuses `data/external_macro/cpi_release_dates.csv`
(2008-01 through 2024-12, 183 releases) — no new data acquisition needed. **Motivated directly by EUR/USD-II's
own genuinely interesting split result** (a strong, independently significant validation-block pass, p=0.0004,
alongside a weak wrong-signed development block) — this replication tests whether GBP/USD shows the same
split shape, USD/JPY's own decisive-null shape, or a third, distinct pattern, exactly the kind of question this
track's own established practice (FOMC-vs-NFP, RSAFS, dollar-momentum families) has repeatedly found
informative to resolve with a third leg.

**Named participant**: unchanged — rate-sensitive global capital repricing BoE (and, secondarily, Fed) policy
expectations off a scheduled US inflation print.

## 2. Construction — frozen, identical to USD/JPY-GG and EUR/USD-II, no quoting-convention flip needed

For each CPI release date, the absolute log return from that day's open to the close 2 trading days later
(`|2-day price reaction|`), reused verbatim. Compared against the same statistic on every ordinary (non-CPI)
trading day in the same block. No sign flip needed (an absolute-magnitude comparison, not a signed-return
correlation).

**Statistical tool**: `block_bootstrap_difference` (`engine.features.significance`), identical to Hypotheses
I/O/GG/II.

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
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_HH_cpi_volatility_impact"`, phase 5, trial 34 of the declared 40. This completes
the CPI-volatility-impact replication across all three pairs — no further leg is planned regardless of this
result.

## 6. What this pre-registration explicitly does not claim

If supported, this says only that CPI release days carry systematically larger 2-day reactions than ordinary
days for GBP/USD — it says nothing about direction, is not yet cost-net, not execution-tested. Raw edge only
(0.2/0.20). No result from USD/JPY-GG or EUR/USD-II is assumed to transfer here (RESEARCH_RULES.md 0.12) — a
genuinely independent test on this pair's own data.
