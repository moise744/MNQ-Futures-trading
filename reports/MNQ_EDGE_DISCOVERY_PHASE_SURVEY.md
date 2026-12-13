# MNQ Edge Discovery Phase — Category Survey Against Completed Research

**Purpose**: the owner directed a new, broader research phase — timeframe open beyond intraday (multi-hour,
daily, multi-day, swing all in scope), searching for mechanisms (not patterns) across seven named categories,
explicitly *not* reopening the closed MBO/microstructure program. This document performs the required
first step: map each of the seven categories against everything this project has already tested or evaluated,
so effort goes toward genuinely open ground, not a re-run of closed work under a new name. Per the owner's own
explicit instruction ("investigate fewer ideas deeply... reject aggressively"), this is a wide-but-shallow
pass whose job is to find the few candidates worth a deep, formal treatment — not itself the deep treatment.

**Standing carry-forward, stated once**: no validated MNQ mechanism exists yet. MBO/queue-position/liquidity/
execution research is closed per its own reopening criteria (new mechanism / new dataset / new methodology /
new evidence — `PHASE5_PROGRAM_CLOSING_REPORT.md` §8) and is not reopened here. The absence of a microstructure
edge does not imply the absence of any edge — this phase exists precisely because the prior program tested one
category (short-horizon, information/speed-based mechanisms) out of many possible ones.

---

## Category 1 — Trend and momentum

**Already tested**: Hypothesis A (N=20-trading-day close breakout, unfiltered/expansion/contraction-filtered,
1/5/10/20-day forward horizons) — clean null, all 12 arm×horizon combinations p≥0.301. Hypothesis D (same
N=20 breakout, filtered to ADX(15)<20) — not supported, though directionally suggestive and explicitly
flagged as underpowered (`PHASE5_POWER_ANALYSIS.md`: 10–14% power to detect a true 20–30pt effect at n=159).
Both used a **short lookback (~1 trading month) and a discrete breakout-event signal**.

**Genuinely open**: the academic time-series-momentum literature's core, most-replicated result
(Moskowitz, Ooi & Pedersen 2012, *Time Series Momentum*, *Journal of Financial Economics* — a rank-1-adjacent
external source: peer-reviewed, multi-decade, multi-market, not a practitioner book) documents a **continuous,
sign-of-trailing-return signal at 1–12 month lookbacks**, with the effect concentrated toward the longer end
of that range and partial reversal beyond ~12 months — a categorically different signal construction and a
materially longer horizon than anything tested under Hypothesis A/D. This is developed as a formal candidate
below (§Candidate 1 → Hypothesis N).

**Verdict**: mostly closed at short horizons; one genuinely untested, well-evidenced candidate remains at
longer horizons. Developed below.

## Category 2 — Mean reversion

**Already tested**: idea #1/idea #7 (transient liquidity-impact reversion, intraday, MBO), Hypothesis E
(10-day-high/low + 3-consecutive-close "overextension fade," daily) — clean null, Hypothesis G (intraday
post-shock reversal) — falsified, Hypothesis L (intraday VWAP-deviation reversion) — falsified, Hypothesis M
(participant-composition capitulation-reversion, multi-day-eligible design) — falsified, diagnosed as a likely
2020-specific artifact. Disposition-effect/volume-profile mean reversion was evaluated and rejected as
**not testable** with available data without unverifiable cost-basis assumptions (`MNQ_MECHANISM_DISCOVERY_
RESEARCH_MAP_V2.md` §3.5).

**Genuinely open**: no new, testable, mechanism-grounded (not just "price moved too far") swing-timeframe
mean-reversion candidate was identified. Every remaining variant considered (a longer-horizon overextension
fade, a slower capitulation trigger) duplicates an already-closed population/mechanism story at a different
parameter, which this project's own precedent (the margin-call-timing candidate vs. Hypothesis M, in
`MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V2.md` §3.3) explicitly treats as insufficient novelty to reopen.

