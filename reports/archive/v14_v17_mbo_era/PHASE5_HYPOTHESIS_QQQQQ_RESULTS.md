# Phase 5 — Hypothesis QQQQQ Results: CPI Release-Day Volatility Impact on MNQ

**Result: NOT SUPPORTED — a decisive null, essentially exact zero, closing this session's own scheduled-
macro-event-magnitude family at 3-for-3 nulls on MNQ.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_QQQQQ_PREREGISTRATION.md`; no definition or threshold was changed after seeing
output. Full script: `scripts/phase5_hypothesis_qqqqq_cpi_magnitude_mnq.py`. **Note**: the script's own printed
console labels read "NFP days"/"NFP - ordinary" — a cosmetic artifact of reusing Hypothesis PPPPP's own
`run_gate` function verbatim, whose print statements were never parameterized for a different event label;
the underlying data and computation genuinely used CPI dates throughout (verified directly — `cpi_raw` is
read from `data/external_macro/cpi_release_dates.csv`, and the self-test independently confirmed the correct
CPI date set is what gets tagged Group A). No result is affected by this labeling artifact.

## 1. What was tested

Whether CPI release days carry a larger `|2-day reaction|` than ordinary (non-CPI) trading days on MNQ —
the third and final leg of this session's own scheduled-macro-event-magnitude family, after IIIII (FOMC
meeting-tier) and PPPPP (NFP), both already closed NOT SUPPORTED. Particularly well-motivated by contrast:
on the FX & XAU/USD track, this identical construction produced that track's own single strongest pooled
cross-pair result (Cross-Pair Hypothesis LL, validation Stouffer p=0.0000) — testing whether MNQ shows
anything resembling that CPI-specific strength was directly informative regardless of outcome.

## 2. Result

| Gate | Group | n | mean\|reaction\| | Difference | p |
|---|---|---|---|---|---|
| **Dev (2020-2023)** | CPI days | 47 | 0.01632 | — | — |
| | Ordinary days | 985 | 0.01628 | | |
| | | | | **+0.00004** | **0.8700** |

**Essentially an exact-zero difference, correctly signed but negligible and far from significant.** Gate 1
failed decisively; validation was correctly never touched.

## 3. Interpretation

**This completes a clean, decisive 3-for-3 null pattern on MNQ across every scheduled-macro-event type
tested this session (FOMC meeting-tier, NFP, and now CPI) — a materially different, more uniform picture than
the FX & XAU/USD track's own considerably more varied results for the same three event types** (where FOMC
showed a strong, tightly-clustered cross-pair effect; NFP showed mixed results; and CPI showed the single
strongest pooled result of that entire track). MNQ shows no comparable sensitivity to any of these three
event categories at the |2-day reaction|-magnitude level — a coherent, genuinely informative conclusion about
how this specific instrument absorbs scheduled US macro releases, not three isolated failures to find
something.

## 4. Disposition and next steps

**H_QQQQQ is closed**, and this closes the scheduled-macro-event-magnitude family for MNQ as thoroughly
explored (IIIII, PPPPP, QQQQQ — three event types, three decisive nulls). No further event-type variant of
this construction is well-motivated absent a materially new angle (RESEARCH_RULES.md 0.21). Given the now-critically
scarce remaining budget, future trials should prioritize genuinely different mechanism classes rather than
further magnitude-comparison variants of scheduled releases.

## 5. Variant budget

1 trial logged (`H_QQQQQ_cpi_magnitude_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 146/155.**
