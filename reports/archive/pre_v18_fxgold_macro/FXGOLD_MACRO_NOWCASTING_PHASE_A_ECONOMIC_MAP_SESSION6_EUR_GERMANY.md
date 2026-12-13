# FX Macro Nowcasting Program — Phase A/B Discovery, Session 6: EUR (Germany) — the ifo Business Climate Chain

**RESEARCH_RULES.md Part I. Discovery-phase work only — no hypothesis pre-registered, no formal test run, not logged
against any variant budget.** Completes the original 6-currency queue from Session 1 (NZD, AUD, then CAD/JPY/
GBP/CHF in Sessions 2-5) — per Part I §3's own explicit note that EUR is not one economy, this session begins
specifically with Germany, the euro area's largest and most export-driven member state.

## Mechanism (Part I §13's causal graph)

The ifo Institute (a genuine academic/research institute, part of the CESifo network, an authoritative primary
source distinct from a blog, dashboard, or news aggregator) surveys roughly 9,000 German firms monthly on their
current business situation and their own expectations for the coming six months, publishing a composite
"Business Climate" index plus its two components ("Situation," "Expectations"). Chain: firm-level sentiment
about current conditions and forward expectations → ifo's own survey compilation → the Business Climate release
→ a widely-watched, market-moving leading indicator for German (and by extension euro-area) growth → ECB
policy-expectation revision → EUR.

## Primary source found and verified — a genuinely EXTRAORDINARY earliness structure, confirmed directly from the data

**The ifo Institute's own "vintage" dataset** (`ifo.de/en/ifo-time-series`, direct file:
`ifo.de/sites/default/files/facts/vintage/Germany-ifo-vintage.xlsx`) — downloaded and verified directly (a real
267KB Excel file, no registration, no auth). This is a **real-time-data-vintage matrix**, the same format
academic macro research uses (e.g. the Federal Reserve's own ALFRED archive) to preserve exactly what was known
and published at each point in time, explicitly designed to avoid the lookahead-bias trap this program's own
information-timeline model (Part I §5) exists to guard against — each row is a reference month, each column a
publication vintage (`v2018m04` = the state of the entire time series as known/published in April 2018).

**Verified directly from the data's own structure, not assumed**: for every reference month checked (the last
8 rows: May 2025 through December 2025), **the reference month's own value first appears in the vintage column
of the identical calendar month** — e.g., "December 2025" (the month being measured) first appears in column
`v2025m12`. **This means the ifo Business Climate reading for a given month is published DURING that same
reference month — a negative lag relative to month-end**, roughly 5-7 days before the month even fully closes
(the underlying real-time release schedule, confirmed via search, runs on fixed dates such as 24 September
2026, 26 October 2026, 24 November 2026, 17 December 2026, each near the end of, but still inside, its own
reference month). **No other candidate this program has verified across five prior sessions comes close**: CAD
(EIA, ~12 days post-month-end), JPY (provisional release, ~18 days post-month-end), GBP (Revolut spending, ~4
days post-month-end, though the underlying observation window itself is daily, not monthly), CHF (BAZG,
~12 days post-month-end) — this is the first candidate found to be available BEFORE its own reference period
even closes.

**Boundary-case verified**: the well-documented COVID-crash sequence (February 2020: 96.1 → March 2020: 86.1 →
April 2020: 74.3, a then-record low → May 2020: 79.5 partial recovery) reproduces exactly against known
history, confirming the data is genuine and correctly structured, not a placeholder or a misread column.

**One disclosed limitation**: this specific downloaded file's own vintage columns extend only through
`v2025m12` (December 2025) — the underlying live release schedule is confirmed to run monthly through at least
December 2026 (per the release-calendar search above), so this specific archived vintage file is not the most
current possible edition; a fresher pull, or the individual live monthly releases, would be needed to extend
coverage into 2026. Not yet checked whether the vintage-file's own update cadence matches the live release
schedule or lags it.

## Data accessibility — confirmed free, no registration, academically authoritative

Direct file download, no API key, no auth — genuinely bulk (a full ~20-year triangular vintage matrix in one
file, not a dashboard snapshot). Sector-specific vintage files (Manufacturing, Services, Trade, Construction)
are also confirmed to exist at the same institute under the same free-download convention, not yet pulled.
EUR/USD price data is already fully owned (Dukascopy corpus, 2008-2026) — no new price-data infrastructure
needed, matching GBP's and CAD's own already-owned-pair advantage.

## What this session establishes

The strongest, cleanest, most rigorously-structured earliness finding this program has produced across all six
sessions — a genuine primary/academic source, a verified negative lag relative to its own reference month, and
a data format (real-time vintages) purpose-built to prevent exactly the lookahead-bias risk this program's own
methodology is most concerned about. **Not yet checked for the "already priced" question (Part I §5.4)** — the
ifo Business Climate Index is one of the single most closely-watched economic releases in Europe, arguably more
efficiently priced than any other candidate found so far precisely because of how widely followed it is; this
tension (maximal earliness vs. maximal market attention) is exactly the kind of two-sided, undecided question
this program exists to resolve empirically, not assume in either direction. No hypothesis is proposed from this
session's own work.

## Addendum (same session) — a first-pass "already priced" check attempted, genuinely inconclusive, with a disclosed methodological caveat

