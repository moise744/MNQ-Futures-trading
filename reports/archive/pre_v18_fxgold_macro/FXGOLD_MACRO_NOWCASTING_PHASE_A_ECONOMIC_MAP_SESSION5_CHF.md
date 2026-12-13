# FX Macro Nowcasting Program — Phase A/B Discovery, Session 5: CHF Trade-Statistics Chain

**RESEARCH_RULES.md Part I. Discovery-phase work only — no hypothesis pre-registered, no formal test run, not logged
against any variant budget.** Continues from Sessions 1 (NZD, AUD), 2 (CAD), 3 (JPY), and 4 (GBP) — CHF was
queued next, per Part I §3's own explicit correction of the popular assumption that Swiss trade is dominated by
watches, when chemicals/pharmaceuticals is in fact the country's overwhelmingly dominant export category.

## Mechanism (Part I §13's causal graph), and the popular-assumption correction verified

**Chemicals and pharmaceuticals account for ~53% of total Swiss exports** (CHF 152bn in the most recent full
year, per a Swiss government SME-portal news item confirmed via search) — the watch industry, while real and
visible, is a materially smaller share of the country's actual trade structure. Chain: pharmaceutical/chemical
production and shipment volumes → Swiss customs declarations → Federal Office for Customs and Border Security
(BAZG, formerly the Swiss Federal Customs Administration) compilation → monthly trade statistics, with an
explicit provisional/definitive two-stage status (found this session, below) → informs SNB policy-relevant
growth/trade-balance readings → CHF.

## Primary source found and verified — genuinely bulk, not dashboard-only

**BAZG's own open-data publication via opendata.swiss (CKAN-based catalog)**, not merely the SwissImpex
dashboard (a visualization tool, launched 18 December 2025, free/no-registration but not itself a bulk-data
source). The dashboard's own English press-release page yields only annual releases and gave no monthly
publication-lag information directly — **resolved by querying opendata.swiss's own CKAN API directly**
(`ckan.opendata.swiss/api/3/action/package_search`), which returned genuine, direct, working file URLs
(`ocean.nivel.bazg.admin.ch` and `ocean.bazg.admin.ch`, both real BAZG-operated subdomains) that the plain HTML
page (JS-rendered, returned an "Authorization Error" from the naive `package_show` slug lookup) did not
surface directly.

**Downloaded and verified, not assumed from search results**: `TN8_VK_IMP_en.zip` (27.2MB) and
`TN8_VK_EXP_en.zip` (16.7MB) — "Goods: Foreign trade by tariff number / modes of transport," genuine ZIP
archives, each containing a large (160MB uncompressed for exports) properly-structured CSV: `Traffic_direction;
year; quarter; Quarter_txt; month; Month_txt; Tariffnumber8; Tariffnumber8_Txt; Country_isoAlpha2; Country_num;
Country_txt; Mode_of_transport_num; Mode_of_transport_txt; Supplementary_unit_code; Supplementary_unit_txt;
Supplementary_quantity; Quantity_kg; Value_CHF; Value_EUR; Value_USD; status; Update`. Cached at
`data/chf_trade_stats/`.

## A genuine, disclosed two-stage provisional/definitive structure — and a confirmed short lag

