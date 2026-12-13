# Evidence-Gathering: NVDA Lagged Return → Next-Day MNQ Move — 2020-Dominated, Not Escalated

**Not a pre-registered hypothesis test. No variant-budget cost.** A new, reusable data asset was built and
verified (`scripts/download_nvda_full_history.py`, `data/external_macro/nvda_daily_full_history.csv`, split-
adjusted NVDA close, 1999-2026, boundary-checked against both the 2021 4-for-1 and 2024 10-for-1 splits to
confirm no spurious price discontinuity) — distinct from the already-tested, event-conditioned mega-cap-
earnings-reaction hypotheses (AA/GG/HH, which test a SPECIFIC earnings-date reaction, not an ongoing daily
lead-lag relationship). Motivated by the classic academic large-cap-to-index lead-lag/information-diffusion
literature (Lo & MacKinlay 1990 and successors) and NVDA's own outsized, growing Nasdaq-100 index weight.

## Method

NVDA's own daily log return on day t, paired with MNQ's own RTH move on the next available trading day
(no lookahead), dev block 2020-2023.

## Result — a 2020-dominated, unstable pattern, not a genuine signal

Pooled: r=-0.0270, p=0.3927, n=1,005 — a clean null. **Year breakdown**: 2020 alone shows a strong, decisively
significant, WRONG-signed (relative to a mechanical-continuation prior) relationship (r=-0.2664, p=0.0000,
n=253); 2021 (r=-0.0435, p=0.4916), 2022 (r=+0.0521, p=0.4110), and 2023 (r=+0.0922, p=0.1467) show no
consistent pattern, none individually significant, and not even a consistent sign across the three years.

## Disposition

**Not escalated to a formal trial.** This matches the exact single-year-dominance signature this project has
repeatedly flagged as a disqualifying red flag before spending budget (the same pattern already documented for
several other candidates this session, e.g. WWWWW's own diagnostic and the opening "rug pull" reversal
candidate) — a real, well-powered pooled test would very likely fail given 2021-2023's own complete absence of
a consistent relationship. Not pursued further per RESEARCH_RULES.md 0.7/0.21.

## What is preserved for future use

`data/external_macro/nvda_daily_full_history.csv` — a new, reusable, split-adjusted NVDA price asset,
independent of this candidate's own null outcome, available for any future NVDA-related hypothesis.
