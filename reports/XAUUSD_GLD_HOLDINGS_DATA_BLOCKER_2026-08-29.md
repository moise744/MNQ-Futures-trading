# XAU/USD Data-Access Blocker — GLD ETF Holdings/Flows Data (RESEARCH_RULES.md 0.18)

**Disclosed per RESEARCH_RULES.md 0.18's standing protocol: stop and report clearly rather than silently work around
or abandon the thread.**

## What was needed and why

Following H55's own connection of the magnitude-forecasting thread (H50-H54) to a known directional
mechanism (H2), a genuinely new candidate information source was considered: **SPDR Gold Shares (GLD) daily
holdings/flows** (the physical gold tonnage backing the world's largest gold ETF, and its own daily
creation/redemption activity). This would be a genuinely distinct participant base from every predictor
already tested on this track — physically-backed ETF investor flow, distinct from futures speculators (COT,
already fully explored across three participant classes), options-market pricing (GVZ), or equity-market
sentiment (VIX). A real, well-documented flow mechanism: large net GLD redemptions plausibly reflect genuine
physical selling pressure, and large net creations genuine physical buying pressure, each a real, if lagged,
signal about aggregate investor positioning distinct from any derivative-market proxy already used.

## What was checked

1. **SPDR's own official "archive" CSV endpoint**
   (`https://www.spdrgoldshares.com/assets/dynamic/GLD/GLD_US_archive_EN.csv`) — confirmed reachable
   (HTTP 200, ~697KB), but the file's own content begins with a `%PDF-1.5` header: **despite the `.csv`
   filename and URL, the endpoint actually serves a PDF document, not machine-readable tabular data.**
   Extracting genuine daily holdings figures from this would require PDF parsing, a materially more fragile
   and error-prone process than a real CSV/JSON feed.
2. **World Gold Council's own ETF holdings/flows dataset** (gold.org/goldhub) — per public documentation,
   updated only **weekly and monthly**, not daily, with downloadable data provided as a manual Excel file
   rather than a scriptable endpoint — a coarser resolution than every other predictor on this track (all
   daily) and an access pattern not confirmed to be freely automatable without registration.
3. No free, daily-resolution, directly machine-readable (CSV/JSON) source for GLD holdings or flow data was
   found via public search.

## Disposition

**Blocked, per RESEARCH_RULES.md 0.18 — not worked around, not silently abandoned.** This candidate is not pursued
further in this session. If the owner has access to a paid data vendor, a registration-gated source, or
knows of a specific clean endpoint not surfaced by this search, that would resolve the block — otherwise this
remains a named, disclosed, not-yet-testable candidate for a future session, matching the treatment already
given to this project's other disclosed blockers (VIX futures term structure, CBOE total put/call ratio,
NAAIM Exposure Index).

## What does not change

No hypothesis was proposed or tested. No variant-budget trial is spent — this is Discovery-phase due
diligence only (RESEARCH_RULES.md 0.15/0.20). **XAU/USD variant budget remains 57 of 65 used, 8 remaining.**
