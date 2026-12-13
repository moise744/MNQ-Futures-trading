# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis G Pre-Registration: CFTC Leveraged-Fund Positioning Extremity (Contrarian Squeeze/Reversal Channel)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 7 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — genuinely new data type and mechanism

**The first hypothesis in this track using CFTC positioning (COT) data** — a primary source explicitly named in
RESEARCH_RULES.md 0.15's own primary-source list, never yet used in this track. Sourced from Kathy Lien seed #58
(`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` §2v): **"extreme COT speculative positioning as a
precursor to a squeeze/reversal"**, discussed specifically around anticipated central-bank intervention
("bearish Yen bets at the highest level since 2007... this is exactly the type of positioning they'd want to
intervene at, for maximum bang for their buck"). Genuinely distinct from every other mechanism tested in this
track: not a macro/fundamental predictor (yields, oil, VIX), not a calendar effect, but a **contrarian
crowded-positioning** channel — the claim is that extremity of speculative positioning itself, regardless of
its underlying cause, predicts a subsequent reversal.

**New reusable data infrastructure built this trial**: `scripts/build_cftc_cot_corpus.py` downloads and parses
CFTC's own public "Traders in Financial Futures" (TFF) report
(`https://www.cftc.gov/files/dea/history/fut_fin_txt_<year>.zip`), extracting the Leveraged Money long/short
position columns for three currency futures contracts (Japanese Yen 097741, Euro FX 099741, British Pound
Sterling 096742 — all CME-listed), producing `data/cftc_cot/<symbol>_tff_weekly.csv`. **A genuine, disclosed
data-availability limit** (RESEARCH_RULES.md 0.18): the TFF report's own Asset-Manager/Leveraged-Money breakdown format
does not exist before 2010 (2009 returns HTTP 404, confirmed via direct request) — this is a structurally
different, more granular report than the older "legacy" COT format, not merely a download failure. **A second,
disclosed data-quality quirk**: the 2010-2012 files' own column header is labeled `Report_Date_as_MM_DD_YYYY`,
but the actual data in that column is already in YYYY-MM-DD format in every year checked (including 2010-2012)
— a stale/incorrect CFTC header label, not a real format difference; the parser uses the data as-is, with no
reformatting needed, verified by direct inspection of sample rows from 2010, 2011, and 2012.

## 2. Mechanism, named participant, and sign — worked through explicitly to avoid sign confusion

**Mechanism**: when leveraged-fund speculators (a CFTC-reported category distinct from commercial hedgers) hold
an extreme net position in either direction, that position is "crowded" — vulnerable to forced unwinding via
margin calls, stop-outs, or (per the seed's own specific framing) policy intervention targeting exactly this
kind of positioning for maximum market impact. The theory predicts price subsequently moves *against* the
crowd's own net bet, squeezing the position.

**Sign derivation, worked through explicitly using the seed's own example**: "leveraged funds heavily bearish
JPY" means net short JPY futures (`net_lev_position = long_contracts − short_contracts` very **negative**,
since a short-JPY-futures position profits from JPY depreciation, i.e. USD/JPY appreciation — a "bullish
USD/JPY" positioning stance). The seed frames this specific extreme as inviting intervention "for maximum bang
for their buck" — i.e., a policy action or organic squeeze that pushes USD/JPY back **down** against the
crowd's own bullish-USD/JPY bet. So: `net_lev_position` very negative → predicted forward USD/JPY return
**negative**. Symmetrically, `net_lev_position` very positive (crowded long-JPY / bearish-USD/JPY positioning)
→ predicted forward USD/JPY return **positive** (a squeeze pushing USD/JPY back up against the crowd's own
bearish bet). **Both cases move the predictor and the forward return in the same direction** — this is not a
sign error; a positive correlation between the *raw signed* positioning level and the *signed* forward return
is exactly what this specific contrarian-reversal theory implies, precisely because the reversal always runs
counter to whatever direction the crowd's own position implies for the currency.

**Named participant**: the crowded leveraged-fund cohort itself, which is forced to unwind (buy back if short,
sell if long) once the anticipated squeeze/reversal begins — a mechanically self-reinforcing participant,
distinct from every other named participant in this track's own prior hypotheses.

**Sign, stated in advance**: **positive** — the z-scored net leveraged-money position level predicts the
forward USD/JPY return in the *same* direction (per the sign derivation above).

## 3. Construction — frozen, a genuinely new template for this track

**Predictor**: `z[t] = (net_lev_position[t] − rolling_mean_52w[t]) / rolling_std_52w[t]`, a causal (backward-
looking only) 52-week rolling z-score of the weekly net leveraged-money position, computed from
`data/cftc_cot/usdjpy_tff_weekly.csv`. The z-score (rather than the raw level) is used because raw contract
counts are not stationary over a 16-year sample (overall market participation and open interest have grown
substantially) — normalizing against a trailing 52-week window measures genuine *relative* extremity, not
merely a long-run trend in participation size, disclosed here as an engineering judgment (RESEARCH_RULES.md 0.5).

**No-lookahead handling, explicit**: the CFTC's own `report_date` is a Tuesday as-of date; the report is
publicly released the following Friday (a standard, well-documented ~3-business-day publication lag). To avoid
any lookahead, the predictor is treated as available no earlier than `report_date + 3 calendar days`. The
forward return window is `report_date + 3 days` (predictor-available date) to `report_date + 10 days` (one
week later) — i.e., a genuinely forward-looking one-week return computed only from the point the positioning
data became public. Both endpoints are mapped to the next available USD/JPY trading-day close via a
forward-looking `merge_asof` (never backward), so a predictor date landing on a weekend correctly resolves to
the following Monday's close, not the preceding Friday's.

## 4. Sample period and split — a data-availability-justified departure from this pair's own prior boundaries, disclosed explicitly

**Development: 2011-01-01 → 2021-12-31** (not 2008, per §1's disclosed CFTC data-availability limit; the start
is additionally shifted a few months past the raw 2010-07-20 data start to allow the 52-week rolling z-score a
full burn-in window before any signal is used). **Validation: 2022-01-01 → 2024-12-31** (unchanged from every
other USD/JPY hypothesis in this track, for comparability). **Holdout (reserved, untouched): 2025-01-01 →
present.** This is a legitimate, disclosed departure from this pair's own standard 2008-2021 development
boundary (RESEARCH_RULES.md 0.19) — required by the data source itself, not chosen for convenience or to improve any
result, since no result has been seen at the time this boundary is set.

## 5. Statistical test and decision rule — identical structure to prior hypotheses

Gate 1 (dev block, one-week horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **positive**. Gate 2
(validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1
first passes. Per this track's own standing caution (`reports/FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_
CHARACTERIZATION.md`), any Gate-2-only pass is read with elevated default skepticism.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; a weekly-resolution signal, so any future
  signal/entry research would need its own timeframe-compatibility check per 0.16).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_G_cot_positioning_extremity"`, phase 5, trial 7 of the declared 40.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A different rolling-window length for the z-score, a different lag convention, a magnitude-only (unsigned)
construction, or testing on EUR/USD or GBP/USD (both already have their own CFTC data extracted and ready) would
each be a new, separately-logged hypothesis, not a variant of this one.

## 8. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Weekly
resolution only — no claim about whether this signal would translate to a faster execution timeframe.
