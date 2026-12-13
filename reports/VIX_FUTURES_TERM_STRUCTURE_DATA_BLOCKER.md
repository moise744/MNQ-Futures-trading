# Disclosed Data Blocker: VIX Futures (VX) Daily Term Structure — No Free, Scrapable Source Found

**Per RESEARCH_RULES.md §0.18's protocol**: stop and report explicitly rather than silently abandoning or
approximating. This is a genuine access blocker, not a "too hard, skipping" judgment call.

## What was needed and why

A candidate surfaced from a real, peer-reviewed source (Simon, "VIX Futures as a Market Timing Indicator,"
*International Journal of Financial Studies*, MDPI, 2024): whether VIX **futures** term structure state
(backwardation vs. contango, computed from front- and second-month VX contract prices) predicts subsequent
S&P 500 (and by extension, plausibly MNQ) returns asymmetrically — the paper's finding is that backwardation
predicts positive forward returns while contango shows no signal. This is **distinct** from the already-closed
"VIX9D−VIX term-structure slope" candidate (Template A, collapsed under bet-independence correction) — that
test used spot constant-maturity volatility indices (VIX9D vs. VIX), not the actual futures curve, which has
different (theta/roll) dynamics the paper's own mechanism specifically implicates. Testing this properly
requires a genuine front/second-month **VX futures** continuous daily price series, 2020-2023 — not a proxy.

## What was tried

1. **CBOE's own CDN** (`cdn.cboe.com/resources/futures/archive/volume-and-price/CFE_<month><yy>_VX.csv`) — the
   per-contract archive confirmed to exist and work **only through 2013** (the settlement-archive page itself
   only lists 2013 download links; requesting a 2020/2023-coded file returns an S3-backed `AccessDenied` XML
   error, i.e. the file doesn't exist at that path for later years, not a bot block).
2. **CBOE's current historical-data page** — only exposes bulk volume/open-interest CSVs
   (`cfevoloi.csv`), not daily settlement price history, and a "final settlement prices" archive that gives
   only each contract's single expiration-day value, not a daily time series usable for a term-structure
   signal.
3. **stooq.com** (free continuous-futures aggregator, `VX.F`) — blocked by a JavaScript proof-of-work bot
   challenge, not fetchable headlessly.
4. **Nasdaq Data Link / Quandl** (`CHRIS/CBOE_VX1`, a historically-free continuous VX dataset) — blocked by
   Incapsula bot protection; this specific free CBOE feed is also understood to have been discontinued by
   Quandl years ago regardless.
5. **GitHub search** for a pre-scraped historical VX mirror — found only spot-VIX-index repositories
   (`datasets/finance-vix`), not futures settlement data.

No free, programmatically-fetchable source of daily VX front/second-month prices for 2020-2023 was found.
Commercial sources exist (firstratedata.com explicitly advertises 15 years of intraday VX futures data) but
are paid, same category as the already-disclosed HY credit spread blocker (0.18).

## Disposition

**Blocked, not rejected — the hypothesis itself is unmodified and untested.** If the owner has or obtains
access to a VX futures daily settlement series (even just front/second month, daily close, 2020-2023 — a
small file), this candidate can be tested immediately; the construction itself (term-structure state as a
discrete regime variable, tested against forward MNQ returns at several horizons, per the paper's own
methodology) is otherwise fully specified and ready to run.
