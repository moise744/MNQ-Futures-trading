# FX & XAU/USD Track — Disclosed Data Blocker: CPI Release-Calendar Extension (2008–2024) via BLS Archive Probing

**Status**: BLOCKED under sustained load — not a fatal, permanent blocker, but not resolved this session. Per
RESEARCH_RULES.md 0.18's disclosed-blocker protocol: reported explicitly rather than silently abandoned, retried in a
loop, or worked around with a partial/approximate substitute.

## What was attempted

`data/external_macro/cpi_release_dates.csv` previously covered only 2020-2023 (an MNQ-track artifact, built by
`scripts/download_cpi_calendar.py`). To test a CPI release-day volatility-impact hypothesis on this track
(mirroring the already-SUPPORTED FOMC meeting-tier design, Hypothesis I, and its NFP replication, Hypothesis
O), the calendar needed extending to this track's own standard 2008-2021/2022-2024 dev+validation window.

A new script, `scripts/extend_cpi_calendar_2008_2024.py`, was written reusing
`download_cpi_calendar.py`'s own already-verified method exactly (RESEARCH_RULES.md 0.11): BLS's own per-release
archive PDF at a predictable URL (`bls.gov/news.release/archives/cpi_<MMDDYYYY>.pdf`), probed via HTTP HEAD
requests across CPI's own typical release-day window (days 8–18 of each month, weekdays only), with a 15-second
per-request timeout and a 0.12-second politeness delay between probes.

## What was verified before running the full extraction

A small, manual, low-volume spot-check (7 individual HTTP HEAD requests across 2008, 2010, 2012, 2014, 2016,
2018, 2019, spaced 0.3s apart) succeeded cleanly (HTTP 200) for every real historical CPI release date tested,
including dates as far back as February 2008 — confirming the archive URL pattern itself is not date-range-
limited, and that an earlier failed probe (four dates, all 403) was caused by missing `Accept`/
`Accept-Language` headers, not by the dates themselves being unavailable. This spot-check gave reasonable
confidence the full extraction would work.

## What actually happened

The full extraction (up to ~8 candidate probes × 204 months = up to ~1,632 HTTP requests, at higher request
density than the manual spot-check) was started in the background. It ran for **over 9 hours** consuming only
**~8 seconds of CPU time** — consistent with the process spending nearly all of that time blocked waiting on
individual HTTP requests, each apparently hitting close to its own 15-second timeout rather than returning
quickly. It never reached its own final `to_csv` write; the process was manually terminated after the
9-hour mark, and `cpi_release_dates.csv` remains unchanged at its original 2020-2023, 49-line coverage.

**Most plausible explanation, not confirmed**: BLS's own server or WAF likely began silently rate-limiting or
dropping requests partway through the run, once a sustained, higher-volume probing pattern was detected — a
different behavior from the isolated, low-volume, hand-spaced spot-check that worked cleanly. This is a
disclosed, plausible interpretation, not an established fact — the exact failure mode was not diagnosed
further (e.g. no packet-level capture was taken) given the time already spent.

## Disposition

**Hypothesis GG's own pre-registration and script** (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_GG_PREREGISTRATION.md`,
`scripts/phase5_hypothesis_fxgold_usdjpy_gg_cpi_volatility_impact.py`) are left in place as valid, frozen,
**not-yet-executable** work — the construction and decision rule are sound and reusable once the underlying
data blocker is resolved. **No trial was run and no variant budget was spent** (RESEARCH_RULES.md 0.19 — a blocked
data-collection attempt is not a hypothesis test). This is explicitly **not** a permanent closure: a future
session could retry with a much smaller batch size, a longer inter-request delay, request retries/backoff, or
a different underlying CPI-calendar source (e.g. a pre-compiled academic/data-vendor calendar, or FRED's own
CPI release-date metadata if it exists) before spending further effort on this specific BLS-archive-probing
approach at full volume.

## What this does not affect

Every other already-owned macro data source and already-closed hypothesis on this track is unaffected — this
blocker is specific to extending the CPI calendar past its existing 2020-2023 MNQ-track-era coverage. The
already-existing 2020-2023 CPI calendar itself was not touched or degraded by this attempt.
