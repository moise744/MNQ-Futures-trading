# Data Blocker: CBOE Total Put/Call Ratio

**Status: blocked, per RESEARCH_RULES.md 0.18's disclosure protocol.** Attempted as the first candidate data source for
Hypothesis MMM (options-flow-based contrarian sentiment for MNQ), 2026-08-14.

## What was tried

Direct download of CBOE's historical total put/call ratio CSV
(`https://cdn.cboe.com/api/global/us_indices/daily_prices/totalpc.csv`), the standard, commonly-cited free
public endpoint for this series:

1. Plain `curl` request — **HTTP 403 Access Denied** (CBOE's own CDN/S3-style error response).
2. Retried with a standard browser `User-Agent` header — **HTTP 403 Access Denied** again, identical response.

No account credentials, paid subscription, or workaround was attempted beyond these two direct requests, per
RESEARCH_RULES.md 0.18's own instruction not to silently route around a genuine block.

## Disposition

Not pursued further this session. AAII's weekly individual-investor sentiment survey (a genuinely different,
freely-accessible sentiment data source) was used instead for Hypothesis MMM
(`reports/PHASE5_HYPOTHESIS_MMM_PREREGISTRATION.md`) — a distinct mechanism (survey-based, not options-flow),
not a same-idea substitute chosen merely because it was reachable.

This is the second data source this project has found blocked in this exact way (CDN-level 403, not a login
wall), alongside VIX futures term structure (`reports/VIX_FUTURES_TERM_STRUCTURE_DATA_BLOCKER.md`) — both CBOE-
associated. If a future research question genuinely requires CBOE's own options-flow data (put/call ratio, VIX
futures, SKEW index intraday), the owner may need to create an account or provide an alternate access path;
this project does not currently have one.
