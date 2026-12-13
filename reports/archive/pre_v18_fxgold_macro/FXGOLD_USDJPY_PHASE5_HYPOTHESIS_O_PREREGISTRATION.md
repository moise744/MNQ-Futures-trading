# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis O Pre-Registration: NFP Release-Day Volatility Impact

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 15 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new scheduled-event type, mirroring Hypothesis I's own successful design

This track's only SUPPORTED hypothesis to date, USD/JPY Hypothesis I (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_
I_RESULTS.md`), tested whether FOMC meetings carrying more information content (quarterly SEP meetings) produce
LARGER 2-day price reactions than intermeeting decisions — a magnitude/impact-comparison claim, not a
directional one, tested via `block_bootstrap_difference`. **This hypothesis applies the identical statistical
design to a genuinely new scheduled-event type**: the monthly US Non-Farm Payrolls (NFP) release, one of the
most consistently emphasized scheduled releases throughout the Kathy Lien corpus (the entire "two-branch
conditional reactive-trading process," first logged §2a and reconfirmed operationally around NFP specifically
multiple times across this study) — yet, notably, **no prior hypothesis in this track has tested NFP's own
scheduled-event magnitude/impact directly** (every FOMC-family hypothesis used FOMC dates; NFP itself has not
yet been used as the event classifier).

**Mechanism**: NFP is widely regarded as the single most closely-watched monthly US macro release (a composite,
timely read on labor-market health, feeding directly into Fed policy expectations) — the resulting information
surprise is expected to produce a measurably larger short-horizon price reaction in USD/JPY than an ordinary,
non-NFP trading day, simply because NFP release days carry more genuine new information than the average day.

**Named participant**: not a specific counterparty (this is a magnitude/impact claim, not a directional one,
matching Hypothesis I's own explicit non-directional framing) — the claim is about information-content-driven
volatility, not about who structurally loses.

**Sign, stated in advance**: **positive** — mean absolute 2-day price reaction (|log return| from the release
day's open through 2 trading days later) is larger on NFP release days than on ordinary (non-NFP) days.

## 2. Data — reused, extended by a disclosed amount

`data/external_macro/nfp_release_dates.csv` (originally built for XAU/USD Hypothesis H30, extended once already
through 2023-12 for MNQ Hypothesis W) is **extended a second time this session, through 2024-12**
(`scripts/extend_nfp_calendar_2024.py`, reusing the identical, already-verified BLS archived-PDF-probe method —
no new data-access method), so the same calendar covers this track's own standard 2022-2024 validation block in
full, matching the same extension discipline already applied to the FOMC-date corpus (`scripts/
extend_fomc_calendar_2021_2025.py`).

## 3. Construction — frozen

For each NFP release date `d` (2008-2024), compute the 2-day absolute log return from `d`'s own market open
through the close 2 trading days later, `|ln(close[d+2]) − ln(open[d])|`. **Group A = NFP release days.**
**Group B = ordinary days**: for every non-NFP trading day `d'`, compute the identical 2-day absolute log
return construction, `|ln(close[d'+2]) − ln(open[d'])|` — the same construction already used for Hypothesis I's
own FOMC-vs-intermeeting comparison, applied here to NFP-vs-ordinary instead.

**Statistical tool**: `block_bootstrap_difference` (mean Group A − mean Group B), `block_size=5`.

## 4. Sample period and split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31 (now fully covered by
the extended NFP calendar). Holdout: 2025-present, reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed positive (Group A mean > Group B mean).
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a volatility/magnitude finding only, explicitly
  NOT a directional trading signal, matching Hypothesis I's own explicit disclosure standard).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_O_nfp_volatility_impact"`, phase 5, trial 15 of the declared 40. Logged via
`engine/fxgold_usdjpy_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2), a magnitude/volatility-impact finding, NOT a directional trading signal — says nothing
about which way price moves, only whether it moves further than an ordinary day, exactly matching Hypothesis
I's own disclosure standard. Not cost-net, not yet a strategy. No claim about NFP's relative impact compared to
FOMC meetings (a separate, not-yet-tested comparison) — this hypothesis tests NFP against an ordinary-day
baseline only, not against FOMC days directly.
