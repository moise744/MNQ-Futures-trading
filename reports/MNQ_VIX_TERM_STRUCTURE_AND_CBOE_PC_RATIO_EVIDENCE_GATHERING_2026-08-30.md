# MNQ Discovery-Phase Evidence-Gathering: VIX Term Structure, CBOE Put/Call Ratio, GEX Change, CNN Fear & Greed, and the EMV Tracker — Five Checks, All Set Aside

**Not pre-registered hypotheses — free Discovery-phase checks (RESEARCH_RULES.md 0.15/0.20), no variant-budget cost.**
Run in continued pursuit of the owner's own "read papers, scrape, do all possible" directive, following the
Hypothesis RRRRRR/SSSSSS round. All five candidates below were investigated and set aside before reaching the
point of spending this track's own critically scarce final trial.

## 1. VIX term structure (VIX − VXV spread, "contango/backwardation") — checked, no usable signal

**Data**: FRED's `VXVCLS` series (CBOE S&P 500 3-Month Volatility Index), confirmed accessible via the same
public no-API-key CSV endpoint already used throughout this project, coverage 2007-12-04 to present
(`data/external_macro/fred_vxvcls.csv`). Novelty-checked: no prior MNQ hypothesis references VXVCLS, VIX term
structure, VIX3M, contango, or backwardation.

**Mechanism**: the VIX-VXV spread (positive = backwardation, near-term implied vol exceeds 3-month implied
vol, historically associated with acute market stress) is a well-documented practitioner term-structure
indicator, distinct from VIX's own level alone — a steep backwardation extreme is sometimes cited as marking
short-term market bottoms (a contrarian mean-reversion signal).

**Directional test (predicted: extreme backwardation → subsequent positive MNQ return, a "bounce" signal)**:
checked at 1/3/5/10-day forward horizons, both as a continuous linear correlation and as an extreme-decile
(top 10% backwardation) mean-return test. **All null**: linear r=+0.0433, p=0.286 (1-day); extreme-decile
mean returns at every horizon ranged +0.17% to +0.93%, p=0.34–0.55 throughout — no horizon or construction
showed anything close to significance.

**Magnitude test (spread vs. forward RTH range)**: a strong, well-powered correlation (r=+0.3290, p=0.0000,
n=1,032) — but VXV and VIX are themselves extremely highly correlated (r=0.977), and the spread itself
correlates 0.646 with VIX alone, making this very likely a substantially redundant restatement of the
already-validated VIX/H_XXXX magnitude relationship rather than new incremental information. Not pursued
given the freeze document's own explicit priority (direction, not another magnitude variant) and the
near-certainty of redundancy.

**Conclusion**: set aside. No further action.

## 2. CBOE Index/Total/Equity Put-Call Ratio — a genuine, disclosed data-coverage blocker (RESEARCH_RULES.md 0.18)

CBOE's main site (`cboe.com`) options-statistics endpoints were already known blocked (HTTP 403) from earlier
in this project's history. **Checked a different host (CBOE's own CDN, `cdn.cboe.com`) fresh, rather than
assuming the earlier block still applies** — and found it genuinely accessible (HTTP 200) for four legacy
put/call-ratio CSV files:
- `indexpcarchive.csv`, `totalpcarchive.csv`, `equitypcarchive.csv` — coverage **2003-10-17 to 2012-06-07** only.
- `indexpc.csv`, `totalpc.csv`, `equitypc.csv` — coverage **2006-11-01 to 2019-10-04** only.

**None of these six files reach MNQ's own corpus period (2020-2024)** — CBOE appears to have stopped updating
these specific legacy CDN files after October 2019, plausibly coinciding with a move to a different,
access-restricted data product (consistent with the separately-confirmed HTTP 403 on CBOE's own newer
`cdn.cboe.com/api/...` and `.../market_statistics/daily/...` endpoints, re-checked and re-confirmed blocked in
this same session). **Disclosed explicitly per RESEARCH_RULES.md 0.18, not silently abandoned**: a genuinely free,
historical CBOE put/call-ratio dataset exists and was located, but it cannot answer any question about
2020-2024 MNQ behavior without either (a) a paid CBOE DataShop subscription, or (b) a different provider's own
independently-compiled, more current put/call-ratio series, neither pursued in this session.

