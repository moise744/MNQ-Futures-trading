# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis I Pre-Registration: FOMC Meeting-Tier Volatility Impact (SEP vs. Intermeeting Decisions)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 9 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new claim TYPE, not just a new predictor

Sourced from Kathy Lien Research Foundation seed #59 (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`
§2ac): **"only four Fed meetings (the quarterly March/June/September/December Summary-of-Economic-Projections
[SEP] meetings) are described as carrying systematically more market-moving weight than intermeeting
decisions."** Genuinely distinct from every prior hypothesis in this track in TWO ways, not just one (RESEARCH_RULES.md
0.19): (1) a new mechanism family — central-bank meeting-*tier* classification, not a continuous macro
predictor, risk-sentiment index, calendar month, or positioning measure; (2) a new **claim type** — this tests
market-moving **magnitude/impact** (does the SEP-meeting reaction tend to be larger, in either direction, than
the intermeeting reaction), not directional forecasting. Every prior hypothesis in this track predicted the
*sign* of a forward return; this one predicts the *size* of an already-realized reaction window.

**New reusable data infrastructure extended this trial**: `scripts/download_fomc_calendar.py` (originally built
for the XAU/USD track, 2008-2018 only) extended to 2008-2020 by adding 2019-2020 to its own already-verified
Fed-historical-calendar-page parser. **A genuine, disclosed data-availability limit** (RESEARCH_RULES.md 0.18): the
Fed's own "historical calendar" archive pages (`federalreserve.gov/monetarypolicy/fomchistorical<year>.htm`)
return HTTP 404 for 2021 onward, confirmed by direct request — this specific verified source does not currently
extend into this track's own standard 2022-2024 validation window, so **this hypothesis uses a data-availability-
justified split confined entirely within 2008-2020** (§4), not the standard three-way split used elsewhere in
this track. **A second, real parsing bug caught and fixed during the extension**: 2020's own page includes two
COVID-era emergency ("unscheduled") meetings and one regularly-scheduled meeting the Fed itself cancelled in
favor of those emergency actions — the existing parser (already built for 2008-2018, which had no such cases)
crashed on the new date-format string until an explicit exclusion for `"(unscheduled)"` and `"(cancelled)"`
meetings was added, mirroring the parser's own pre-existing "Conference Call" exclusion logic. Verified by
direct inspection of the raw saved HTML (`data/external_macro/fomc_raw_html/fomchistorical2020.htm`), not
assumed. Result: 103 total scheduled meetings, 2008-01-30 through 2020-12-16 (2020 itself shows 7, not 8,
meetings — correctly one fewer, since the cancelled meeting is properly excluded).

## 2. Mechanism, named participant, and sign

**Mechanism**: the Fed's own SEP meetings (a subset of regular FOMC meetings, occurring quarterly) are
accompanied by updated economic projections and a press conference at every SEP meeting in the post-2019 era —
providing markets with materially more new information than an intermeeting decision (a policy decision with
only a brief statement, no updated projections). More new information should produce, on average, a larger
absolute price reaction, independent of its direction.

**Named participant**: no single specific counterparty is named — this is a market-wide information-processing
claim (more genuinely new information → larger aggregate repricing), the same kind of diffuse-participant claim
already disclosed for this track's own calendar-seasonality hypothesis (E).

**Sign, stated in advance**: this hypothesis does not predict a directional sign — it predicts a **magnitude
comparison**: mean |return| around SEP meetings > mean |return| around intermeeting decisions.

## 3. Construction — frozen, a genuinely new statistical-test shape for this track

For every FOMC meeting date, classify as **SEP** (calendar month ∈ {3, 6, 9, 12} — a disclosed, standard
proxy for the actual SEP designation, not the Fed's own official quarterly-meeting flag, since that flag is
not present in this project's own extracted data; the March/June/September/December pattern matches the SEP
cadence in every year checked in this dataset) or **intermeeting** (all other months). For each meeting,
compute the 2-day reaction window return: `reaction_ret = ln(close[meeting_date + 1]) − ln(close[meeting_date
− 1])` (from the trading day before the meeting to the trading day after, capturing the full statement/press-
conference reaction without requiring intraday timestamps), then take its absolute value `|reaction_ret|`.

**Statistical tool**: `block_bootstrap_difference` (mean |SEP reaction| − mean |intermeeting reaction|), the
same tool already used for Hypothesis E's own calendar-seasonality test — a difference-of-group-means design,
not a correlation.

## 4. Sample period and split — a data-availability-justified departure, confined to 2008-2020

**Development: 2008-01-01 → 2016-12-31** (72 meetings). **Validation: 2017-01-01 → 2020-12-31** (31 meetings).
**No holdout is claimed for this hypothesis** — the underlying FOMC-date source does not currently extend past
2020, so this track's own standard 2025-present reserved holdout cannot be constructed for this specific
hypothesis; this is disclosed explicitly rather than silently substituting a different period. A future
extension of the FOMC-date pipeline to 2021+ (via a different verified source, since the current one 404s) would
be required before this hypothesis could be tested on this track's own standard validation/holdout windows —
named as a legitimate future infrastructure task, not attempted here.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference(SEP_reactions, intermeeting_reactions, block_size_a=1,
block_size_b=1)` (each meeting is treated as its own independent block — FOMC meetings are, by construction,
non-overlapping discrete events roughly 6 weeks apart, unlike the overlapping daily-return series used
elsewhere in this track), α=0.05, one-tailed positive (SEP mean > intermeeting mean). Gate 2 (validation
block): same construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — a volatility/impact-magnitude finding, not a directional
  trading signal; any future signal/entry research would need its own separate directional component).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_I_fomc_meeting_tier_impact"`, phase 5, trial 9 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing, and
critically, **no directional prediction of any kind** — a SUPPORTED result here would establish only that SEP
meetings produce larger reactions on average, saying nothing about which direction any individual reaction
goes. The month-based SEP proxy (§3) is disclosed as an approximation, not the Fed's own official designation.
