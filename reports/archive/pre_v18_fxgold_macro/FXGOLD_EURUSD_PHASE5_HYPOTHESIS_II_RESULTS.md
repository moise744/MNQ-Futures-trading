# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis II Results: CPI Release-Day Volatility Impact

**Pre-registered as:** `reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_II_PREREGISTRATION.md`. **Disposition: NOT
SUPPORTED** per the frozen two-gate rule — but a materially more interesting split result than USD/JPY-GG's
own decisive null on the identical construction.

## Result

| Gate | Block | CPI days (n, mean|2d|) | Ordinary days (n, mean|2d|) | Difference | p | Significant? | Correctly signed? |
|---|---|---|---|---|---|---|---|
| 1 | Dev 2008-2021 | 147, 0.006603 | 4,220, 0.006895 | **−0.000292** | 0.5872 | No | **No** |
| 2 | Validation 2022-2024 | 36, 0.008782 | 901, 0.005727 | **+0.003055** | **0.0004** | **Yes** | **Yes** |

**Gate 1 fails outright** — CPI days show a marginally *smaller*, not larger, average 2-day reaction than
ordinary days over 2008-2021, though far from a decisive rejection (p=0.5872, wide CI comfortably containing
zero in both directions). **Gate 2 passes decisively and independently** — CPI days in 2022-2024 show a
substantially larger average reaction (+0.31pp), a strong, well-powered result (p=0.0004, CI entirely above
zero). Per the frozen decision rule, Gate 2's own strength does not rescue Gate 1's failure — overall NOT
SUPPORTED, disclosed exactly as specified, not reinterpreted after the fact.

## Interpretation

**A genuinely different, more interesting failure shape than USD/JPY-GG's own comparable result.** USD/JPY's
own CPI test showed an essentially-exact-zero development block (diff=+0.000119, p=0.9500) and a correctly-
signed-but-far-from-significant validation block (diff=+0.001294, p=0.3652) — a clean, decisively uninformative
null in both blocks, joining the NFP family's own null shape (Hypothesis O) rather than the FOMC family's own
strong result (Hypothesis I). **EUR/USD instead shows a split pattern**: a weak, wrong-signed development block
alongside a strong, independently significant validation block (p=0.0004) — a materially larger and more
significant validation-block point estimate than USD/JPY's own comparable result, and, notably, larger than
several of this track's other already-closed validation-block "passes" elsewhere in the discount-rate-channel
and dollar-momentum families.

This split shape (dev-fails/validation-passes) is now a recurring pattern across this track — already
documented extensively for USD/JPY's own yield/oil/calendar family (traced there to USD/JPY's own confirmed
2022-2024 statistical-outlier regime) and, this session, for the pooled RSAFS family (Hypothesis JJ). Whether
EUR/USD's own CPI-magnitude effect is similarly concentrated in a macro-anomalous recent window, or reflects
something more specific to EUR/USD's own 2022-2024 behavior (a period that included the ECB's own historic
first-ever 75bp hike and the most aggressive ECB tightening cycle in its history — a plausible, undecided
explanation, not tested here), is a legitimate open question. Per RESEARCH_RULES.md 0.7, not chased into a same-round
follow-up or re-specification.

## Cross-pair replication

Given the genuine interest of this split result — a materially stronger validation-block pass than either of
this family's other two legs so far — replication on GBP/USD is well-motivated (0.21) and pursued in the same
round, budget permitting (7 of 40 GBP/USD trials remaining). See
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_[next]_RESULTS.md` if run.

## Variant budget

`FXGOLD_EURUSD_II_cpi_volatility_impact`, trial_id 35, phase 5. EUR/USD variant budget: **35 of 40 used, 5
remaining.**