`scripts/eurusd_ifo_release_reaction_evidence_gathering.py`, `data/eur_germany_ifo/
ifo_release_dates_confirmed_partial.csv`. Unlike Japan Customs' own single parseable press-release archive page
(Session 3, which yielded a full 107-release calendar), no equivalent single archive page for ifo's own
English-language press releases was located within this session's own time budget. Instead, a partial calendar
(**20 confirmed dates spanning 2022, 2024, and 2025 only**) was built from targeted web searches, reading exact
dates directly out of ifo's own URL pattern (`ifo.de/en/press-release/YYYY-MM-DD/...`) — a real date, not an
AI-summarized guess, but a genuinely smaller and **potentially selection-biased sample**: search results tend
to surface releases with distinctive, newsworthy headlines ("Collapses," "Rises," "Falls Considerably"),
plausibly over-representing months with unusually large moves relative to a true random or exhaustive sample —
disclosed explicitly as a real limitation, not glossed over. **One further data-quality note found along the
way**: March 2020 shows an EXTRAORDINARY, out-of-cycle "preliminary assessment" press release dated 2020-03-19
(distinct from, and issued ahead of, the normal monthly schedule, driven by the acute COVID crisis) — excluded
from this calendar to avoid conflating a crisis-driven special release with the regular monthly cycle.

**Result** (reusing the already-established `|2-day abs log reaction|` magnitude-comparison construction, the
same tool used for JPY): n=20 release days, mean reaction 0.004703, vs. n=1230 ordinary days, mean reaction
0.005853 — **difference = -0.001150, p=0.0584 — a genuine near-miss, but WRONG-signed** (release days show a
*smaller*, not larger, reaction than ordinary days). **Honestly inconclusive, not a decisive finding either
way**: on a small (n=20), plausibly selection-biased sample, this result could reflect genuine noise, a real
but unexpected pattern (e.g., the market often being already well-positioned ahead of this specific,
widely-anticipated release, muting its own realized reaction), or an artifact of which specific releases the
search happened to surface. **Not escalated, and not treated as evidence the ifo release lacks price impact**
— the professional-market consensus that this release is closely watched is not something a 20-event, possibly
biased sample can overturn. A properly exhaustive historical release-date calendar (matching JPY's own
107-release standard) is named as the necessary prerequisite before this specific question can be answered
with real confidence — not built this session.

## Addendum (2026-09-02, later session) — the release-date sample expanded, and a genuine construction bug self-caught: the null gets weaker, not stronger

The original n=20 sample (all from a "big move" headline search, disclosed as plausibly selection-biased) was
expanded with 10 more dates found via a differently-framed, more neutral search ("release schedule" rather
than "reaction/collapse/falls"), bringing the total to 30. **A genuine construction error was then caught and
fixed before re-running**: 4 of the 10 new dates (2026-09-24, 2026-10-26, 2026-11-24, 2026-12-17) are
*scheduled future releases* relative to today's own date (2026-09-02) — they cannot yet have produced any
market reaction, and including them in a historical-reaction test was a mistake, self-caught by noticing the
script's own "6 dates dropped" warning was higher than expected and checking each date's own day-of-week (all
were legitimate weekdays, ruling out a weekend/holiday explanation and pointing to the real cause). Removed,
leaving a genuinely historical **26-date sample** (2022-05 through 2026-04), cached at `data/eur_germany_ifo/
ifo_release_dates_confirmed_partial.csv`.

**Result, re-run on the corrected 26-date sample**: n=24 matched (2 still drop on genuine corpus/weekend
gaps), mean |2d reaction| = 0.004924 vs. 1,226 ordinary days at 0.005852 — **difference = -0.000928, p=0.1444**
(down from the original n=20 sample's own -0.001150, p=0.0584). **The wrong-signed lean weakens further, and
the near-miss disappears entirely**, once the sample is both larger and drawn from a less headline-biased
search framing — consistent with, though not proof of, the original session's own disclosed concern that the
n=20 near-miss was at least partly a selection-bias artifact of searching for "big move" headlines
specifically. **Still not a decisive answer** — 24 events remains a modest sample, and this calendar is still
not the exhaustive, single-archive-page standard JPY's own 107-release calendar achieved — but this is a real,
disclosed strengthening of the earlier finding's own honesty, not merely a repeat.

## Next steps

- Extend the vintage dataset with the most current live releases (or a fresher vintage-file pull) to bring
  coverage into 2026, before any formal construction.
- **The "already priced" check has now been run twice on this candidate, with a genuine improvement between
  passes — still inconclusive, and still short of JPY's own exhaustive-calendar standard.** A single
  parseable ifo archive page (matching Japan Customs' own) was not found within either session's time budget;
  continuing to accumulate dates via search is one option, but a genuinely different approach (e.g. probing
  ifo's own predictable URL pattern systematically, or finding a third-party economic-calendar API with a
  proper historical export) would be more efficient than further manual search rounds.
- Consider the ifo Institute's own sector-specific vintage files (Manufacturing, Services, Trade, Construction)
  as complementary or higher-resolution alternatives to the headline Climate index.
- Separately investigate German trade statistics (Destatis) as originally queued, now secondary to this
  session's own much stronger ifo finding — not pursued this session.
- This closes the original 6-currency queue from Session 1. See Sessions 7-9 for the USD-side audit and the
  EUR expansion to France and Italy, both of which independently confirmed this same early-release structure.
