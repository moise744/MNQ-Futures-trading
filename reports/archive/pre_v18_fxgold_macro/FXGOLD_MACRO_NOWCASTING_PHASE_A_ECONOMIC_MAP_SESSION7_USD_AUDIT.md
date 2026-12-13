# FX Macro Nowcasting Program — Phase A Discovery, Session 7: USD-Side Already-Owned Data Audit

**RESEARCH_RULES.md Part I. Discovery-phase work only — no hypothesis pre-registered, no formal test run, not logged
against any variant budget.** Addresses the item named explicitly at the end of Session 1's own "Queued for
future sessions" list: this project already owns nine USD-side macro series from the prior research cycle
(ICSA, RSAFS, INDPRO, HOUST, JOLTS/JTSJOR/JTSQUR, CFNAI, NFCI, M2SL, BOPGSTB), all previously tested as
**direct regression predictors of FX/index price** (and found NOT SUPPORTED, in the archived pre-pivot
document). This session asks a genuinely different question, matching Part I §1's own Question B: can any of
these already-owned series be reframed as a **fast-cadence footprint feeding into a nowcast of a slower,
more comprehensive USD-side official statistic** — never previously tested this way — rather than re-running
the same already-closed direct-price-prediction test.

## Frequency/recency audit — verified directly from each file's own observation dates, not assumed from memory

| Series | Cadence (confirmed from data) | Most recent observation (as pulled) | Role |
|---|---|---|---|
| **ICSA** (initial jobless claims) | **WEEKLY** (7-day spacing) | 2026-08-08 | Fast |
| **NFCI** (Chicago Fed financial conditions) | **WEEKLY** (7-day spacing) | 2026-08-21 | Fast |
| RSAFS (retail sales) | Monthly | 2026-07-01 | Slower |
| INDPRO (industrial production) | Monthly | 2026-07-01 | Slower |
| HOUST (housing starts) | Monthly | 2026-07-01 | Slower |
| CFNAI (Chicago Fed activity index) | Monthly | 2026-07-01 | Slower |
| M2SL (money supply) | Monthly | 2026-07-01 | Slower |
| JTSJOR (JOLTS job openings) | Monthly, **one month further behind** | 2026-06-01 | Slowest |
| BOPGSTB (trade balance) | Monthly, **one month further behind** | 2026-06-01 | Slowest |

