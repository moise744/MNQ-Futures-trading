# FX Macro Nowcasting Program — Phase A/B/C Discovery, Session 2: CAD Oil-Export Chain

**RESEARCH_RULES.md Part I. Discovery-phase work only — no hypothesis pre-registered, no formal test run, not logged
against any variant budget.** Continues directly from Session 1 (`FXGOLD_MACRO_NOWCASTING_PHASE_A_ECONOMIC_MAP_
SESSION1.md`), which queued CAD's own oil/energy-export chain as the next currency to investigate.

## Mechanism (Part I §13's causal graph, worked through explicitly)

Crude oil and its products are Canada's single largest export category by value, overwhelmingly destined for
the United States. A rise in Canadian crude-oil export volumes (or a widening/narrowing of the WTI-WCS price
differential Canadian producers actually realize) plausibly affects Canada's terms of trade, national income,
and BoC policy expectations, ahead of the monthly trade-balance and quarterly GDP releases that would
eventually confirm it. Chain: real production/pipeline-shipment activity → export-authorization-holder
reporting to the Canada Energy Regulator → CER's own monthly published statistics → Canada's own trade-in-
goods release (StatCan) → BoC policy expectation → CAD.

## Primary source found and verified — a genuinely strong result, unlike NZD's or AUD's own session-1 findings

**Canada Energy Regulator (CER) — Crude Oil Exports by Destination, Monthly.** Confirmed via direct download,
not merely a search-result claim: `https://www.cer-rec.gc.ca/open/imports-exports/crude-oil-exports-by-
destination-monthly.csv` — a genuine primary-source government domain, freely accessible (HTTP 200, no auth,
no paywall), pipe/comma CSV, **spanning June 1985 to June 2026 (41 years)**, broken out by US PADD destination
region (I–V) plus "Other" and a "Total" row, in both m3/day and bbl/day. This is a materially more accessible
result than either of Session 1's own two candidates (NZD's GDT paywalled, AUD's Pilbara Ports unverified) —
the first genuinely confirmed-free, bulk, historical, primary dataset this program has produced.

**One disclosed data-quality note**: a small number of early rows (e.g. June 1985, PADD I) are marked
"Confidential" rather than a numeric value — a real, disclosed data-suppression convention (likely a
disclosure-avoidance rule protecting a small number of reporting counterparties), not a download error. The
"Total" row itself appears to be reported directly, not merely summable from the regional breakdown once
confidential cells are involved — this must be accounted for in any future formal construction, not silently
worked around by summing sub-components.

## The publication-lag question — checked, and a genuine open item disclosed honestly

The single most important number for this candidate — how many days after each reference month CER's own data
actually becomes public — was **not** conclusively established this session. The most recent row in the
downloaded file (fetched 2026-09-02) is June 2026, roughly two to three months old relative to today's date.
This is consistent with either a genuine ~2–3-month reporting lag, or simply reflects when this file was last
regenerated relative to CER's own true release cadence (the two are not distinguishable from a single fetch).

For comparison, **Statistics Canada's own official trade-in-goods release** (the downstream, official
benchmark statistic this chain would need to lead) runs on a **roughly 40–47-day lag** under its normal
schedule (e.g., February's data released April 2) — though disclosed as currently disrupted by a US
government-shutdown-driven delay affecting the US customs data StatCan's own release partly depends on,
itself a real, useful fact about this specific chain's own cross-border data dependency, not assumed away.

**Honest disposition**: if CER's own true publication lag is meaningfully shorter than StatCan's ~45 days,
this is a genuinely promising early-information candidate. If it is comparable or longer, it offers no
information-timing advantage over simply waiting for the official release, however clean the data itself is.
**This must be resolved by observing CER's own actual release cadence directly (e.g., checking when the file
itself was updated relative to the reference month it added, ideally across several consecutive months) before
any further construction work — not assumed in either direction.** Named explicitly as the next concrete step
for this specific candidate, not performed in this session.

## What this session establishes

CAD's own core oil-export mechanism has been mapped through the full causal-graph structure. Unlike NZD and
AUD, a genuinely free, primary, historical, bulk dataset has been confirmed and downloaded — a real advance
over Session 1's own two partial results. **The information-timing advantage this chain would actually offer
is not yet established** — this is the disclosed, open, decisive question for a future session, per Part I
§5.4's mandatory "already priced"/earliness check, which this session explicitly did not complete. No
hypothesis is proposed from this session's own work.

## Addendum (same day) — the publication-lag question resolved: CER's own data does NOT lead the official release