**Verdict**: saturated. No candidate developed.

## Category 3 — Volatility behavior

**Already tested**: ML1 and ML2 both included volatility-state features (close-to-close realized vol; ML2
also multi-window realized vol) in a joint regime-conditioning model at daily resolution. MDA/SFI feature
importance found **zero** individual or joint predictive value from any volatility feature for next-day
direction. This is a direct, already-executed test of "does MNQ's own volatility state carry forward
directional information," not a proxy for it.

**Is a regime-gate framing (using vol state to decide *which other signal* to apply, rather than as a direct
directional predictor) meaningfully different?** In principle yes — ML1/ML2 tested whether volatility predicts
*direction*, not whether it usefully *gates* an already-validated directional signal. In practice, this
project has no validated directional signal yet to gate (Category 1 is the only surviving candidate, and it is
not yet tested, let alone validated) — proposing a volatility-conditioned version of an untested signal would
be compounding two untested ideas into one trial, worse discipline than testing the base signal first. Filed
as a **candidate second step for the Category-1 signal specifically, contingent on that signal surviving its
own unconditional test** — not developed as an independent hypothesis now.

**Verdict**: substantially closed as a standalone predictor; the only live thread is contingent on Category 1.

## Category 4 — Market regime mechanisms

**Already tested**: the same ML1/ML2 zero-finding directly undercuts "does market state (trend/range,
high/low-vol) predict opportunity" as a standalone claim, since realized volatility and several trend/level
features were exactly the regime-describing inputs tested. `PHASE2_REGIME_TAXONOMY_2025_RESOLUTION.md`
established a descriptive (non-predictive, non-actionable) regime taxonomy for the corpus, explicitly
prohibited from use as a strategy-selection input.

**Verdict**: closed as a standalone category, for the same reason as Category 3. No new candidate.

## Category 5 — Behavioral mechanisms