**Two genuinely fast-cadence series stand out**: **ICSA** and **NFCI**, both weekly, both current to within roughly
1-2 weeks of the actual pull date — a materially faster cadence than every other already-owned series, and
directly comparable in speed to the fastest international candidates this program has found (GBP's Revolut
series, daily; EUR's ifo index, negative-lag-relative-to-month-end). JOLTS and the trade balance are confirmed,
directly from the data, to run a full calendar month further behind the other monthly series — consistent with
their own well-documented slower publication lags.

## The reframing this session proposes, not yet tested

**ICSA as a genuine leading footprint for the monthly NFP report** — directly matching Part I §1's own Question
B ("can enough employment-related activity be observed mid-month to estimate where the eventual payrolls report
lands?"). Four to five weekly ICSA readings accumulate publicly, each roughly 5 days after its own reference
week, well before the following month's NFP release (which arrives on the first Friday of the *next* month,
covering the *entire prior* month in one lagged release). **This has never been tested this way on this
project** — the prior cycle's own ICSA-related work (per the archived document) tested ICSA directly against
forward index/FX returns, not as a nowcast input for NFP's own eventual print. **NFCI as a genuine early
composite read on US financial-conditions tightening/easing** — itself explicitly *not* a leading indicator for
any single slower release, but a fast, weekly, already-comprehensive USD-side "footprint" in its own right,
directly usable in a daily/weekly-updating USD fingerprint the way this program's other country fingerprints
are meant to work.

**Neither of these is a hypothesis yet** — this session establishes only that the reframing is coherent and
that the data already exists to test it, with no new download required. The concrete, not-yet-performed next
step: build the actual nowcast check — does the trend/level of ICSA's own weekly readings *within* a given
reference month correlate with that same month's own eventual NFP change (a genuine "does the footprint predict
the official statistic" test, Part I §1 Question B) — distinct from, and not yet run alongside, whether that
relationship (if real) then produces a tradable USD signal net of what NFP's own already-well-known market
reaction already captures (Question D, the "already priced" check, which for NFP itself is almost certainly a
"yes, priced" — the genuine research question is whether the *ICSA-based pre-NFP estimate* carries information
beyond what the market's own NFP-day consensus already reflects).

## What this session establishes

A concrete, data-grounded confirmation of which already-owned series are fast enough to matter for nowcasting
(ICSA, NFCI) versus which are too slow to be anything but lagging confirmation (JOLTS, trade balance) — and an
explicit, not-yet-tested reframing of ICSA specifically as an NFP-nowcasting footprint, distinct from every way
this project has used ICSA before. No hypothesis proposed, no new data downloaded.

## Addendum (same session) — the ICSA→NFP nowcast check was run: a strong, real, but honestly NOT novel relationship

`scripts/icsa_nfp_nowcast_evidence_gathering.py`, `scripts/download_fred_payems.py`. New data: FRED's PAYEMS
(Total Nonfarm Payroll Employment level), downloaded directly (`fred.stlouisfed.org/graph/fredgraph.csv?
id=PAYEMS`, no auth), cached at `data/external_macro/fred_payems.csv`. Boundary-checked against the
well-documented COVID employment collapse (Feb 2020: 152,293k → Mar 2020: 150,895k → Apr 2020: 130,426k, a
~20.5-million-job single-month loss, the largest in US history → May 2020: 133,040k partial recovery) —
confirmed real, correctly-structured data.

**Construction**: ICSA's own weekly readings aggregated within each calendar month (mean level, and two
trend measures — month-over-month change in the monthly mean, and an intra-month last-week-minus-first-week
trend), correlated against that same month's own NFP payroll change (PAYEMS month-over-month difference),
predicted sign negative (higher claims → weaker payroll growth).

**Result, full available history (1967-02 through 2026-07, n=714 months)**:
- ICSA mean level, month-over-month change vs. same-month NFP change: **r=-0.6824, p=0.0000** — a very strong,
  decisively significant, correctly-signed relationship on a large, well-powered sample.
- ICSA intra-month trend (last week minus first week within the same month): r=+0.2924, p=0.0000 —
  significant but **wrong-signed** relative to the stated prediction; a noisier, higher-frequency construction
  than the month-over-month mean, not treated as informative on its own (disclosed, not chased).

**Honest interpretation — this answers Question B decisively, but pushes hard into Question D territory,
disclosed explicitly rather than presented as an exciting discovery.** The relationship found here (ICSA's own
month-over-month trend leads NFP) is one of the single most well-known, most widely-used leading-indicator
relationships in US labor-market forecasting — professional economists and Wall Street forecasters have built
NFP "whisper numbers" partly from weekly jobless-claims data for decades. **This is very unlikely to represent
proprietary or under-appreciated information** — the market's own pre-NFP positioning almost certainly already
substantially incorporates this exact relationship before the official release, meaning a genuine, real, and
statistically overwhelming Question-B relationship can still fail Question D (already priced) once a specific
FX/USD-strength test is actually run. **This is exactly the two-sided tension this program's own methodology
(Part I §1's own explicit framing of Questions B and D as distinct) is built to catch** — not a wasted finding,
but a disclosed reason NOT to escalate this specific candidate to a formal hypothesis without first checking
whether ANY residual, not-already-anticipated information survives, which this session does not attempt.

## Next steps

- **ICSA→NFP itself is now closed for this session** (run above, real but plausibly-already-priced) — a genuine
  residual-information test (does the ICSA-based nowcast add anything beyond the market's own already-known
  consensus estimate on NFP day) is named as the correct, distinct future candidate, not attempted here.
- **NFCI has not yet been used for any nowcasting-chain check this session** — a genuinely open item, distinct
  from ICSA's now-closed one.
- Run the "already priced" checks still pending from Sessions 4-6: GBP's Revolut series and EUR's ifo index,
  both currently blocked on needing a proper historical release-date calendar (unlike JPY's, which had one
  readily parseable from a single archive page) — a genuinely harder sub-task than JPY's own, not yet solved.
- CAD's own EIA screen remains open pending the full USD/CAD download's completion (in progress, background).
- With the original 6-currency queue and this USD-side audit both now complete, a natural next session could
  begin building the first genuine cross-sectional "daily economic map" comparison (Part I §6) across the
  candidates already found, rather than continuing to add new currencies — though CHF's own missing historical
  archive and any remaining currencies (e.g. AUD/NZD's own still-open leads from Session 1) remain legitimate
  alternatives too.
