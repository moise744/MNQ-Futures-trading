# FX Macro Nowcasting Program — Phase A/B Discovery, Session 4: GBP Consumer-Spending Chain

**RESEARCH_RULES.md Part I. Discovery-phase work only — no hypothesis pre-registered, no formal test run, not logged
against any variant budget.** Continues from Sessions 1 (NZD, AUD), 2 (CAD), and 3 (JPY) — GBP was queued as
the next currency, per its own services/consumer-spending-dominated economic structure (Part I §3's own GBP
fingerprint sketch: consumer spending and services output, not manufacturing or commodities, are the UK's own
dominant real-economy drivers).

## Mechanism (Part I §13's causal graph)

The UK economy is dominated by household consumption and services, not exports or a single commodity — the
official monthly benchmark for this is the **ONS Retail Sales Index, Great Britain**, released roughly 3-4
weeks (22-28 days, confirmed via multiple dated examples below) after each reference month closes. Chain:
real-time card-transaction data → ONS's own weekly-updated experimental indicator → early signal of consumer
spending strength/weakness → informs BoE rate-path expectations (consumption is a core input to the Bank's own
growth/inflation outlook) → GBP.

## Primary source found and verified — genuinely daily, not merely faster-monthly

**ONS "Revolut spending on debit cards"** — a joint ONS/Revolut experimental indicator, part of the ONS's own
official "Economic activity and social change in the UK, real-time indicators" weekly bulletin
(`ons.gov.uk/economy/economicoutputandproductivity/output/bulletins/
economicactivityandsocialchangeintheukrealtimeindicators/latest`), itself confirmed via direct page fetch to
host five live, weekly/monthly-updated primary datasets (retail footfall, Revolut card spending, online job
adverts, weekly shipping, daily UK flights) — this session focused on the card-spending series specifically as
the clearest consumer/services proxy.

**Verified by directly downloading and parsing two separate dated editions, not by trusting a search summary**:

| Edition (filename date) | Format | Rows/coverage confirmed |
|---|---|---|
| 28 Nov 2024 | `.xlsx`, `Table 1` sheet | Daily, 1 Jan 2020 → 10 Nov 2024 (1,776 rows) |
| 27 Aug 2026 | `.xlsx`, `1.Spending by Sector NSA` sheet (restructured, sector breakdown added) | Daily, 1 Jan 2020 → 23 Aug 2026 (2,427 rows) |

Both cached at `data/gbp_consumer_spending/`. **The series is genuinely daily** (a 7-day rolling average,
index=100 at the 2023 average, non-seasonally-adjusted), not a weekly or monthly aggregate — with a `Total`
column plus a sector breakdown (Entertainment, Groceries, Health, Restaurants, Services, Shopping, Transport,
Travel, Utilities) in the newer edition. **Publication lag is short and consistent**: the 27 Aug 2026 edition's
own last data point is 23 Aug 2026 — a **4-day lag** from the most recent daily observation to the file's own
publish date, matching the ONS bulletin's own stated weekly-update cadence.

**One genuine structural change disclosed, not silently absorbed**: the sheet name and exact table layout
changed between the 2024 and 2026 editions (`Table 1` → `1.Spending by Sector NSA`), and the earlier edition's
own simple two-column (`Date`, `Total`) format was replaced by an 11-column sector breakdown — any future
script parsing multiple historical editions must handle both layouts, not assume one fixed schema across the
full history.

## The earliness advantage, quantified against the official benchmark

**ONS Retail Sales, Great Britain** (the downstream official statistic this proxy would need to lead) is
confirmed, via several dated release examples, to publish **~22-28 days after month-end** (December 2020 →
released 22 January 2021, a 22-day lag; March 2026 → released 24 April 2026, a 25-day lag). **The Revolut
series, by contrast, updates DAILY with only a ~4-day lag** — meaning a full month's worth of granular,
day-by-day UK consumer-spending signal is available roughly **3-4 weeks before** the corresponding official
statistic even exists. This is a materially stronger earliness structure than either of this program's two
prior verified candidates: CAD's own EIA alternative (~12-day lag, weekly resolution, closed the CER dead-end)
and JPY's own provisional trade release (~18-day lag, twice-monthly partial-period resolution) — this GBP
candidate is both faster (4 days) and finer-grained (daily) than both.

## Data accessibility — confirmed free, no registration needed

