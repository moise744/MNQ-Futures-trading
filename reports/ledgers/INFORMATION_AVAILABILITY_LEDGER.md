# Information-availability ledger (v23.2, 2026-09-30)

**Rule:** a value is usable at decision time t only if its first-known timestamp ≤ t. The code path is `engine/pit.py`.

| Source | Path | Observation ts | Publication ts | First-known ts (use this) | Revision ts / revisions? | Retrieval ts | Survivorship / reconstruction issues | Observable at decision time? |
|---|---|---|---|---|---|---|---|---|
| Databento MNQ 1-min OHLCV | `data/ohlcv-1m/` | Bar start | Real time | Bar end | No | Corpus build (see `sources`/logs) | Continuous series is roll-adjusted: use roll_adjust=False for absolute levels | Yes, at bar close |
| MNQ 2026 minute bars (from MBO feed; prices only) | `reports/_mbo_cache/flow_2026_true_ohlc.parquet` | Minute | Real time | Minute end | No | 2026 extraction | Rolls unadjusted (guard >1.5% gaps); possible tz quirk (Data Quality Report) | Yes |
| Dukascopy CFD minutes (USA500, USATECH, NVDA, AAPL, MSFT, USTBOND, XAU, FX) | `data/dukascopy_index/`, `xauusd-dukascopy-downloader/data/processed/` | Minute (UTC) | Real time | Minute end | No | 2026-09-28..30 | Broker BID quotes, not exchange tape; USATECH ~flat after 16:00 ET | Yes (as broker quotes) |
| FRED VIXCLS | `data/external_macro/fred_vixcls.csv` | Daily close | ~after close | Same day 16:15 ET (`daily_close_first_known`) | Not materially revised | File date | — | Next session |
| Other FRED macro series | `data/external_macro/` | Period | Release date | Release time | **Yes, revised** → use ALFRED vintages for PIT | File date | Revisions | Only first-print vintage |
| SqueezeMetrics DIX/GEX | `data/external_macro/squeezemetrics_dix_gex.csv` | Daily | After close | Same evening (conservative: next session) | Unknown (vendor) | File date | Methodology may change | Next session |
| CFTC COT | `data/cftc_cot/`, `data/cot*/` | Tuesday | Friday 15:30 ET (holiday weeks later) | Friday 15:30 ET (`cot_first_known`) | Occasional corrections | File date | — | From Friday 15:30 ET |
| investing.com economic calendar | `data/econ_calendar/Economic_calendar_US.csv` | Period | Release | Actual release time (the file stores a fixed ET+5 time) | "actual" may be revised; no vintage info | Unknown | Consensus/actual not guaranteed first print | **Timing only**; values not PIT |
| CPI/NFP dates | `data/econ_calendar/cpi_nfp_dates_2020_2024.csv` | Month | 08:30 ET | 08:30 ET | Values revised (dates not) | Unknown | — | Dates yes |
| SEC EDGAR 8-K acceptance | `data/sec_earnings_8k/` | Filing | acceptanceDateTime | acceptanceDateTime (`edgar_first_known`) | No | 2026-09-28/29 | The press release may precede the 8-K by minutes | Yes |
| FOMC scheduled dates | `scripts/mnq_pre_fomc_drift_evidence_gathering.py`, `scripts/event_scalp_family.py` | Meeting | 14:00 ET | 14:00 ET | No | — | Unscheduled meetings excluded | Yes |
| MBO corpus | `data/mbo/` | Event ts (ns) | Real time | Event ts | No | Pre-2026 | 2021-25 missing | **Not used for historical research** (owner decision 2026-09-30; OHLCV bars primary) |
| Yahoo | `data/yahoo_*` | — | — | — | — | — | Roll seams, NQ≠MNQ | **Banned as evidence** |


## Pre-release information sources for economic releases (RESEARCH_RULES.md §5.1): NOT YET OWNED for MNQ
Each item, once collected, must carry: source; period described; value; first-known timestamp; status (preliminary / first print / revised / final); later revisions each with their own timestamp. Items are read only through `engine.pit.information_state(items, t)`.