**Conclusion**: a real, disclosed blocker, not a dead idea — worth revisiting if a future session finds an
alternative, current data source for this same well-documented sentiment-extreme mechanism.

## 3. GEX day-over-day CHANGE (distinct from the already-validated level) — checked, no direction signal, a weak magnitude near-miss not pursued

**Mechanism**: a rapid drop in GEX (dealers losing long-gamma exposure or gaining short-gamma exposure
quickly, not merely being at a low absolute level) could plausibly signal an accelerating de-hedging cascade,
distinct from the already-validated static GEX-level relationship (Hypothesis RRRRRR).

**Result**: GEX change → forward 1-day MNQ return: r=−0.0114, p=0.675 — null. GEX change → forward RTH range:
r=−0.0647, p=0.0260 — a weak, nominally significant effect, correctly signed (a larger drop → wider forward
range), but very likely substantially explained by its own correlation with the already-known GEX level
(a large negative change mechanically tends to coincide with a lower resulting level) rather than adding
genuinely new information — not checked further via a joint-regression incrementality test given the modest
effect size, and not pursued as a candidate for the track's own critically scarce final trial.

## 4. CNN Fear & Greed Index — blocked (bot-detection), not pursued

Checked CNN's own public `dataviz.cnn.io` JSON endpoint for its Fear & Greed Index (a well-known composite
sentiment measure) — returned HTTP 418 ("I'm a teapot," a deliberate anti-scraping response) on the first
attempt, and HTTP 500 on a retry with fuller browser-like headers and a referer. Disclosed as blocked per
RESEARCH_RULES.md 0.18, not pursued further (e.g., via a headless browser or a third-party mirror) in this session.

## 5. Equity Market Volatility (EMV) Tracker, daily — checked, a genuine near-miss right at the threshold, not pursued

**Data**: FRED's `WLEMUINDXD` (the Baker/Bloom/Davis-family newspaper-based daily Equity Market Volatility
Tracker, distinct from the general EPU index already tested on the XAU/USD track), confirmed accessible,
1985-2026. Boundary-checked: spikes dramatically during the March 2020 COVID window (max 1,229.76 vs. an
overall mean of 95.55) — behaves as expected. Novelty-checked: genuinely new for MNQ.

**Result**: EMV → forward 1-day MNQ return: r=−0.0115, p=0.941 — null. EMV → forward RTH range: r=+0.1122,
p=0.0500 — correctly signed but landing exactly at the conventional significance threshold, not a clean pass,
and — like several other volatility-adjacent series checked this session — plausibly substantially redundant
with the already-validated VIX/GEX magnitude relationships rather than genuinely incremental. Not escalated to
a formal trial given the borderline strength and likely redundancy.

## 6. NYSE market-breadth indicators (TRIN/Arms Index, advance-decline line) — no clean, free, bulk-accessible source found

Checked whether a genuinely different information *category* (market breadth — a real, well-documented,
decades-old technical concept, distinct from every volatility/sentiment series checked in sections 1-5) could
be sourced for free. Yahoo Finance's own chart API returns a real match for the bare ticker `TRIN`, but it
resolves to an unrelated equity (instrumentType "EQUITY"), not the market-breadth index — a false positive,
not a usable source. StockCharts.com's own historical market-breadth gallery page (`marketbreadth.html`) is a
rendered HTML/chart page, not a structured, bulk-downloadable CSV endpoint — pursuing it further would require
either paid access or scraping an internal charting API not clearly intended for bulk/programmatic use, judged
out of scope for a "free, public, no-authentication CSV" source matching the standard this project has applied
to every other data source this session (FRED, SqueezeMetrics, Yahoo Finance's own genuine chart endpoints,
the Treasury's own Fiscal Data API). **Disclosed as an inconclusive/not-cleanly-accessible source, per RESEARCH_RULES.md
0.18, rather than assumed either freely available or fully blocked** — a future session could revisit this
with a paid data subscription or a more targeted search for an official NYSE-published breadth dataset.

## What does not change

No hypothesis proposed or tested (sections 1-6). Not logged against the variant budget. **MNQ variant budget
unchanged: 174 of 175 used, 1 remaining, held in reserve.**
