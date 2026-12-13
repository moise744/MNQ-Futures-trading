# Deep Mechanism-Discovery Web Sweep (2026-08-06)

**Owner-directed task, explicitly NOT strategy creation or indicator optimization.** A comprehensive,
iterative mechanism-discovery pass through academic literature, exchange documentation, institutional
research, and regulatory publications, screening every candidate against six required criteria: (1) genuinely
new relative to this project's closed-hypothesis log, (2) a stated economic mechanism, (3) a named loser,
(4) a reason it might persist under competition, (5) testability with owned or freely-obtainable data, and
(6) not merely technical analysis, indicator optimization, anecdotal advice, or unsupported claims. Per
RESEARCH_RULES.md §0.20, this is Discovery-phase work — no hypothesis is tested, no profitability claim is made.

**Result: one genuinely novel, well-evidenced candidate identified (§5) — not yet pre-registered.** Twelve
other leads were checked and rejected (§2–§4), each with a stated reason. This document itself is the
Discovery output; per this project's own established two-step precedent (`CAPITULATION_CANDIDATE_COT_
EVIDENCE_AND_STATUS.md` did the same for Hypothesis M), pre-registration is a distinct next step, gated on a
data-acquisition task identified in §5.4, not written here.

## 0. Novelty baseline established before searching

Before searching, this project's full closed-mechanism inventory was reconstructed from source documents
(not from memory alone): the sixteen v14.0 MBO-era mechanisms (`MBO_HYPOTHESIS_COMPLETE_AUDIT.md`), the
seventeen v15.0 OHLCV-era Phase 5 hypotheses A–O plus ML1/ML2 (`PHASE5_PROGRAM_CLOSING_REPORT.md` and each
hypothesis's own pre-registration), the two mechanism-landscape sweeps (`MNQ_MECHANISM_DISCOVERY_RESEARCH_
MAP_V1/V2.md`), the cross-market `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md`, the Johnson DMA book's rejected
candidates, the video-transcript claims catalog, and this week's exchange-documentation pass
(`MNQ_EXCHANGE_DOCS_AND_ACADEMIC_SOURCING_2026-08-06.md`). Every candidate below was checked against this
full inventory, not just recalled loosely.

## 1. Search rounds conducted

Four rounds, roughly matching the four source types requested: (1) academic literature — VPIN/flow toxicity,
Fed reverse-repo liquidity commentary, market-maker inventory research, overnight-vs-intraday return
literature, CME matching-engine/latency research; (2) exchange documentation — already substantially covered
in this week's earlier pass, re-confirmed rather than repeated; (3) institutional/independent research — a
directly MNQ-specific arXiv/SSRN paper (§3); (4) regulatory publications — CFTC Office of the Chief Economist
staff papers, SEC market-structure research. All searches and fetches were logged as performed (not
paraphrased from memory); URLs are cited throughout.

## 2. Rejected: academic literature candidates

- **VPIN / order-flow toxicity** (Easley, López de Prado & O'Hara 2012, *Review of Financial Studies*) —
  real, well-established academic microstructure metric. Rejected on novelty grounds: it is a more
  sophisticated, volume-bucketed construction of the same signed-order-flow concept this project has already
  tested three times in the MBO era (idea #10 order-flow-imbalance-as-fill-quality, idea #15 best-level net
  order flow, idea #18 signed-flow persistence — all null/rejected), and VPIN's own primary academic use is
  forecasting *volatility*, not *direction* — directly overlapping ML1/ML2's own already-closed finding of
  zero directional predictive value from volatility-state features.
- **Federal Reserve reverse-repo drainage / repo-market stress** — real macro phenomenon, but the sources
  found (financial-advisor blogs, an IMF working paper on debt-ceiling repo volatility) describe a slow-moving
  balance-sheet/liquidity narrative, not a specific, falsifiable, named-loser market mechanism at any tested
  timeframe. Fails RESEARCH_RULES.md §0.6's mechanism-clarity gate as stated — more macro commentary than a testable
  claim, and would need its own translation into a specific signal that no source actually proposes.
- **Market-maker inventory management / dealer gamma** (Journal of Futures Markets 2025, option-order-
  imbalance-driven reversals) — real, credible academic finding, but concerns *options* order imbalance and
  dealer inventory — the same already-disclosed, data-blocked category (options-dealer gamma/pinning, no
  owned options open-interest data) carried on this project's books since the mechanism-landscape sweeps.
- **CME Globex matching-engine/queue latency** — confirms already-closed v14.0 finding (MNQ's touch is
  speed-dominated, sub-10-microsecond latency races); no new angle.
- **Overnight-vs-intraday return premium and reversal literature** (Della Corte & Kosowski, "Overnight-
  Intraday Reversal Everywhere"; Federal Reserve Bank of New York Staff Report 917, "The Overnight Drift";
  Akbas et al., "Overnight returns, daytime reversals, and future stock returns") — genuinely well-evidenced,
  cross-asset academic literature, including a documented "tug of war" mechanism (overnight noise-trader
  moves vs. daytime arbitrageur correction) with real reported Sharpe ratios in other futures markets. **This
  is the closest miss of the academic-literature round.** It was not carried forward as a new candidate
  because this project already tested the underlying premise directly on MNQ's own data
  (`ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md`: overnight-vs-intraday return decomposition, p=0.807,
  inconclusive) — the *specific* claim in the literature (overnight return sign/magnitude predicting the
  *following* intraday reversal, a conditional relationship, not simply "is overnight return positive")
  is more precise than what was tested, and is flagged here as a legitimate, narrower re-specification for a
  future session to evaluate on its own pre-registration merits — not developed further in this pass because
  it would need its own honest assessment of whether a conditional respecification of an already-inconclusive
  test clears RESEARCH_RULES.md §0.22's reopening bar, which deserves dedicated attention, not a rushed add-on here.

## 3. Rejected: the Mesfin (2026) independent-researcher falsification study

A direct hit for relevance: **"Structural Limits of OHLCV-Based Intraday Signals in MNQ Futures: A Systematic
Falsification Study"** (Mathias Mesfin, arXiv:2605.04004, also on SSRN and ResearchGate, May 2026) — an
independent researcher's own systematic falsification study, testing fourteen OHLCV-based intraday signal
families (ORB, gap fill/continuation, volume spikes, Asia-session expansion, liquidity-grab reversal,
Ornstein-Uhlenbeck mean reversion) on 947 days of MNQ 5-minute bars, 2021–2025, against walk-forward,
minimum-T-statistic, minimum-trade-count, and year-stability criteria. **Every signal failed** except two
"positive control" signals presented as validating the methodology.

**Read in full (not just abstract) before assessing.** Two things follow:

1. **This is a genuinely real, findable, non-fabricated piece of research** — verified independently via its
   SSRN listing, a NEP (New Economics Papers) market-microstructure report citation, and a companion paper
   (arXiv:2605.11423, "A Validated Volatility-Volume-Gap Classifier for Regime Identification in MNQ Intraday
   Data") by the same author, fetched separately and confirmed to be honestly non-directional in its own
   abstract ("the observed structure does not translate into a robust standalone trading signal"). Its
   reference list includes real, independently-verified academic papers (Gao/Han/Li/Zhou 2018 JFE; Easley/
   López de Prado/O'Hara 2012 RFS), not fabricated citations.
2. **It supplies no new candidate mechanism this project should adopt**, for reasons that matter enough to
   state explicitly rather than skip past:
   - Its one "almost-interesting" result (gap-continuation-short with a Kalman-velocity filter, T=3.23,
     N=22) is explicitly disclosed by its own author as underpowered and not validated — and, independently
     of that, it has **no stated economic mechanism or named loser at all**, purely a statistical pattern.
     This fails criterion (2) and (6) of this task's own screening standard outright.
   - Its two "positive control" signals (RTH Confluence Signal, London Session Signal B) — the only
     part of the paper reporting extraordinary results (T=5.83/5.15, Sharpe ratios as high as 5.09 on
     196–538 trades) — are explicitly described by the author as being **"from a separate research program"
     and "not the subject of this paper."** No independent methodology paper for either signal could be
     found despite a dedicated search. This means their construction, parameter search history, and honest
     out-of-sample status cannot be verified at all. Per RESEARCH_RULES.md §0.12 ("a source's rank... is not a
     guarantee of its own internal consistency — trust must still be evaluated per claim") and §0.7's
     curve-fitting/confirmation-bias checks, unverifiably-high Sharpe ratios from an unaffiliated,
     non-peer-reviewed source's *unaudited* side-claim are exactly the kind of result this project's own
     evidence standard requires treating with elevated, not reduced, skepticism — not adopting them, and
     not even treating them as a credible existence-proof, absent independent replication this project would
     have to perform itself (at which point it is this project's own evidence, not Mesfin's, that would
     matter, per §0.12's ranking).
   - Overall, the paper's substantive contribution — plain OHLCV-based intraday signals on MNQ do not clear
     realistic friction — **reinforces, via a plausible independent source, this project's own already-
     extensive convergent finding** (Hypotheses A, C, G, L and now O all failed for structurally the same
     reason). This is corroborating context, not a new candidate.

## 4. Rejected: exchange/regulatory documentation (this week's earlier pass, re-confirmed)

CME price limits, the Micro E-mini market maker program, block trade/EFP thresholds, and Nasdaq-100
quarterly rebalancing/reconstitution were already checked in `MNQ_EXCHANGE_DOCS_AND_ACADEMIC_SOURCING_
2026-08-06.md` earlier this session and are not repeated here. SEC market-structure research (Rule 605/NMS
reforms) was checked this round and found inapplicable — the SEC's jurisdiction covers securities/equities
execution quality, not CFTC-regulated futures; MNQ is not in scope of any SEC market-structure initiative
found.

## 5. Surviving candidate: retail ("non-reportable") futures positioning as a persistent contrarian-flow drag

### 5.1 What was found

The CFTC's own Office of the Chief Economist published, in February 2024, **"Retail Traders in Futures
Markets"** (Ferko, Mixon & Onur, OCE Staff Papers and Reports No. 2023-002) — a genuine regulatory research
paper using CFTC's own proprietary account-level margin and position data (not a proxy, not a survey) to
characterize self-directed retail futures trader behavior broadly. Its headline findings, directly checked
against the source (not paraphrased from a secondary summary alone):

- **Retail futures traders systematically trade contrarian to price**: they enter long (short) positions
  when price has been *declining* (*rising*) — i.e., they buy dips and sell rallies as a population-level
  pattern, not an occasional behavior.
- **Most self-directed retail futures traders lose money**, with stated behavioral explanations (learning-by-
  trading, overconfidence).
- Median retail position duration is **4 days** — a specific, stated, multi-day holding horizon.

### 5.2 Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

**Named loser**: self-directed retail futures traders, documented directly by the CFTC (not inferred, not a
practitioner claim) to (a) trade contrarian to the prevailing price trend and (b) lose money on net, most
plausibly because their contrarian entries are a behavioral/overconfidence bias rather than a
value-informed view. This is a materially stronger, more directly evidenced loser than several already-
tested hypotheses' own loser stories (this project's own prior results docs repeatedly flag "weak loser" as a
downgrade reason — e.g., catalog entries throughout the video-transcript work, the closing-auction candidate).

**Proposed mechanism**: as retail's contrarian flow accumulates against an ongoing price trend, it acts as a
persistent, price-insensitive counter-pressure — a small but real drag on trend continuation, similar in
spirit to (though mechanistically distinct from) the already-tested Hypothesis M's capitulation-event
mechanism. Once retail's contrarian capacity or conviction is exhausted (measurable, in principle, as a
COT-visible shift or deceleration in the non-reportable category's own contrarian position-building), the
suppressed trend should be freer to continue or accelerate — an "absorption-then-release" dynamic, not a
single-event capitulation.

**Distinguished explicitly from Hypothesis M** (already-closed, same COT data source): M tested a single-
session, large (330-point) *intraday drawdown event* triggering *forced* liquidation of an already-existing
long position, with reversion measured in minutes to hours. This candidate is a *multi-day, ongoing-flow*
mechanism — retail's *week-to-week contrarian position-building itself* (not a forced-liquidation event) as
the object of study, at a horizon (matching the CFTC paper's own 4-day median holding period) of days, not
minutes. Per RESEARCH_RULES.md §0.22, a materially different mechanism, construction, and timeframe using an
overlapping data source is correctly registered as a new candidate, not a reopening of M — stated here
explicitly so this judgment is visible and challengeable, not assumed silently.

### 5.3 Why it might persist (staleness gate, RESEARCH_RULES.md §0.7)

The general "dumb money" phenomenon — that unsophisticated flow is systematically poorly timed and
under-performs — is not a fringe idea: **Frazzini & Lamont (2008), "Dumb Money: Mutual Fund Flows and the
Cross-Section of Stock Returns"**, *Journal of Financial Economics* 88(2), 299–322 (independently verified:
NBER working paper w11526, SSRN, ScienceDirect) documents this exact pattern in mutual fund flows over
1980–2003 and finds it durable across decades, not arbitraged away — because the underlying supply of
uninformed flow is a standing behavioral feature of a large population, not a one-time informational
quirk a sophisticated trader can simply front-run once and exhaust. The CFTC's 2024 paper independently
confirms the same behavioral pattern in a different population (self-directed futures traders) and a
different, more recent sample. Two independent evidentiary bases (a 2008 peer-reviewed academic paper on
mutual funds; a 2024 regulatory research paper on futures traders directly) converging on the same underlying
behavioral mechanism is a meaningfully stronger persistence case than most candidates this project has
developed from a single source.

**Honest staleness caveat, stated per this project's own discipline**: "smart money vs. dumb money" as a
general concept is well known among professional traders and quant researchers — this is not an obscure
idea. What is *not* already known or tested by anyone this project can find is whether MNQ's own specific,
unusually retail-long-concentrated COT profile (already established for Hypothesis M — 3–5x NQ/ES's
non-reportable share) produces a *measurable, MNQ-specific* version of this drag-and-release dynamic at a
multi-day horizon. This distinguishes the claim from "dumb money exists" (well known, not itself testable)
and grounds it in this project's own specific, previously-gathered evidence about MNQ's participant base.

### 5.4 Testability — the one open item before pre-registration

**Data required**: a full weekly time series (not the two snapshots already pulled for Hypothesis M) of
CFTC Traders in Financial Futures (TFF) non-reportable position data for the Micro E-mini Nasdaq-100 (MNQ),
spanning the 2020–2025 corpus window, cross-referenced against MNQ's own weekly price return over the same
window.

**Confirmed testable, not blocked**: CFTC's historical COT data (`cftc.gov/MarketReports/CommitmentsofTraders/
HistoricalCompressed/`) is freely downloadable by year in text and Excel formats back to well before this
project's 2020 start date — this is a fundamentally different situation from the Category 6 CPI/NFP calendar
blocker (BLS/FRED/DOL domains returning HTTP 403 across every path tried in a prior session): COT data is a
standard, publicly archived government dataset with no access restriction found. MNQ is confirmed to be
separately reported in COT's TFF category (not aggregated with the full-size or E-mini Nasdaq-100 contracts)
— verified directly against this project's own already-successful two-snapshot pull for Hypothesis M, which
reported MNQ-specific non-reportable long/short shares distinct from NQ and ES.

**What is NOT yet done, and is the actual next step, not this document**: downloading and parsing the full
weekly historical series (a new, one-time data-acquisition task, analogous to how the OHLCV and MBO corpora
were each acquired and audited before use), building a small feature module to compute week-over-week
non-reportable position change against MNQ's own weekly return, and only then writing a formal
pre-registration with a fixed signal definition, decision rule, and materiality floor — exactly the same
two-stage discipline this project already used for Hypothesis M (evidence-gathering document first,
pre-registration second, as a distinct, later step). Per RESEARCH_RULES.md §5 point 7, a new data-acquisition task
is a reasonable point to surface for visibility before committing further effort, rather than silently
starting it inside this same Discovery-phase report.

### 5.5 Explicit disposition

**A genuinely novel, adequately-mechanized, well-evidenced candidate has been identified.** It clears all six
of this task's screening criteria: novel relative to the closed-hypothesis log (§5.2's explicit distinction
from Hypothesis M); a stated economic mechanism (contrarian retail flow as persistent trend-drag,
absorption-then-release); a strong, directly-evidenced named loser (CFTC's own 2024 account-level research on
self-directed retail futures traders); a credible, cross-source persistence argument (Frazzini & Lamont 2008
+ the CFTC's own independent 2024 confirmation); confirmed testability with a freely-obtainable, unblocked
data source; and it is not technical analysis, indicator optimization, or anecdotal claim of any kind — it is
built entirely from regulatory account-level data and peer-reviewed academic literature.

**Per RESEARCH_RULES.md §0.20, this document is the Discovery-phase output. Pre-registration is not written here** —
it requires the data-acquisition step named in §5.4 first, matching this project's own established
precedent for exactly this kind of candidate.

## 6. Summary disposition of this sweep

| Candidate | Source type | Verdict |
|---|---|---|
| VPIN / order-flow toxicity | Academic | Rejected — overlaps 3 already-closed MBO order-flow tests |
| Fed reverse-repo liquidity drain | Macro commentary | Rejected — no stated falsifiable mechanism |
| Market-maker inventory / dealer gamma | Academic | Rejected — options data, already data-blocked |
| CME matching-engine latency | Institutional/technical | Rejected — reconfirms closed v14.0 finding |
| Overnight-to-intraday reversal (conditional) | Academic | Not carried forward — a legitimate, narrower re-specification of an already-inconclusive test, flagged for a future session's own dedicated 0.22 assessment |
| Mesfin (2026) OHLCV falsification study | Independent/preprint | Rejected — its one candidate lacks a mechanism/loser; its "positive controls" are unverifiable and not adopted |
| CME/Nasdaq-100 exchange documentation | Exchange docs | Rejected — see prior report this session |
| SEC market-structure research | Regulatory | Inapplicable — securities jurisdiction, not futures |
| **Retail/non-reportable contrarian futures flow** | **Regulatory (CFTC) + academic** | **Genuinely novel candidate — Discovery complete, pre-registration pending a data-acquisition step (§5.4)** |

Per RESEARCH_RULES.md §0.15/§0.20, this candidate now enters this project's standing research-priority queue as
Discovery-complete. Whether to proceed immediately to the data-acquisition step, or to weigh it against other
priorities (the variant budget's 8 remaining trials, the deprioritized-but-not-closed short-horizon reversal
family), is an explicit judgment for the next session — not assumed automatically here.
