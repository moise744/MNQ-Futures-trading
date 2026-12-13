# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis GG Results: CPI Release-Day Volatility Impact

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_GG_PREREGISTRATION.md`, using the now-extended
`data/external_macro/cpi_release_dates.csv` (183 releases, 2008-01-16 to 2024-12-11, 147 in the development
block, all 36 expected months present in the validation block — see
`reports/FXGOLD_CPI_CALENDAR_EXTENSION_DATA_BLOCKER.md` for the two-round blocker this data required to
resolve, and `scripts/extend_cpi_calendar_batch.py` for the conservative-batch method that finally completed
it).

## Result: **NOT SUPPORTED** — a decisive, uninformative null on the development block, correctly signed but far from significant on validation, materially more decisive than the FOMC meeting-tier family's own strong result and closely matching NFP's own comparable null

## Gate 1 — Development block (2008-2021)

`block_bootstrap_difference` on `|2-day price reaction|`, CPI release days vs. ordinary days.

- CPI days: n=147, mean |2-day reaction| = 0.007059
- Ordinary days: n=4,213, mean |2-day reaction| = 0.006941
- Difference (CPI − ordinary): +0.000119, p=0.9500, CI=[−0.001154, +0.001312]

Correctly signed (predicted positive — CPI days show a larger reaction) but the two groups' own means are
essentially indistinguishable. **Gate 1 FAILS**, decisively.

## Gate 2 — Validation block (2022-2024)

- CPI days: n=36, mean |2-day reaction| = 0.009171
- Ordinary days: n=901, mean |2-day reaction| = 0.007877
- Difference (CPI − ordinary): +0.001294, p=0.3652, CI=[−0.001160, +0.004906]

Correctly signed, a moderate point estimate, but not close to significance. **Gate 2 FAILS.** Overall:
**NOT SUPPORTED**.

## Interpretation

**Contrasted directly with this track's own two prior scheduled-event-magnitude tests**: Hypothesis I (FOMC
SEP-vs-intermeeting meetings) found this track's own second SUPPORTED result — a real, decisive gap in
reaction magnitude by meeting tier. Hypothesis O (NFP-vs-ordinary days) found a decisive, uninformative null,
essentially identical in shape to this result. **CPI joins NFP, not FOMC** — release-day volatility impact for
a monthly inflation print shows no detectable gap over ordinary trading days at this construction, at either
sample size. A plausible, unproven explanation already offered for NFP's own comparable null (this track's
own repeatedly-documented finding that scheduled labor/inflation releases are heavily pre-absorbed via
anticipatory positioning, unlike a full FOMC decision-plus-projections cycle) applies here too, not
independently re-derived.

**Closes the CPI-calendar data blocker's own motivating question**: the two-round-delayed data-collection
effort was worth completing for its own sake (183/204 months recovered, 90% coverage, all validation-block
months present) even though the resulting hypothesis test itself came back null — the CSV itself remains a
useful, reusable asset for any future CPI-anchored hypothesis on this track. A cross-pair replication (EUR/USD,
GBP/USD) is not pursued given the decisive null and all three pairs' own tightening budgets (RESEARCH_RULES.md 0.21).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=37`. **USD/JPY variant budget: 37 of 40 used,
3 remaining.**