**Parsed properly with pandas (not naive shell field-splitting, which broke on quoted-text fields containing
embedded delimiters — caught and corrected mid-session)**: this specific resource covers **2026 only, January
through July** (547,899 export rows) as a rolling current-year snapshot, not the full historical archive —
**99.8% of rows carry `status = "prov"` (provisional)**, explicitly disclosing the same kind of two-stage
release structure already found for Japan (Session 3), though the "definitive" counterpart status value was
not observed in this snapshot (plausibly appearing only once a later revision cycle overwrites the current
year's own early months — not checked this session). **The file's own `Update` timestamp is
2026-08-12T18:09:38, and its most recent covered period is July 2026** — a **~12-day lag** from month-end
(July 31) to this data being available, all still marked provisional. This is comparable to CAD's own EIA lead
(~12 days) and meaningfully faster than JPY's provisional trade release (~18 days) — though, unlike JPY's
partial-period-within-month structure, this is a genuinely FULL month's own data, just still labeled
provisional (presumably subject to later revision, consistent with many customs statistics regimes).

**One disclosed, honest scope limitation**: the full historical archive advertised on opendata.swiss's own
dataset page ("Swiss exports and imports by tariff number and country — monthly data since 1988") was
confirmed to exist as a distinct catalog entry, but its own exact bulk-download resource structure was **not
resolved this session** — the CKAN keyword search that successfully found the `TN8_VK` current-year files did
not surface that specific 1988-onward package by name; a more targeted CKAN query, or the SwissImpex query
interface itself (parameterized, not a static file), is the natural next step, not yet attempted.

## Data accessibility — confirmed free, no registration, no auth

Every file downloaded this session required only a standard browser user-agent header — no API key, no
CKAN authentication, no paywall. Genuinely bulk (a full national trade-flow CSV, not a dashboard snapshot),
distinguishing this cleanly from NZD's own GDT paywall dead-end (Session 1).

## What this session establishes

A real, verified, free, bulk-downloadable primary source for Swiss trade data exists, with an explicit
provisional-status disclosure and a confirmed ~12-day lag for the most recent month — but **the specific,
usable, pharma/chemical-filtered, multi-year historical time series needed to actually build a candidate
predictor has not yet been constructed** — this session found and verified the raw source and its earliness
property, not yet the finished aggregate series. **Not yet checked for the "already priced" question.** No
CHF/USD infrastructure exists yet in the Dukascopy downloader (unlike GBP/CAD/JPY, which reuse already-owned
USD-cross data) — genuinely new, matching NZD/AUD's own still-open infrastructure state from Session 1. No
hypothesis proposed.

## Addendum (2026-09-02, later session) — the 1988-onward archive located, but deliberately not pulled: a size/proportionality finding, not a dead end

**Located, via a more targeted CKAN query**: `waren-aussenhandel-nach-tarifnummer-land` ("Goods: Foreign trade
by tariff number / country"), a distinct BAZG dataset from Session 5's own `TN8_VK` (which adds a mode-of-
transport breakdown) — resources at `ocean.nivel.bazg.admin.ch/open-data-reports/TN8_EXP_en/TN8_EXP_en.zip`
and its `TN8_IMP` counterpart. **A real download was started and directly measured, then deliberately stopped
once its scale became clear**: the exports ZIP alone reached **352MB compressed within ~90 seconds** and was
still growing — extrapolating from the `TN8_VK` snapshot's own observed ~10x compression ratio (16.7MB zip →
160MB CSV for just 7 months of 2026), the full 1988-2026 exports file alone would plausibly decompress to
several gigabytes, with imports comparable or larger. **This is a genuine, disclosed proportionality finding
(RESEARCH_RULES.md Part II §II.1's own capital-neutral-but-proportionate discipline, applied here to compute/storage
effort rather than capital)**: pulling and parsing a multi-gigabyte tariff-line-level archive is exactly the
kind of heavy infrastructure build this project's own established precedent (CAD Session 2: "only the test
range is downloaded... full history deliberately not yet pulled") reserves for once a candidate is genuinely
ready to leave Discovery — not attempted reflexively here, especially against the backdrop of this session's
own broader pattern (CAD and GBP's own raw-correlation leads both just closed as honest nulls, Sessions 2/4
addenda) that argues for caution before investing further heavy effort in any single candidate.

**A smaller, genuinely useful annual total (not filtered by product) was found and verified instead**:
BAZG's own "Swiss foreign trade, 1980-2025" (`bazg.admin.ch/dam/en/sd-web/pUgOGF9OjS49/2_2_Wert_EXPIMP_en.xlsx`)
— a real 23KB file, annual (not monthly) total imports/exports/re-exports in CHF millions, 1980-2025, cached at
`data/chf_trade_stats/bazg_total_exp_imp_1980_2025.xlsx`. **Confirmed not directly usable for this candidate**:
no product-category breakdown (no way to isolate pharma/chemical from the total), and annual rather than
monthly resolution — useful only as a very coarse total-trade cross-check, not as the pharma/chemical-specific
monthly nowcasting series this chain actually needs.

**Honest disposition**: the full 1988+ archive is confirmed to exist and be technically accessible (no
paywall, no auth) — CHF is not closed the way NZD's GDT lead was — but is **deliberately deferred** on
proportionality grounds, not abandoned. A future session ready to invest in this specific candidate should
pull only the pharma/chemical-relevant tariff-number range (HS chapters ~28-30) via a filtered/streamed
download or the SwissImpex parameterized query interface, rather than the full unfiltered archive.

## Next steps

- **CHF's own predictor-series construction remains open but is now explicitly deferred**, not actively
  pursued further absent a filtered/streamed access path to just the pharma/chemical tariff range.
- Add `USDCHF` (or `EURCHF`, whichever convention this track's own existing pairs use — check EURUSD/GBPUSD's
  own established quoting convention first) to `xauusd-dukascopy-downloader/instruments.py` only once the data
  side is actually ready — still deliberately deferred.
- With CAD, GBP, JPY, and (partially) EUR all now carrying at least one honest-null or inconclusive result,
  and CHF now explicitly deferred on proportionality grounds, the program's own next most productive
  directions are: NFCI (the untouched USD-side weekly candidate, Session 7), a first cross-sectional "daily
  economic map" synthesis (Part I §6), or a genuinely new, independently-motivated construction for an
  already-tested candidate (not a reflexive retry).