Directly checked, per the "next step" named above, via CER's own published release history rather than
inference from a single snapshot: **CER's own reporting deadline for export-authorization holders is the last
day of the FOLLOWING month** (e.g., January's export activity must be reported by end of February) — but the
compiled statistic is not actually published at that point. A concrete, dated example found: **"Crude Oil
Exports – December 2025" was released 2026-02-24** — roughly **55 days after the December 2025 reference
month ended** (Dec 31 → Feb 24).

**This is materially SLOWER, not faster, than Statistics Canada's own official trade-in-goods release**
(§ above: ~34–47 days after month-end across the examples already checked). **CER's own crude-oil-export data,
despite being a granular, genuinely primary source, arrives AFTER the official trade statistic it would need
to lead has already been public and priced — it fails Part I §5.4's mandatory earliness/"already priced"
check decisively, not marginally.**

**Honest disposition, closing this specific candidate**: this exact data source (CER's monthly crude-oil-
export-by-destination file) is **not** a viable early-information input for a nowcasting chain, however clean
and well-verified the data itself is — a genuinely valuable, disclosed negative finding (Part I §8's "honest
negative outcomes are valid" principle), not a wasted investigation. The underlying mechanism (oil exports →
CAD) may still be real; what this session specifically closes is *this one data source's* own claim to being
an early signal. **Not chased further with a different threshold or construction in the same session** —
RESEARCH_RULES.md Part II §II.14/§15's discipline against re-specifying after a negative result applies here exactly
as it would to a formal hypothesis. Two genuinely distinct candidates remain open for a future session: (a)
CER's own weekly or higher-frequency data, if any exists (not yet checked — only the monthly series was found
this session); (b) a structurally different, faster proxy for the same underlying mechanism, such as US EIA's
own weekly petroleum-import-by-country-of-origin data (the US side of the same physical flow, on a materially
faster federal-government reporting cadence), not yet checked.

## Second addendum (same day) — a genuinely fast alternative found: EIA's own weekly US-side import data

Per the future candidate named directly above (the "US side of the same physical flow, on a materially faster
federal-government reporting cadence"), checked and **confirmed excellent**: the US Energy Information
Administration publishes **"Weekly U.S. Imports from Canada of Crude Oil (Thousand Barrels per Day)"**
(series `W_EPC0_IM0_NUS-NCA_MBBLD`) — the identical physical flow CER's own data measures, from the receiving
(US) side instead of the shipping (Canadian) side.

**Verified by direct download and parse, not merely a search claim**: EIA's own legacy "dnav" interface serves
this series as a real, genuine Excel file with **no API key required** (`https://www.eia.gov/dnav/pet/
hist_xls/W_EPC0_IM0_NUS-NCA_MBBLDw.xls`, confirmed a real `.xls` binary via direct download, parsed with
pandas) — a materially easier access path than EIA's own newer Open Data API, which does require a free
self-service registration (a disclosed, lightweight, owner-actionable step, not a paywall, if the API is ever
needed for a broader EIA series in the future). **850 weekly observations, 2010-06-04 through 2026-08-21** —
cached at `data/cad_energy_exports/eia_weekly_us_imports_from_canada_crude_oil.xls`.

**The publication lag is dramatically better**: the most recent observation (week ending 2026-08-21) is only
**~12 days old** relative to this session's own query date (2026-09-02) — an order of magnitude faster than
CER's own ~55-day lag, and comfortably faster than Statistics Canada's own ~34–47-day official trade release.
**This is a genuine candidate that passes the earliness test CER's own data failed.**

**Revised disposition**: CER's own monthly crude-oil-export-by-destination data remains closed as an
early-information source (confirmed too slow). **EIA's own weekly Canada-crude-import series is a materially
stronger, still-open candidate** for this exact mechanism — genuinely primary (US federal government), weekly,
fast, free, ~16 years of history. Not yet formally constructed or tested (Part I §14's discovery-before-
pre-registration discipline) — the next step is checking whether this weekly series shows any measurable
relationship to forward CAD returns at all (a budget-free Discovery-phase screen), before any formal
hypothesis is proposed. Named explicitly as the priority next step for this chain, not performed in this
session (time already spent this round; RESEARCH_RULES.md Part II §15's discipline against rushing breadth over depth
applies here too — better to hand this off cleanly than rush a shallow first look).

## Third addendum (same day) — infrastructure: USD/CAD added to the Dukascopy downloader, verified end-to-end

**A real gap was found while scoping the eventual formal test**: `USDCAD` was not yet a registered instrument
in `xauusd-dukascopy-downloader/instruments.py` — only XAUUSD, XAGUSD, EURUSD, GBPUSD, and USDJPY existed.
Since CAD is a genuine, in-scope currency in this program's own instrument universe (RESEARCH_RULES.md Part III), and
any eventual formal test of the CAD chain will need its own price data regardless of which specific mechanism
is finally used, this was added now as reusable infrastructure, not scoped narrowly to this one candidate.

**Added `USDCAD`** with `decimal_factor=100000` (a standard, non-JPY FX major quoted to 5 decimal places,
matching EURUSD/GBPUSD's own already-verified convention) and the same `minute_candles_start=2003-05-05` every
other instrument on this feed shares. **Verified, not assumed**, per this project's own standing discipline:
a real 4-day test download (2024-01-02 to 2024-01-05) completed cleanly — 5,760 candles, zero failures — and
the compiled prices (1.3243–1.3355 across that window) land exactly in USD/CAD's own well-known real historical
range for early January 2024, confirming the decimal factor is correct. **Only this small test range has been
downloaded — the full 2003–2026 history has NOT been pulled yet**, deliberately, since no formal hypothesis is
being tested this session; a future session should run the full download (`python main.py all --symbol
USDCAD`) only once a specific candidate is ready to move past Discovery.

## Addendum (2026-09-02, later session) — full USD/CAD history compiled, and the EIA screen run: a clean, honest null

The full USD/CAD price history (2003-2026, 24 years, both raw download and CSV/Parquet compile) finished this
session — the last remaining infrastructure gap for this candidate. `scripts/
usdcad_eia_weekly_imports_nowcast_evidence_gathering.py` then ran the long-named priority screen: does the
EIA weekly Canada-crude-import series (Session 2 Addendum 2) carry forward-predictive content for USD/CAD?

**Publication-lag refined and tightened, verified directly from the file's own "Info" sheet**: EIA's Weekly
Petroleum Status Report releases every Wednesday, covering data through the prior Friday — a genuine, fixed
**5-day lag** (e.g. data through 2026-08-21 [Friday], file updated 2026-08-26 [the following Wednesday]),
tighter and more precisely dated than this project's own earlier ~12-day estimate (which measured lag against
an arbitrary query date, not the true release schedule).

**Construction**: week-over-week change in weekly import volume, correlated (`block_bootstrap_correlation`)
against USD/CAD's own forward close-to-close log return at 1/5/10-trading-day horizons, starting from the
first trading day at or after each observation's own publish date. Predicted sign negative (higher imports →
CAD strengthens → USD/CAD falls). Dev block 2010-06 to 2021-12 (n=604 weekly obs), validation block 2022-01 to
2024-12 (n=156).