Direct `.xlsx` download via `ons.gov.uk/file?uri=<url-encoded-path>` — no API key, no registration, confirmed
working for both the 2024 and 2026 editions. GBP/USD price data is already fully owned (Dukascopy corpus,
`gbpusd_m1_*.parquet`, 2008-2026) — no new price-data infrastructure was needed for this candidate, unlike
CAD's own USDCAD build-out in Session 2.

## What this session establishes

A genuinely daily, primary-source, free, ~4-day-lag UK consumer-spending proxy has been found and verified
across two separate historical editions spanning nearly 6.6 years (1 Jan 2020 → 23 Aug 2026). **This has not
yet been checked for the "already priced" question (Part I §5.4)** — this is a well-known, actively-followed
ONS release (unlike GDT or CER), so genuine market attention is plausible; whether GBP shows any measurable
reaction to it, and whether that reaction predicts anything beyond what the market has already incorporated by
the time this project could act on it, must be checked directly. No hypothesis is proposed from this session's
own work.

## Next steps

## Addendum (2026-09-02, later session) — the GBP nowcast screen run: another clean, honest null

`scripts/gbpusd_revolut_spending_nowcast_evidence_gathering.py`. Rather than the release-date-reaction
construction used for JPY (blocked here by not having a full weekly release-date archive, only two dated
snapshot editions), this test used the series' own genuinely daily nature directly: the 27-Aug-2026 edition's
`Total` column (2,397 valid daily observations after coercing the sheet's own `[x]`-marked unavailable cells
to NaN and dropping them) was resampled to weekly (`W-SUN`), and each week's own week-over-week change in
spending was correlated (`block_bootstrap_correlation`) against GBP/USD's own forward close-to-close log return
at 1/5/10-trading-day horizons, starting from the first trading day at or after that week's own publish date
(`week_end + 4 days`, the standing lag estimate from Session 4's own most recent edition — disclosed as an
approximation, since only two dated snapshots exist, not a full weekly release archive). Predicted sign
positive (higher spending → GBP strengthens → GBP/USD rises). Dev block 2020-01 to 2021-12 (n=103 weekly obs —
**note this dev window is dominated by the COVID crash/recovery, a genuinely atypical consumption regime**,
disclosed as a real limitation rather than a clean baseline period); validation block 2022-01 to 2024-12
(n=157).

**Result — another clean, honest null**: dev 1d r=-0.081 p=0.53 (wrong-signed); dev 5d r=-0.066 p=0.52
(wrong-signed); dev 10d r=-0.014 p=0.92 (wrong-signed); validation 1d r=-0.054 p=0.40 (wrong-signed);
validation 5d r=-0.038 p=0.52 (wrong-signed); validation 10d r=+0.050 p=0.53 (correctly signed, weak). **5 of 6
tests are wrong-signed, none reach significance.** A genuine, disclosed negative finding (RESEARCH_RULES.md Part I §8)
for this specific week-over-week-change construction — not chased into a different construction (daily rather
than weekly resampling, a longer lookback, a different lag assumption) in the same session, per the
anti-data-mining discipline (Part II §15).

**Honest interpretation**: despite this candidate's own excellent earliness properties (daily granularity,
~4-day lag, among the fastest found in this entire program), the raw spending-change series does not show
detectable linear forward-predictive power for GBP/USD at these horizons using this construction. The dev
block's own COVID-dominated composition is a real, disclosed caveat — a cleaner post-COVID-only dev/validation
split, or the sector-level breakdown (rather than the aggregate Total) as a less-diluted signal, are both
named as legitimate, not-yet-tried future constructions, not pursued reflexively here. **GBP's Revolut-spending
lead is closed for now as a standalone raw-correlation candidate**, joining CAD's own EIA lead in that status.

## Next steps

- **GBP's raw nowcast screen is now closed** (run above, honest null) — not escalated to a formal hypothesis.
  A future session could revisit with a genuinely new construction (sector-level breakdown, post-COVID-only
  window, different lag/resampling assumption) or combined-signal framing, not a reflexive retry.
- Build a full historical series by stitching together every available edition of this dataset (at least the
  five listed by the ONS dataset page: 2022, 2023, 2024, 2025, 2026 editions), handling the schema change
  disclosed above — a genuine reusable data asset, not a one-off single-edition read.
- Consider the ONS's other four real-time-indicator datasets (retail footfall, online job adverts, weekly
  shipping, daily UK flights) as complementary or comparison candidates — footfall in particular (weekly,
  since July 2024) may be a useful cross-check on the same underlying consumer-activity construct.
- The original 6-currency queue and CAD's own EIA screen are both now fully closed — see Sessions 2-7 for the
  complete state.