**Already tested**: Hypothesis M (participant-composition-specific forced capitulation, grounded in real
CFTC COT evidence of MNQ's retail-long skew) — falsified. Disposition-effect/trapped-trader volume profile —
not testable. The Johnson DMA reading pass separately surfaced and rejected POV algorithms' self-reinforcing
impact (no named opposite-side loser — a mutual-harm dynamic, fails RESEARCH_RULES.md §0.6) and confirmed the
closing-auction candidate's weak-loser problem.

**Verdict**: the specific, testable behavioral stories available to this project (retail positioning skew,
disposition effect) are closed or untestable. No new candidate. (The Category-1 momentum candidate has its
own behavioral component — gradual/delayed information diffusion — but is classified and developed under
Category 1, not duplicated here.)

## Category 6 — Scheduled and structural events

**Already tested**: Hypothesis F (pre-FOMC drift) — falsified, but explicitly flagged in its own disposition
note (`PHASE5_HYPOTHESIS_F_RESULTS.md` §5/§6) as underpowered (n=31 events) rather than a clean null, with
"combining multiple related scheduled-event types" named as the correct future improvement if this category
were revisited. Hypothesis H (turn-of-month) — falsified. Witching days and index rebalancing — considered
and rejected in the Johnson DMA reading pass (Ch.10). Futures contract-roll forced rebalancing — considered,
deprioritized on statistical-power grounds (~24 events/year). Options-dealer gamma/pinning near expiration —
real mechanism, but **data-blocked** (requires unowned options open-interest data) and independently judged
likely-competed-away even if data were obtained (`MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V2.md` §3.2).

**A genuinely open, mechanism-grounded extension was identified this session, then blocked on data
verification, not on mechanism weakness**: Savor & Wilson (2013, *Journal of Financial and Quantitative
Analysis*) document that equity index returns and Sharpe ratios are systematically higher on days when *any*
major scheduled macro announcement (FOMC, CPI, employment) occurs, not just FOMC specifically — the same
event-risk-compensation mechanism Hypothesis F tested, generalized to the full class of scheduled
announcements it was originally drawn from. Pooling FOMC (31 already-verified events) with CPI (~48 monthly
releases) and the Employment Situation/NFP report (~48 monthly releases) over 2020–2023 would roughly
quadruple the event count, directly addressing Hypothesis F's own disclosed, pre-registered power limitation
— a principled reason to revisit, not a retry hoping for a different roll of the dice.

**This was not pursued to pre-registration**, because CPI and NFP release dates, unlike FOMC's publicly
archived meeting calendar, could not be independently verified through any tool available this session.

**Full data-acquisition attempt log (owner-directed dedicated session, 2026-08-04), by source category —
every attempt, and why it failed:**

| Source | URL(s) tried | Result |
|---|---|---|
| BLS.gov — news-release archives | `bls.gov/bls/news-release/cpi.htm`, `bls.gov/bls/news-release/empsit.htm`, `bls.gov/news.release/archives/empsit_02072020.htm` | HTTP 403 on every path tried, across two separate sessions — consistent with a domain-level bot-block, not a page-specific issue |
| BLS.gov — schedule pages | `bls.gov/schedule/2020/...`, `/2021/...`, `/2022/...`, `/2023/...` (found via search, not directly fetchable) | Same 403 pattern; not re-tested individually once the domain-level block was established |
| BLS public API (different subdomain) | `api.bls.gov/publicAPI/v2/timeseries/data/CUUR0000SA0` | **Reachable** (not blocked) — but returns *data values* by reference period, not a release-date calendar, and defaults to a recent 3-year window (2024–2026) with no release-date field in the schema. Not usable for this purpose even with a wider year range requested. |
| Federal Reserve — FRED / ALFRED / API | `fred.stlouisfed.org/release/dates?rid=50`, `alfred.stlouisfed.org/release?rid=345`, `api.stlouisfed.org/fred/release/dates?release_id=10` | HTTP 403 on all three, including the dedicated programmatic API endpoint — same bot-block pattern as BLS |
| Department of Labor | `dol.gov/newsroom/economicdata` | HTTP 403 |
| forexfactory.com | `forexfactory.com/calendar?month=jan.2020` | HTTP 403 |
| investing.com | `investing.com/economic-calendar/cpi-733`, `.../nonfarm-payrolls-227` | **Reachable**, returned real dates — but only the ~10 most recent releases (2025–2026); no accessible pagination to reach 2020–2023 (older history is loaded via AJAX this tool cannot trigger) |
| tradingeconomics.com | `tradingeconomics.com/united-states/inflation-cpi` | Reachable, same limitation — current/recent data only |
| Other aggregators | `usinflationcalculator.com`, `cpichart.com`, `tradingcalendar.com/nfp`, `briefing.com/economic-calendar` | Reachable but empty date tables or 2025–2026-only coverage |
| GitHub datasets | `canibringmycat/NFP-TSA`, `datasets/cpi-us`, `m3redithw/United-States-CPI-Prediction` | These are CPI-*value*/payroll-*value* time series for economic research, not release-date calendars — wrong data type, not a source-quality problem |
| Academic replication data | arXiv:2606.12872 ("Non-Spanning Identification of Scheduled Event Risk in Option Pricing") — explicitly described as using an "event calendar containing FOMC decision dates, CPI release dates, and NFP employment releases" | Directly relevant, but its data-source citation could not be extracted: PDF page-rendering is unavailable in this environment (`poppler-utils` not installed), and two targeted WebFetch summarization passes over the PDF did not surface the paper's own data-source sentence |
| Wikipedia | `en.wikipedia.org/wiki/Consumer_Price_Index_(United_States)` | 404 (article does not exist at that title) |

**Conclusion of this data-acquisition attempt**: every genuinely authoritative primary source (BLS, Federal
Reserve/FRED/ALFRED, DOL) is blocked at the domain level for this environment's fetch tool — not a
page-specific issue, confirmed by testing 3+ distinct paths per domain including a dedicated programmatic API
(api.stlouisfed.org) that still 403'd. The sources that ARE reachable either don't carry the needed data type
(GitHub value-series datasets) or only expose the current 1-2 years of history with no accessible pagination
(investing.com, tradingeconomics.com). NFP's "first Friday" convention has real, undocumented-here exceptions
and CPI has no derivable rule at all — fabricating ~96 dates from memory or a heuristic would violate the
exact standard Hypothesis F's own pre-registration set ("verified directly against the Federal Reserve's own
published calendars... not recalled from memory, given the explicit risk of misremembering specific calendar
dates"). **Disposition unchanged: real, credible, next-in-line candidate for this category — blocked on
external data verification, not rejected on mechanism or power grounds, and not testable responsibly without
either (a) a way to fetch bls.gov/federalreserve-family domains that this environment doesn't currently have,
or (b) the owner supplying/pointing to an already-verified CPI+NFP date source (a data file, a paid feed, or
a specific calendar the owner has independently confirmed).** No new pre-registration design work would be
needed if either becomes available — only the verified dates.

**Second dedicated data-acquisition session (2026-08-04, same day, owner-directed follow-up)** — additional
sources tried, specifically targeting official/government paths first per the owner's explicit priority
order:

| Source | Result |
|---|---|
| arXiv 2606.12872 via its HTML rendering (`arxiv.org/html/...`, not the PDF) | **Reachable this time** (the earlier PDF-only attempt was the limitation, not the paper itself) — but the paper's own data section states only "FOMC events use the meeting end date, and CPI/NFP events use public release dates," with **no source citation**, and its sample period (2022-05 to 2025-08) doesn't even cover this project's 2020-2023 development block regardless |
| Federal Reserve Bank of Philadelphia — Real-Time Data Research Center (`philadelphiafed.org/.../employ`) | HTTP 403 — same bot-block pattern extends to at least one regional Federal Reserve Bank, not just BLS/stlouisfed.org |
| BLS archived press releases, direct PDF paths (not `.htm`) | HTTP 403 — confirms the block is domain-wide regardless of file extension, not specific to HTML rendering |
| `download.bls.gov` (BLS's separate bulk-data-download subdomain) | HTTP 403 — the block extends even to BLS's programmatic bulk-download service, not just the marketing website |
| Federal Register (`federalregister.gov`) | Redirected to a bot-verification/CAPTCHA page (`unblock.federalregister.gov`) — not followed, since completing a bot challenge is outside what this tool can legitimately do, and would not have contained calendar data regardless (the Federal Register publishes regulatory notices, not routine statistical-release schedules) |
| econoday.com | HTTP 404 on the path tried |
| Targeted `WebSearch` queries for BLS's own archived-press-release **filenames** (not page content) | **Partial, genuinely new progress**: BLS's own archive naming convention is `cpi_MMDDYYYY.htm/pdf` and `empsit_MMDDYYYY.htm/pdf` — the release date is encoded directly in the filename, and several real, search-engine-indexed examples were found this way (e.g. `cpi_02132020`, `cpi_08122020`, `empsit_02072020`, `empsit_02042022`, `empsit_01062023`). This is a genuinely more trustworthy signal than the search tool's own narrative summaries, because it's a raw indexed filename from bls.gov's own domain, not a synthesized sentence. **But it does not solve the problem**: only a scattered ~12-15 of the 96 needed dates (4 years × 2 series × 12 months) surfaced this way, search indexing of every single month across 4 years is not guaranteed or systematic, and — critically — **the search tool's own narrative synthesis was independently caught making a real error** while investigating this (asserting a specific filename `empsit_01062023.pdf` corresponded to "January 2023" data released "February 3, 2023," when the filename's own encoding says the release date was January 6, 2023 — a genuine reference-month/release-date conflation). This confirms the concern already stated above: this indirect method is error-prone enough that it cannot be trusted to assemble a complete, verified calendar without independent confirmation this session cannot perform. |

**New, concrete, actionable finding for a human to complete directly**: BLS maintains exactly the two
consolidated index pages needed — `bls.gov/bls/news-release/cpi.htm` and `bls.gov/bls/news-release/empsit.htm`
("Archived News Releases") — which, per their own description surfaced in search results, list every
monthly release with its date in one place. **These pages are blocked for this session's automated fetch
tool, but are ordinary public web pages with no login requirement** — a human browsing directly (the owner,
or anyone without this specific bot-blocking problem) could very likely read off the complete, authoritative
2020–2023 CPI and Employment Situation release-date calendars from these two pages in a few minutes, which
would fully unblock this candidate. This is now the most concrete, lowest-effort path on record.

**Disposition after two dedicated data-acquisition sessions: still blocked, not rejected, hypothesis
unmodified.** The blocker is specifically this environment's automated-fetch access to bls.gov and the
federal-reserve-adjacent domain family (confirmed across BLS main site, BLS bulk-download subdomain, FRED,
ALFRED, the FRED API, DOL, and now the Philadelphia Fed) — not a lack of effort, not a mechanism problem, and
not something more searching from this environment is likely to solve. The two BLS archive index pages named
above are the clearest remaining path, but require either human browsing or a fetch-capable tool this
environment does not have.

**Verdict**: the accessible, verifiable sub-questions in this category are closed; the two real mechanisms
left standing (gamma/pinning; pooled scheduled-announcement drift) are both blocked — one on unowned options
data, one on unverifiable calendar data — neither on mechanism grounds. No new trial run this session.

## Category 7 — Statistical and quantitative relationships

Per the owner's own framing, this is explicitly a supporting toolkit ("statistics may discover evidence, but
are not themselves the explanation"), not a standalone mechanism category — treated here as the *methodology*
applied to Categories 1–6's candidates (block-bootstrap significance, PSR/DSR, purged CV), not as its own
source of candidates. No standalone item developed, consistent with the owner's own instruction not to mine
statistical relationships without a mechanism attached.

---

## Summary table

| Category | Status | New candidate? |
|---|---|---|
| 1. Trend/momentum | Short-horizon closed; long-horizon untested | **Yes — developed below** |
| 2. Mean reversion | Saturated across intraday and swing framings | No |
| 3. Volatility behavior | Closed as standalone predictor (ML1/ML2) | No (contingent follow-on only) |
| 4. Market regime | Closed as standalone predictor (ML1/ML2) | No |
| 5. Behavioral | Closed or untestable | No |
| 6. Scheduled/structural | Verified sub-questions closed; 2 real mechanisms blocked on external data (options OI; unverifiable CPI/NFP calendar) | No (blocked, not rejected) |
| 7. Statistical/quantitative | Not a standalone category by the owner's own framing | No |

**This is the correct, disciplined shape of result for a mature research program**: six of seven categories
are substantially covered by fifteen already-closed hypotheses and two mechanism-landscape sweeps: one
category yields a single, genuinely novel, well-evidenced candidate. Per the owner's explicit instruction
("investigate fewer ideas deeply... do not generate dozens of weak ideas"), that one candidate receives full
treatment; the others are not force-developed merely to produce more entries.

---

## Candidate 1 (→ Hypothesis N): Long-horizon sign-based time-series momentum

### Step 1 — Mechanism explanation

**What creates the edge**: gradual diffusion of fundamental information into price. When new information
relevant to an asset's value arrives, it is not instantaneously and fully impounded into price — investors and
institutions update their views and rebalance positions gradually (analyst revisions lag news; institutional
mandates and internal review cycles slow reallocation; behavioral anchoring keeps some participants
under-weighting new information relative to prior beliefs). This under-reaction causes price to continue
drifting in the direction of the information's implication for one to several months after the initial move,
before eventually over-correcting and partially reversing beyond about a year (Moskowitz, Ooi & Pedersen 2012;
this partial-reversal finding is itself evidence the effect is a genuine under/over-reaction dynamic, not a
simple risk premium, since a pure risk premium would not predict subsequent reversal).

**Participants and the named loser**: slow-reacting fundamental investors and mandate-constrained institutions
(index-tracking funds rebalancing on a schedule, active managers whose review cycles lag price action,
retail investors anchored to a prior valuation) are the structurally slow side — the named loser in the sense
of §0.6, though this is explicitly a "slow reaction," not an adverse-selection story like every closed
MNQ-intraday mechanism. Trend-following CTAs and systematic momentum funds are the named beneficiary,
and have run this as a real, industry-scale strategy for decades (the CTA/managed-futures industry itself
is direct evidence the mechanism is real and durable at the *asset-class* level, independent of this
project's own test).

**Why it might survive competition, stated honestly with a specific, current counter-argument**: the original
2012 result is now 14 years old, and general factor-decay literature (McLean & Pontiff 2016 and successors)
documents post-publication return erosion for many anomalies. A directly relevant, very recent (July 2026)
working paper — "Is Trend Still Your Friend? A Microstructural Account of the Demise of Short-Term
Trend-Following" (arXiv:2607.01550) — finds that **post-2008, trend PnL has collapsed specifically on
small-tick contracts (in volatility-normalized terms) across signal horizons, while remaining materially
intact on large-tick contracts**, and explicitly notes this decay pattern does *not* show the recovery
signature expected of ordinary crowding (crowding-driven decay recovers as excess capital exits; this decay
has not). **MNQ/NQ is very plausibly a small-effective-tick contract** — this project's own v14.0 MBO cycle
already established that MNQ's book is speed-dominated with an essentially always-one-tick-wide market,
consistent with the paper's "small tick" category. This is a specific, sourced, current reason for elevated
skepticism, not a generic "it's probably crowded" hedge — it is disclosed here before any result is seen, per
this document's own pre-registration discipline. The paper's own scope is explicitly about *short-term*
signal decay and does not confirm or rule out whether the classic 12-month lookback specifically is similarly
affected, and does not mention equity index futures by name — so this is elevated-but-not-decisive caution,
weighed honestly rather than treated as either a disqualifier or a reason for false confidence.

**Why this is genuinely distinct from Hypothesis A/D, stated explicitly rather than left implicit**: (1)
signal construction — Hypothesis A/D use a discrete breakout event (price sets a new N-day extreme);
this candidate uses a continuous sign-of-trailing-return signal present on every trading day, the literal
MOP construction; (2) horizon — Hypothesis A/D use a 20-trading-day (~1 month) lookback exclusively; this
candidate tests 63/126/252-trading-day (~3/6/12 month) lookbacks, the range MOP's own literature documents
the effect concentrating in and Hypothesis A/D never touched; (3) source pedigree — Hypothesis A/D originated
from a rank-6 practitioner book (Kevin Davey, internally self-contradictory on the exact question tested);
this candidate originates from a peer-reviewed, 58-market academic result. These are the same three axes
(signal type, horizon, evidentiary source) this project has previously required before treating a
similar-sounding idea as non-duplicative (e.g., the CME-matching resolution's own reasoning).

### Step 2 — Falsifiable hypothesis

For lookback L ∈ {63, 126, 252} trading days (fixed set, chosen to span MOP's own documented effective range;
not tuned by testing many values and reporting the best):

- **Signal**: on trading day *t*, `trailing_return(t) = close(t-1) / close(t-1-L) − 1`, using only information
  available through day *t-1* (no lookahead). `side(t) = +1` if `trailing_return(t) > 0`, `−1` if `< 0`,
  excluded if exactly `0`.
- **Prediction**: forward markouts aligned with `side(t)` are positive and statistically distinguishable from
  zero at forward horizons of 5, 20, and 60 trading days — i.e., a positive-momentum day should be followed by
  further net-positive movement over the following week/month/quarter, and symmetrically for negative.
- **Falsification**: if fewer than 2 of the 3 forward horizons, for a given L, are simultaneously significant
  (α=0.05), in the correct direction, and economically material (≥2.0 MNQ points, matching Hypothesis A's own
  pre-set floor for direct comparability), that lookback is falsified. If all three L values are falsified,
  the candidate as a whole is falsified.

### Step 3 — Testing plan

- **Data**: front-month continuous daily bars derived from the audited, roll-adjusted 1-minute OHLCV corpus
  (`engine.corpus.load_continuous_front_month`), identical construction to Hypothesis A/D/E.
- **Sample period**: **2020–2023 development block only**, per RESEARCH_RULES.md §0.8. 2024 (validation) and 2025
  (one-shot holdout) are untouched. If a lookback survives, confirming against 2024 is a separate, later,
  independently-logged step — not folded into this trial.
- **Significance method**: `engine.features.significance.block_bootstrap_mean`, reused unchanged from
  Hypothesis A/D/E. **Block size set to 63 trading days** (materially larger than Hypothesis A's 10-day
  block), because this signal's own persistence timescale (a 12-month trailing-return sign can stay
  unchanged for long stretches) is much longer than a breakout event's, and a block size tied only to the
  forward-horizon length (as in Hypothesis A) would understate the true serial dependence and overstate
  power — this is a deliberate, disclosed methodological adjustment for this specific signal type, not an
  arbitrary choice.
- **Honest power disclosure, stated before running (RESEARCH_RULES.md §0.5's "bets, not bars" standard)**: MNQ's
  owned corpus spans only 6 years; the 2020–2023 development block contains only a handful of genuine
  trend-sign regimes (COVID crash, 2021 uptrend, 2022 bear, 2023 recovery) at a 12-month lookback. The
  raw signal-day count will be in the hundreds, but the **effective number of independent bets is much
  closer to the number of sign-regime changes — plausibly fewer than 10** over the whole development block.
  This is very likely underpowered by construction, in the same honest sense Hypothesis D's own retroactive
  power analysis found. This is disclosed now, not discovered after an inconvenient result: **a null result
  here should be read as uninformative-to-weakly-informative given the sample, not as strong disconfirming
  evidence**, and any positive result must be treated as provisional and specifically checked against the
  2024 validation block before being taken seriously, not accepted on this trial alone.

### Step 4 — Realistic profitability evaluation

Not reached in this trial. Per this project's own established two-stage discipline (Hypothesis A/D/E all
used the same convention), this is a **markout/forward-return test of signal content**, not a backtest —
it establishes whether directional information exists at all before any cost, execution, or sizing model is
applied. If a lookback survives, net-of-cost evaluation (commissions, spread, slippage, realistic fills, and
the §0.1 market-determined-stop/3%-equity sizing workflow) is a required, separate, later step before any
profitability claim — exactly as RESEARCH_RULES.md §0.4/§0.1 requires and as every surviving Phase 5–8 candidate would
still need regardless of this trial's outcome.

### Step 5 — Robustness testing

Deferred, contingent on this trial's own result. If any lookback survives Step 2's falsification test on the
2020–2023 development block: (a) check against 2024 (validation block) before further work, (b) check
sensitivity to L within a reasonable neighborhood of the surviving value (not cherry-picking a new L outside
the pre-registered set), (c) apply PSR before DSR per RESEARCH_RULES.md §0.5, (d) regime-by-regime breakdown per
RESEARCH_RULES.md §0.8. None of this is performed in this trial if all three lookbacks are falsified.

### Variant budget

3 trials (one per lookback L), logged against the declared budget of 45. Pre-trial cumulative count: 32/45.
Post-trial: 35/45, 10 remaining.

**Disposition**: formally pre-registered as Hypothesis N in `PHASE5_HYPOTHESIS_N_
PREREGISTRATION.md`, tested immediately in this same session per this project's own established precedent
(every prior Hypothesis A–M was pre-registered and executed within one session once identified) and per the
owner's own explicit authorization of the full 5-step evaluation framework for this research phase.