**Result — a clean, honest null across every horizon and both blocks**: dev 1d r=-0.055 p=0.14 (correctly
signed, not significant); dev 5d r=+0.018 p=0.64 (wrong-signed); dev 10d r=-0.052 p=0.11 (correctly signed,
not significant); validation 1d r=-0.043 p=0.65; validation 5d r=+0.079 p=0.24 (wrong-signed); validation 10d
r=-0.038 p=0.58. **No horizon, in either block, reaches significance, and the sign is inconsistent across
horizons** (1d/10d lean correctly negative but weakly; 5d flips positive). This is a genuine, disclosed
negative finding (RESEARCH_RULES.md Part I §8) for the raw week-over-week-change construction specifically — not
chased into a different construction (rolling sums, level rather than change, longer/shorter horizons) in the
same session, per the anti-data-mining discipline (Part II §15).

**Honest interpretation**: despite this candidate's own genuinely excellent earliness properties (a real,
fixed, verified 5-day publication lag — one of the fastest and most dependable release schedules this program
has found), the raw physical flow itself does not show detectable linear forward-predictive power for USD/CAD
at these horizons using this construction. This does not rule out a relationship at other horizons, in level
rather than first-difference form, combined with other CAD-side signals (Part I §11.1's accumulation
framing), or expressed only under specific regimes — none of which are tested here, and none of which should
be tried reflexively in a follow-up pass without a fresh, independently-motivated reason (Part II §15). **CAD's
own EIA lead is closed for now as a standalone raw-correlation candidate.**

## Next steps (updated after this session's own addenda)

- **CAD's EIA screen is now closed** (run above, honest null) — this specific candidate is not escalated to a
  formal hypothesis. A future session could revisit it only with a genuinely new construction or combined-
  signal framing, not a reflexive retry.
- CER's own monthly export-by-destination data is closed as an early-information source (too slow, confirmed);
  its own natural gas export/production statistics and "Crude Oil Export Summary" pages are unrelated,
  unchecked adjacent sources, lower priority given the EIA lead's own now-closed status.
- The original 6-currency queue (NZD, AUD, CAD, JPY, GBP, CHF, EUR/Germany) is now fully touched — see Sessions
  3-6 for JPY/GBP/CHF/EUR, and Session 7 for the USD-side data-reuse audit.