| Source | First-known ts to use | Revisions? | PIT reconstruction route | Status |
|---|---|---|---|---|
| Atlanta Fed GDPNow | Update DATE only in the archive -> conservative first-known = date 16:15 ET (used next session) | Model updates (each its own item) | Official archive `GDPTrackingModelDataAndForecasts.xlsx` (TrackingArchives), retrieved 2026-09-30 -> `data/prerelease/gdpnow/gdpnow_items.csv`; BEA advance estimate loaded separately at its publication date 08:30 ET | **OWNED** (2014-05..2026-07) |
| NY Fed Staff Nowcast | Weekly publication time | Each release its own item | Archive of past releases | Not owned |
| Cleveland Fed inflation nowcast | Daily publication time | Each day its own item | Archive (verify availability) | Not owned |
| Weekly jobless claims (before payrolls) | 08:30 ET Thursday release | Yes (prior week revised) | ALFRED vintages for first prints | Not owned; **BLOCKED 2026-09-30**: ALFRED/FRED unreachable from this machine |
| ADP employment (before payrolls) | 08:15 ET release | Yes | Vintage/first-print archive | Not owned |
| Regional Fed surveys (before ISM) | Each survey's release time | Occasional | Publisher archives | Not owned |
| Consensus snapshots | Time the snapshot was taken | Consensus drifts; each snapshot its own item | Requires a timestamped vendor/newswire archive | Not owned (investing.com consensus is not PIT) |
| Newswires / newsletters | Publication timestamp of each item | Corrections are new items | Timestamped archive or live collection | Not owned |
| BLS Employment Situation first prints (payrolls) | Release date 08:30 ET (file name) | Later revisions are separate items (not collected) | Original publisher archive `bls.gov/bls/news-release/empsit.htm`, parsed -> `data/prerelease/bls_empsit/first_prints.csv` (2019-06..2025-12, 77 releases) | **OWNED** |
| DOL weekly claims CSV (`oui.doleta.gov/unemploy/csv/ar539.csv`) | — | Revised database | Current values only | **NOT PIT; not used** |
| Weekly initial claims (ICSA) first prints | ALFRED vintages (`data/prerelease/claims/claims_first_prints.csv`, retrieved 2026-09-30) | Week ending Saturday | Actual release date (vintage date; Thursday, Wednesday in holiday weeks) 08:30 ET | Revised later; first vintage per week = first print | **OWNED** (2011-10..2025-12); used v23.20 |
| US Treasury coupon auction results (bid-to-cover, bidder shares, high yield) | TreasuryDirect TA_WS API (`data/treasury_auctions/coupon_auctions_2011_2025.csv`, retrieved 2026-09-30) | Auction | Competitive close (1:00 PM ET for most notes/bonds) + ~1-2 min publication | Final at publication | **OWNED** 2011-2025; used v23.22 |
| FINRA Reg SHO consolidated daily short-sale volume (QQQ + 9 mega-caps) | `cdn.finra.org/equity/regsho/daily/CNMSshvol{YYYYMMDD}.txt` (needs a browser user agent) -> `data/finra_short_volume/cnms_selected.csv`, retrieved 2026-10-01 | Trading day d | Same evening (~18:00 ET) -> usable from session d+1 | Not revised | **OWNED** 2019-12..2025-12 (2026 deliberately NOT fetched: S2 sealed for this family); used v23.25 |
| NY Fed overnight reverse repo (RRP) results | markets.newyorkfed.org API -> `data/fed_liquidity/rrp.csv` | Operation day d | ~13:15 ET day d | Final | OWNED 2019-2025; v23.28 |
| Treasury General Account (Daily Treasury Statement) | api.fiscaldata.treasury.gov -> `data/fed_liquidity/tga_raw.csv` | Day d | Business day d+1 ~16:00 ET | Rarely revised | OWNED 2019-07..2025-12; v23.28 |
| Fed balance sheet WALCL (H.4.1) | FRED / federalreserve.gov | Wednesday | Thursday 16:30 ET | Rare small revisions | BLOCKED 2026-10-01 (unreachable) |
| Binance BTCUSDT 1-hour klines | api.binance.com -> `data/btc_binance/btcusdt_1h_2019_2025.csv` | Hour | Real time (bar end) | Not revised | OWNED 2019-12..2025-12 (crypto venue price); v23.29 |
| CBOE VVIX daily | cdn.cboe.com VVIX_History.csv -> `data/cboe/vvix_history.csv` | Day | After the 16:15 ET close | Not revised | OWNED 2006-2026; v23.38 |
| CBOE VIX1D daily | cdn.cboe.com VIX1D_History.csv -> `data/cboe/vix1d_history.csv` | Day | After the 16:15 ET close | **Values before the 2023-04-24 launch are back-calculated: NOT PIT, excluded** | OWNED 2023-04-24..2026; v23.40 |
| SEC Form 3/4/5 insider transaction data sets (quarterly bulk) | sec.gov structured data -> `data/sec_insider/` | Transaction date | **FILING_DATE (use from next day)**; transaction date can precede filing by days | Amendments exist | OWNED 2020Q1-2024Q4; 2025+ BLOCKED (SEC needs a contact email in the User-Agent; owner permission pending) |
| Binance USD-M BTCUSDT perpetual 1-minute klines with exchange volume | data.binance.vision monthly archives -> `data/btc_binance/perp_1m/` | Minute | Real time | Final | OWNED 2020-01..2025-12; v23.57 |
| Cleveland Fed inflation nowcast (daily CPI/core CPI/PCE nowcasts per target month + the actual on its release date) | clevelandfed.org webcharts nowcast_month.json -> `data/prerelease/cleveland_nowcast/` (retrieved 2026-10-02) | Target month | Daily (nowcast); release date 08:30 ET (actual) | "Actual" may be the current revised SA value; the nowcast history is taken as published | OWNED 2013-2026; v23.58 |
| CBOE daily equity/total put/call ratio | cdn.cboe.com/resources/options/volume_and_call_put_ratios/equitypc.csv -> `data/cboe/equitypc.csv` | Day | After the close | Preliminary volume after 2012-05 | OWNED 2006-11..2019-10 (archive ends 2019); v23.73 |
