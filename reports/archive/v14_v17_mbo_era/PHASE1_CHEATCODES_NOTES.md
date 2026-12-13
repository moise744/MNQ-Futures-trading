# Phase 1 — Detailed Reading Notes: *Algo Trading Cheat Codes* (Kevin J. Davey)

Living document, updated chapter by chapter. Per RESEARCH_RULES.md §2/§0.12: read cover to cover, never skim.

**This is the fourth book in the approved reading order** (AFML → MLAM → Halls-Moore → **Algo Trading Cheat
Codes** → Entry and Exit) and the first at **rank 6** of RESEARCH_RULES.md's source-authority hierarchy: "strategy and
idea books and trading examples... treated only as hypothesis generators, never as authorities. An entry,
exit, or indicator appearing in one of these books is a candidate to test, exactly like an idea from any other
source — it earns no special credibility from having appeared in print, and no strategy is ever adopted
because a book said it works." This is a deliberately different, more skeptical default posture than the
rank 4-5 treatment given to AFML, MLAM, and Halls-Moore.

**Book profile**: 186 pages, a short, retail-practitioner-oriented book by a self-described full-time
independent futures algo trader (author of "Building Winning Algorithmic Trading Systems" and a former
championship-winning trader). Structured as 10 chapters in 4 informal sections: General Tips & Advice
(Ch.1-3), Improving Entries (Ch.4-5: bar-size study, mean-reversion study), Improving Existing Strategies
(Ch.6-7: risk-protection techniques, bull/bear regime trading), and Improving Exits (Ch.8-10: exit testing,
reward/risk study, profitable-closes study). Unlike the first three books, this is **not** a research
monograph or textbook — it is explicitly framed by the author as a distillation of his own personal research
("Algo Trading Cheat Codes" at the end of each chapter), aimed at intermediate/advanced retail algo traders.
**Every empirical claim, "study," and cheat code in this book must be treated as an unverified, single-author,
likely-not-peer-reviewed claim** — a candidate hypothesis to log, never evidence, per the rank-6 posture
above. The book explicitly does not cover position sizing, psychology, or portfolio management (author's own
stated scope limitation) — RESEARCH_RULES.md's own capital/risk workflow (§0.1) and validation standards (§0.5/§0.7)
remain the sole authority on those topics regardless of anything said here.

**Extraction note**: the PDF was extracted via `pypdf` (`python`, not `python3`, per the established
environment fix) to a scratchpad `.txt` file, 186 pages → 4057 lines. No diagrams/figures have needed direct
PDF inspection so far (Ch.1-2 are prose/bullet-list only).

---

## Chapter 1 — Is Algo Trading Getting Harder?

### Core ideas

1. **A staleness/crowding thesis, self-stated by a practitioner rather than derived from data**: the author
   argues algo trading has become dramatically more popular and competitive since his first book (2014),
   citing anecdotal Google Trends growth, more available trading platforms (~20 now vs. a handful 25 years
   ago), and a belief that "the shelf life of algo strategies will decrease as a result." This is presented as
   opinion/experience, not a tested claim — explicitly a **reasonable hypothesis** in RESEARCH_RULES.md §6's terms, not
   established fact or statistical evidence.
2. **Two named failure modes for newer algo traders**: over-optimization (encouraged by many trading-platform
   "strategy builder" tools) and blind trust in automated/randomly-generated strategy-discovery software. Both
   claims are consonant with, and do not add new content beyond, this project's own already-extensive
   overfitting/variant-budget discipline (AFML Ch.11, already logged in depth) — the author's framing is
   informal and anecdotal where AFML's is rigorously derived; no new technique here, only a validating,
   practitioner-level echo.
3. **"Algo Trading Cheat Codes" (the chapter's own summary)**: use a proven strategy-development process; be
   unique (non-standard bar sizes, e.g. 59- or 61-minute bars instead of 60; cross-market signals, e.g. crude
   oil predicting gold; "trade against where the crowd's stops are"); continuously improve; expect strategies
   to decay and have replacements ready ("Strategy Factory®," his branded process, not detailed here).

### Assumptions / evidence status

Every claim in this chapter is **speculation or the author's own experiential opinion** (RESEARCH_RULES.md §6, kind
5) — no data, no backtest, no citation is given for the crowding/decay thesis or for any of the "be unique"
suggestions. This is expected and appropriate for this chapter's explicit place in the book's own "General
Tips" section, but must be logged accordingly: nothing here is evidence, but several of the "be unique"
suggestions are legitimate, novel-to-this-corpus **hypothesis-generation prompts** worth logging as candidates
to test independently, exactly per the rank-6 treatment.

### How this relates to project objectives

- The crowding/staleness thesis directly reinforces RESEARCH_RULES.md §0.7's own staleness gate (a well-known,
  widely-published pattern is likely already priced/arbitraged) — a convergence, not new content, but a
  useful practitioner-level corroboration of a principle already adopted for other reasons.
- **Two genuinely new, testable hypothesis-generation prompts** for a future Phase 4/5 MNQ research question,
  neither previously present in the corpus: (a) **non-standard bar sizes** (e.g., testing MNQ signals on
  59-minute or 61-minute bars instead of round numbers, on the theory that round-number bar boundaries are
  where crowded algo activity concentrates) — a specific, falsifiable idea distinct from anything in AFML's
  own bar-construction critique (Tension #1, which is about bar *type* — time vs. volume/dollar — not
  specifically about avoiding round-number time intervals); (b) **cross-market signals** (e.g., testing
  whether a correlated instrument's price action predicts MNQ, structurally similar to the cointegration
  candidate already resolved out of scope per Q_HM12.1 — this idea would need the same scope check applied,
  since it is explicitly a cross-instrument signal, not a single-instrument reformulation).
- The "trade against where the crowd's stops are" idea is a variant of stop-hunting/liquidity-run hypotheses
  already implicit in the archived v14.0 MBO-microstructure cycle (queue-position/predatory-algorithm
  concepts, per AFML Ch.19's predatory-algorithm taxonomy, already logged) — not new, but a reminder this
  project's own archived microstructure findings remain a relevant reference point per RESEARCH_RULES.md §2.

### Comparison with previously read books

No direct methodological overlap with AFML/MLAM/Halls-Moore's own technical content — this chapter is pure
practitioner commentary. Its crowding/staleness thesis is a **Convergence** with RESEARCH_RULES.md's own staleness
gate and with AFML Ch.11's over-optimization warnings, arrived at via personal experience rather than
statistical derivation — consistent with, not contradicting, prior findings.

### Open questions / research opportunities

- **Q_CC1.1 (speculative)**: does testing MNQ signals on deliberately non-round bar intervals (e.g., 7-minute,
  13-minute, or other primes/non-standard values, generalizing the author's 59/61-minute suggestion to this
  project's 1-minute-bar-aggregation context) reveal any difference in signal quality relative to standard
  round-number aggregations? A cheap, easily-testable Phase 3 hypothesis, though the underlying mechanism
  claim (round-number bars are where crowded algo activity concentrates) is itself unverified and must be
  independently checked, not assumed, before use.
- **Q_CC1.2 (speculative, scope-conditional)**: cross-market signal ideas (e.g., a correlated instrument
  predicting MNQ) would need the same outright-MNQ-only scope check already applied per Q_HM12.1's resolution
  — likely out of scope unless reformulated as a single-instrument idea, or explicitly re-raised with the
  owner as a distinct case (a leading indicator relationship is a different structure than a cointegrated
  pairs trade, and may warrant its own scope discussion rather than being assumed identical to Q_HM12.1).

### Candidate refinement log — Chapter 1 (continuing the cumulative count from Halls-Moore's 115)

- **#116 (speculative)**: test non-round-number bar-aggregation intervals for MNQ signals, on the unverified
  hypothesis that round-number intervals concentrate crowded/predictable algo activity. Source: Ch.1's "try
  to be unique" cheat code. Requires independent mechanism verification before pursuit (RESEARCH_RULES.md §0.6).
- **#117 (speculative, scope-conditional)**: cross-market leading-indicator signals for MNQ — flagged as
  likely requiring the same scope discussion as Q_HM12.1, not assumed resolved by that prior decision. Source:
  Ch.1.

---

## Chapter 2 — Full Time Algo Trading

**Assessment: not a research or strategy chapter at all** — pure career/business-model commentary (the
tradeoffs of "pajama trading" on personal capital vs. proprietary trading firms vs. "we'll-fund-you"
combine/evaluation models vs. becoming a registered Commodity Trading Advisor vs. joining a professional
fund). No statistical claim, no strategy idea, no testable hypothesis of any kind appears in this chapter.

This is explicitly out of RESEARCH_RULES.md's scope on its own terms: the project's mission (§1) is a systematic
*research* framework, and business-model/career decisions are not part of that mission at all (distinct from,
and further removed than, the data-source or instrument-scope questions raised by other out-of-scope content
earlier in the corpus, e.g. Halls-Moore's NLP/portfolio chapters — those were at least methodologically
relevant even when their specific application was out of scope, whereas this chapter has no methodological
content of any kind to extract). One incidental, passing note: the "we'll-fund-you" combine/evaluation-account
model described here (citing TopStep and Earn2Trade by name) is the same general category of business this
project's own archived v14.0 cycle targeted (Earn2Trade Gauntlet Mini 50K) before the v15.0 pivot explicitly
and permanently removed all prop-firm/evaluation-account structure from scope (RESEARCH_RULES.md §0.9) — mentioned
here only as a point of historical continuity, not a reason to revisit that already-settled decision.

No candidates or open questions logged — this chapter contains nothing for a research framework to act on.

## Chapter 3 — 15 Algo Trading Tips

Concise treatment: a list of 15 practitioner maxims, all opinion/experience (RESEARCH_RULES.md §6 kind 3-5), several
of which are direct, informal echoes of principles this project has already adopted from far more rigorous
sources — logged as **Convergences**, not new content:

- **Tip #2/#3 (no universal pattern across markets or bar sizes)**: "NO PATTERN WORKS WELL EVERYWHERE" —
  directly consonant with RESEARCH_RULES.md's own instrument-specific, evidence-first posture (nothing is assumed to
  transfer from one market/timeframe to another without testing).
- **Tip #4 (always include trading costs)**: matches RESEARCH_RULES.md §0.4's execution-honesty requirement almost
  word for word ("INSIST upon getting results with slippage and commissions included").
- **Tip #8/#11 (more optimization/iterations is not better)**: a plain-language restatement of AFML's
  over-optimization/variant-budget discipline (already logged in depth) and MLAM's PBO/deflated-Sharpe
  concerns — no new technique, but a second, independent practitioner voice corroborating the same conclusion
  via personal experience rather than formal statistics. Notably stated with unusual bluntness: "if you want a
  great looking backtest use millions of iterations... if you want a strategy that works well in real time...
  testing with fewer iterations is a MUCH better approach" — a crisp, quotable restatement of the
  training-fit-vs-generalization tradeoff.
- **Tip #10 (out-of-sample testing mandatory)**: direct match with RESEARCH_RULES.md's own holdout/walk-forward
  discipline.
- **Tip #1 (test entries with a simple "exit after N bars" first, no stop)**: a specific, genuinely useful
  *research-process* suggestion — isolate an entry's own edge from exit/stop design by pairing it initially
  with the simplest possible exit, before layering in stops/targets/trailing exits that could mask or distort
  the entry's true signal. This is a concrete methodological practice this project has not explicitly adopted
  and is worth logging, independent of any specific entry idea, since it is a general Phase 5 research-design
  technique, not a strategy claim.
- **Tip #7/#14 (risk and psychology matter, not just profit)**: consonant with RESEARCH_RULES.md's risk-management
  emphasis (§0.1) in spirit, though this project's own capital/risk workflow is already far more rigorously
  specified (3%-of-equity, market-determined stop) than this chapter's general exhortation to "not neglect
  risk."

No genuinely new candidate technique in this chapter — it is calibration/reinforcement of already-adopted
principles from a different, informal source. One process technique worth logging:

### Candidate refinement — Chapter 3

- **#118**: when testing a new candidate entry signal, first pair it with the simplest possible exit (e.g.,
  a fixed-bar-count exit with no stop) to isolate the entry's own signal quality before layering in stop-
  loss/target/trailing-exit design — avoids conflating entry edge with exit-design effects during initial
  screening. Source: Ch.3, Tip #1. A research-process suggestion, not a strategy claim.

---

## Chapter 4 — Bar Size Study

**The book's first genuine empirical "study" chapter** — a large-scale, multi-market test directly relevant to
this project's own open Phase 2 bar-construction questions. Given full treatment, while maintaining the
rank-6 "unverified single-author claim" posture throughout: nothing here is validated to this project's own
standards (no purging/embargo discussion, no significance testing, no variant-budget accounting, no holdout
protocol described), but the empirical setup itself is large enough and specific enough to be a genuinely
useful data point and hypothesis source.

**Study design**: two simple, mechanical strategies — a breakout ("buy when close = highest close of last N
bars, short when lowest") and its exact mirror-image counter-trend/mean-reversion version — tested across
**40 major futures markets** (back-adjusted continuous contracts, explicitly including **@NQ** — Nasdaq-100
futures, MNQ's own full-size relative — and @ES, the S&P 500 e-mini, both directly relevant reference
instruments for this project even though MNQ itself is not separately listed), **25 bar sizes from 1 minute to
1440 minutes (daily)**, over a 15-year window (Jan 2006–Feb 2021), with three breakout lookback lengths
(10/25/40 bars). Both a no-cost and a realistic slippage-and-commission-inclusive version were run — a sound,
explicit disentangling of "what does the raw pattern do" from "what survives real trading costs," directly
consonant with RESEARCH_RULES.md's own execution-honesty discipline.

**Findings**: without costs, breakout profitability is poor below ~10-minute bars, peaks at 120-minute bars,
and plateaus (with no further improvement) from roughly 360 to 1440 minutes; the counter-trend strategy is
almost exactly a mirror image (as expected, since it is the literal opposite of the breakout rule on the same
data). **The decisive finding is what happens once realistic slippage and commissions are included**: net
profit at small bar sizes turns sharply, dramatically negative — "enormous losses" — and the breakout strategy
only becomes durably profitable at **720 minutes (12 hours) and above**, even after costs; the counter-trend/
mean-reversion version is unprofitable at essentially every bar size once costs are included, since it
inherits the breakout version's cost structure while inverting the (mostly cost-negative) raw signal. The
author's own explicit interpretation: transaction costs, not signal quality per se, are the dominant driver of
poor small-bar-size performance for this specific mechanical rule — "more trades is not always better," since
each additional trade layers on more slippage/commission drag.

**Assumptions/limitations, largely unstated by the author (rank-6 posture required)**: this is a **single,
extremely simple, "always-in" mechanical rule** (an actual close-price extremum breakout, always reversing
position, no filter, no selectivity) — the author's own "cheat codes" summary explicitly flags this ("a better
approach with small bar sizes would be to have a strategy that was much more selective about taking trades"),
which materially limits how far the "small bars are bad" conclusion should be generalized: it may be an
artifact of this specific always-in, unfiltered rule's trade frequency at small bar sizes, not a universal
statement about all small-bar-size strategies. No significance testing, no walk-forward/holdout split, no
purged CV, and no accounting for the same look-ahead risks this project's own OHLCV corpus must independently
verify (RESEARCH_RULES.md §0.3's own flagged bar-timestamp/roll-adjustment audit) are mentioned. The specific slippage/
commission assumptions used are not disclosed in this excerpt (only referenced as coming from the author's own
"Strategy Factory Club" methodology) — this project cannot verify whether they are realistic for MNQ's own
cost structure at $400 capital and must independently derive its own cost assumptions per RESEARCH_RULES.md §0.4,
not adopt this study's implicit figures.

**Relation to project objectives**: this is a **directly relevant, genuinely useful hypothesis-generation data
point** for this project's own Phase 2/3 bar-size-selection question (distinct from, but adjacent to, AFML's
own Tension #1 about bar *type* — time vs. volume/dollar bars). It suggests, as an unverified prior worth
independently testing rather than assuming: **an always-in, unfiltered mechanical breakout/reversal rule on
MNQ's own 1-minute bars is likely to be dominated by transaction-cost drag**, and if this project ever tests a
simple breakout-style mechanism, bar-size sensitivity (aggregating 1-minute bars up to coarser intervals) and
realistic MNQ-specific cost modeling should be treated as first-order design considerations, not
afterthoughts. This does **not** mean 1-minute bars are unusable for MNQ (RESEARCH_RULES.md §0.3's default remains
appropriate pending its own Phase 2 audit) — it means any *always-in, high-frequency, cost-sensitive*
mechanism specifically should expect this kind of cost drag unless made more selective, which is exactly
RESEARCH_RULES.md §0.7's own "selectivity is the real comparative advantage" principle, now given a second, concrete,
quantified illustration from an independent source.

### Open questions / research opportunities — Chapter 4

- **Q_CC4.1 (speculative)**: does a simple, always-in breakout/reversal rule on MNQ's own 1-minute bars (and
  various coarser aggregations) show the same transaction-cost-dominated pattern (poor at small bar sizes,
  improving markedly at coarser aggregations) found in this study's 40-market sample? A cheap, directly
  testable Phase 3 hypothesis, using this project's own realistic MNQ cost assumptions (RESEARCH_RULES.md §0.4), not
  the undisclosed figures used in this book.
- **Q_CC4.2**: does adding selectivity (a filter reducing trade frequency, per the author's own suggested
  remedy) restore small-bar-size profitability for a breakout-style MNQ mechanism, consistent with RESEARCH_RULES.md
  §0.7's selectivity principle? A natural follow-up test if Q_CC4.1 confirms the cost-drag pattern.

### Candidate refinement log — Chapter 4 (continuing from 118)

- **#119 (speculative)**: test whether an always-in, unfiltered breakout/reversal mechanism on MNQ shows
  transaction-cost-dominated performance degradation at small bar sizes, analogous to this study's 40-market,
  25-bar-size finding — using this project's own realistic cost assumptions, not the book's undisclosed
  figures. Source: Ch.4.

## Chapter 5 — Mean Reversion Study

A second large-scale, multi-market empirical study, structurally parallel to Ch.4: **10 distinct mean-
reversion entry techniques** (short-term 2-bar RSI; Connors RSI; Bollinger Band "stretch" — price near the
band edge; moving-average "stretch" — price far from a moving average; percent increase/decrease from N bars
ago; N-consecutive-bars-up/down; reverse breakout — buy the N-bar low, sell the N-bar high; closing-range
position within the recent high-low range; linear-regression deviation; simple reverse-momentum), each
paired with a simple, matching mean-reversion exit, tested across **40 futures markets × 5 bar sizes**, with
slippage and commissions included, over roughly 10 years. Every strategy description includes explicit
TradeStation code — logged here as implementation detail, not reproduced exhaustively, consistent with the
rank-6 posture (specific code is not the point; the tested *idea* and its *relative* result are).

**Key, explicitly and honestly stated finding**: **on average, across all 40 markets/5 bar sizes, every one
of the 10 mean-reversion strategies is a net loser** — the author states this plainly before presenting
results, and explains why this is still a useful study despite the negative average: it is "nearly impossible
for a strategy to work, on average, over 40 different markets, 5 timeframes" — so the study's value is in
**relative** ranking (which mean-reversion idea is the least bad / most promising starting point), not in
claiming any one strategy is profitable as tested. This is a methodologically honest framing, directly
consonant with RESEARCH_RULES.md's own "a failed hypothesis is a valuable research result" principle — a second
practitioner-level corroboration (after Ch.1's crowding thesis) of a principle this project already holds for
more rigorous reasons.

**Relative ranking (best to worst, across three separate metrics — total Return on Account, count of highly
profitable parameter combinations, and average net profit)**: the **moving-average "stretch"** approach
(entering when price is unusually far from its own moving average) was consistently and substantially the
best of the 10 across all three metrics; Bollinger Band "stretch," reverse breakout, N-consecutive-bars, and
Connors RSI rounded out the top 5; **linear regression deviation was consistently the worst**. Two further,
specific, well-taken findings: **(1)** adding an automatic "exit after 7 bars" (the author's own a priori
assumption that mean-reversion trades should be short-duration) *worsened* results relative to not having it
— an honest disconfirmation of the author's own stated expectation, explicitly flagged as such ("we'll see
later how that assumption turned out (spoiler alert: not good!)" — a good example of the falsification-before-
confirmation discipline this project also requires); **(2)** "quick" exits (a strategy-specific fast-exit
variant) also consistently worsened results. **(3)** Combining multiple mean-reversion techniques with an AND
condition (requiring several to agree simultaneously) improved results over any single technique alone,
while combining with OR (any one triggers) did not help — a specific, testable idea about signal-combination
logic. **(4)** By market sector, results were relatively consistent (a technique that worked in one sector
tended to also work in others) — a mild counter-data-point to Ch.4's own sector-specific caveats, though the
author does not reconcile this explicitly.

**Assumptions/limitations (rank-6 posture required)**: the author himself is unusually candid about a real
limitation — "the best entry may be partially and even primarily a result of the parameter values I used,"
i.e., the specific moving-average lengths and stretch thresholds chosen could be driving the moving-average
strategy's apparent superiority, not the underlying mechanism. No significance testing, no purged/embargoed
CV, no holdout protocol, and no accounting for the multiple-comparisons cost of screening 10 strategies × 40
markets × 5 bar sizes × several on/off switches is provided or discussed — by this project's own standards
(RESEARCH_RULES.md §0.5's variant-budget discipline), this entire study is a single large, unadjusted multiple-
comparisons exercise, and its "best" strategy ranking should be read as a comparative prior worth
independently re-testing under this project's own falsification standard, not as validated fact.

**Relation to project objectives**: the **moving-average-deviation ("stretch") mean-reversion idea** is a
genuinely specific, testable candidate mechanism for a future Phase 5 MNQ hypothesis — logged as a candidate,
at the same "untested, single-source claim" status as every other rank-6 idea. The **AND-combination-of-
signals finding** is a second, independently-arrived-at data point (given the corpus's rank-6 treatment)
worth remembering when this project eventually designs its own multi-signal combination logic, if it does. The
**self-disconfirmed 7-bar-exit assumption** is a good, concrete reminder that even a reasonable-sounding a
priori assumption about optimal holding period must be tested, not assumed — directly consonant with
RESEARCH_RULES.md §0.5's "theory before statistics, but statistics before conclusions" discipline.

### Open questions / research opportunities — Chapter 5

- **Q_CC5.1 (speculative)**: does a moving-average-deviation ("stretch") mean-reversion entry — buying when
  MNQ's price is unusually far below its own rolling moving average, selling when far above — show any
  distinguishable edge on MNQ's own 1-minute bars, net of realistic MNQ-specific costs? Requires this
  project's own full validation standard (stated mechanism, out-of-sample test, variant-budget accounting)
  before being treated as anything beyond an untested idea from a single, non-peer-reviewed source.
- **Q_CC5.2 (speculative)**: does combining multiple independent MNQ entry signals with an AND (require
  simultaneous agreement) rather than OR (any one triggers) condition improve signal quality, consistent with
  this chapter's own finding? A general signal-combination-logic question, not tied to any specific mechanism.

### Candidate refinement log — Chapter 5 (continuing from 119)

- **#120 (speculative)**: moving-average-deviation ("stretch") mean reversion as a candidate MNQ entry
  mechanism — the best-ranked of 10 tested mean-reversion ideas in this study, though still net-negative on
  average across the full 40-market/5-bar-size sample and subject to unaddressed multiple-comparisons risk.
  Source: Ch.5.
- **#121**: when combining multiple candidate entry signals for a single mechanism, prefer requiring
  simultaneous agreement (AND) over allowing any single signal to trigger (OR) — this study found AND-
  combined mean-reversion signals outperformed the OR-combined version and any single technique alone.
  Source: Ch.5.

---

## Chapter 6 — Risk Protection Techniques

A single-instrument (crude oil, 120-minute bars, 5-year window), single baseline pullback strategy used as a
testbed for four independent "risk protection" overlays: a daily loss limiter (halt trading for the rest of
the day once a threshold intraday loss is hit); a post-loss entry delay (wait N bars after a losing trade
before re-entering); a no-weekend-positions rule (flatten and stop trading before Friday close); and a
volatility "kill switch" (halt trading when the current bar's true range exceeds a multiple of recent average
true range). The author explicitly, repeatedly flags the baseline strategy itself as "for study purposes
only... not saying this is a good strategy to trade" — an appropriately hedged framing.

**The chapter's single most important, repeated methodological point** (stated independently for at least
three of the four techniques, nearly verbatim each time): **any risk-protection rule must be built into a
strategy's design *before* backtesting, never added afterward in response to seeing results** — "adding the
rule after you see initial results is basically cheating the backtest," explicitly labeled a form of
optimization/overfitting. This is a clean, specific, repeatedly-emphasized instance of pre-registration
discipline, directly consonant with RESEARCH_RULES.md's own falsification-first, hypothesis-stated-before-results
requirement (§0.5's "theory before statistics") — applied here specifically to *risk-management* rule design,
a context this project's own documentation has not previously emphasized this specific pre-registration
angle for (RESEARCH_RULES.md's existing pre-registration discipline is stated generally, not specifically flagged for
risk-overlay design as its own distinct decision point).

**A consistent, honest empirical pattern across all four techniques**: none of them reliably *improved* raw
net profit — the daily loss limiter only modestly helped within a narrow, optimization-dependent parameter
band (explicitly flagged: "this is an optimized result... likely NOT to be the best... going forward"); the
post-loss delay "almost always makes performance worse"; the no-weekend-positions rule sacrificed roughly 75%
of profit for a smaller drawdown, explicitly called "a financial loser" for this specific strategy/market; the
volatility kill switch showed a narrow, fragile improvement band (too-sensitive settings degraded performance
quickly). **The author's own consistent conclusion, repeated as the chapter's central takeaway**: these
techniques should be adopted primarily for **psychological comfort and risk-adjusted (not raw) performance
reasons**, not expected to reliably increase net profit, and any profit improvement found should be treated as
a fragile, optimization-dependent "bonus," not a robust effect. This is a valuable, non-obvious point directly
relevant to this project's own risk-management framing: **RESEARCH_RULES.md's own capital/risk workflow (§0.1: 3%-of-
equity, market-determined stop) is itself justified on capital-preservation/survival grounds, not as a
profit-enhancement mechanism** — this chapter's four independent empirical tests (however unrigorous by this
project's own standards) all point the same direction, reinforcing that risk controls and profit generation
are separate design objectives that should not be expected to move together, and a risk overlay that reduces
drawdown while leaving profit flat or slightly reduced is not a failed result.

**Assumptions/limitations**: single-instrument (crude oil only), single baseline strategy, no significance
testing, no out-of-sample split described for any of the four studies, and results explicitly acknowledged by
the author to be optimization-sensitive in at least two of the four cases. Findings should be read as
directional, illustrative priors specific to this one strategy/market combination, not general claims about
any of the four risk-overlay categories across all contexts.

**Relation to project objectives**: the **pre-registration-for-risk-rules discipline** is the chapter's most
directly transferable, general finding — logged as a candidate. The **specific four risk-overlay categories**
(daily loss limiter, post-loss delay, weekend-flattening, volatility kill switch) are themselves reasonable,
generic risk-management techniques any future MNQ mechanism could incorporate, but must be independently
tested on MNQ's own data under this project's full validation standard, not adopted because they appeared
reasonable in a single crude-oil case study. Given MNQ's own $400-capital, 3%-of-equity risk framework
(RESEARCH_RULES.md §0.1) already governs position-level risk directly, a volatility kill switch is arguably the most
conceptually relevant of the four to this project's existing framework (it's a trading-halt mechanism during
extreme conditions, distinct from but complementary to the existing stop-affordability gate), while the
weekend-flattening idea is most directly relevant if any future MNQ mechanism ever holds positions
overnight/over weekends (not yet established as a design choice this project has made either way).

### Open questions / research opportunities — Chapter 6

- **Q_CC6.1 (speculative)**: would a volatility-based trading halt (analogous to this chapter's "kill switch"
  — pausing new entries when realized bar-range volatility spikes well above its recent average) meaningfully
  change a future MNQ mechanism's risk-adjusted performance, tested under this project's own full validation
  standard rather than this chapter's single-instrument, optimization-sensitive demonstration?

### Candidate refinement log — Chapter 6 (continuing from 121)

- **#122**: any risk-management overlay rule (loss limiter, post-loss delay, session/weekend flattening,
  volatility-based halt) must be specified and pre-registered as part of a mechanism's design *before* any
  backtest is run — never added retroactively after observing backtest results, which constitutes a form of
  overfitting specific to risk-rule design, not just entry/exit-signal design. Directly extends this project's
  existing pre-registration discipline (RESEARCH_RULES.md §0.5) to a context not previously called out explicitly.
  Source: Ch.6, repeated independently for 3 of 4 techniques.
- **#123**: when evaluating any future MNQ risk-management overlay, do not expect or require raw profit
  improvement as the success criterion — risk controls and profit generation are separate objectives (directly
  reinforcing, via four independent single-instrument tests, the same conclusion Halls-Moore Ch.31 reached
  from its own HMM regime-filter test: drawdown/risk reduction, not Sharpe/profit improvement, is the
  realistic and appropriate success criterion for a risk overlay). Source: Ch.6, cross-referenced against
  Halls-Moore's own candidate/finding on regime-filter evaluation criteria (Q_HM14.2).

## Chapter 7 — Bull/Bear Regime Trading

The book's largest, most directly relevant study yet to this project's existing regime-detection work
(GARCH #87, Bayesian SV #81, HMM #94 from Halls-Moore) — a large-scale test (86,400+129,600 unique backtests
across two sub-studies) of trend/momentum-based "bull/bear" trade-direction filters and volatility/volume
filters, layered on top of 8 simple, well-known base strategies (breakout, reverse breakout, RSI, reverse
RSI, momentum, reverse momentum, moving-average crossover, reverse moving-average crossover), across the same
40-futures-market universe used in Ch.4-6 (including @NQ/@ES), 5 bar sizes, and a 10-year window
(2009-2018). Given full treatment given its direct relevance.

**A notable, well-articulated design-choice argument, stated before any results are shown**: the author
explicitly argues for testing **one base strategy plus a regime filter**, rather than building separate,
independently-optimized strategies for each regime (bull/bear/flat) — reasoning explicitly in variant-budget
terms: three separately-optimized regime-specific strategies multiply curve-fitting risk roughly threefold
relative to one strategy with 2 optimized variables. This is a specific, quotable restatement of AFML's own
multiple-testing/variant-budget discipline, arrived at independently via practitioner reasoning rather than
formal statistics — a further Convergence, and also a concrete **architectural recommendation** relevant to
this project's own eventual choice between "one MNQ mechanism + a regime-conditional filter" vs. "several
regime-specific MNQ mechanisms," should this project ever reach that design decision.

**Part 1 findings (simple bull/bear filters — moving average, momentum, "high-or-low-first," ADX, RSI)**:
tested against a no-filter baseline across all 8 base strategies. Filters #2-#5 (moving average, momentum,
high-or-low-first, ADX) **improved both average net profit and reduced maximum drawdown simultaneously**,
fairly consistently across all 8 base strategies (sometimes modestly, sometimes dramatically) — genuinely
different from Ch.6's risk-protection findings and from Halls-Moore Ch.31's HMM regime filter, both of which
improved risk/drawdown without reliably improving profit. **The RSI-based filter (#6) did essentially
nothing**, and the author traces this to a specific, verifiable root cause rather than shrugging it off: RSI
computed over a 100-200-bar lookback rarely crosses the chosen 30/70 thresholds at all, so the filter almost
never actually activates — a good, concrete illustration of checking *why* a component underperforms
(verify the mechanism actually engages) rather than just reporting the null result. Longer filter lookback
periods (200 bars) outperformed shorter ones (100-150) fairly consistently.

**Part 2 findings (adding an explicit "flat" regime, plus separate volatility/volume "VolVol" filters)**:
extending the bull/bear filter with a flat-market exclusion zone produced smaller, more filter-dependent
improvements than Part 1's basic bull/bear filters — genuinely mixed results depending on which specific
metric is examined (net profit vs. drawdown vs. average profit per trade vs. good/bad-outcome ratios), a
methodological point developed further below. A separate battery of volatility/volume ("VolVol") filters
(trade only during above/below-average ATR and/or volume) was mostly unhelpful on their own, but two specific
*combination* filters — high volatility + low volume, and low volatility + high volume (explicitly noted by
the author as "exact opposites," both working) — improved results when combined with the bull/bear filter.

**The chapter's most methodologically valuable moment**: the author explicitly raises, and then investigates,
exactly the skeptical question this project would want asked: *"how do you know that this is not just due to
filtering... maybe the filters are just getting rid of a lot of trades – good and bad – and not necessarily
just the bad ones?"* The response is a genuine, multi-metric robustness check — comparing net profit, max
drawdown, average profit *per trade* (specifically chosen to distinguish "filtering removes bad trades" from
"filtering just removes trades"), and the ratio of highly-profitable to highly-unprofitable parameter
combinations. **The outcome is genuinely mixed and honestly reported as such**: different metrics favor
different filters (Filter #2 wins on raw trade-count-adjusted profitability; Filter #7 wins on eliminating bad
outcomes; Filter #5 wins on average-profit-per-trade), and the author's own explicit conclusion is **"the
filter to choose really depends on what is most important to you"** — no single filter is declared
universally best. This is a good-faith, non-oversold conclusion, and the underlying methodological caution
(a small number of trades after aggressive filtering is unreliable — explicitly flagged twice: "watch out for
that — a small number of trades — when doing any testing... statistically inclined traders would likely
cringe when the number of trades goes below 50 or so") is a **third independent source** (after AFML Ch.4's
effective-sample-size machinery and Halls-Moore Ch.31's candidate #112) converging on the same underlying
concern: aggressive trade-filtering can manufacture an attractive-looking backtest metric while quietly
destroying the statistical reliability of the result by shrinking the effective sample size. This strengthens,
rather than merely repeats, an already-logged principle — now corroborated by three structurally independent
sources using three different techniques (formal concurrency mathematics, a rigorous single-instrument HMM
test, and informal practitioner heuristics).

**A genuine refinement to this project's regime-filter evaluation criteria (Q_HM14.2)**: unlike Ch.6's risk-
overlays and Halls-Moore's HMM filter (both of which reduced drawdown without reliably improving profit), this
chapter's **directional trend-alignment filters improved both profit and drawdown together**, fairly
consistently. The likely explanation, worth stating explicitly since the book itself doesn't fully articulate
it: a trend/direction filter (only take longs in an established uptrend, shorts in a downtrend) removes
counter-trend trades that are *structurally* likely to be wrong, not merely *risky* — a different mechanism
than a volatility- or loss-triggered risk overlay, which reduces exposure during dangerous periods without
necessarily improving the average quality of the trades that remain. **This is a useful refinement, not a
contradiction, of the emerging cross-book pattern**: regime/filter mechanisms should be evaluated according to
what kind of filter they structurally are (directional-alignment filters may plausibly improve both profit and
risk; volatility/loss-triggered risk overlays should be expected to help risk more than profit) rather than
assuming all "regime-aware" mechanisms will show the same benefit profile.

**Assumptions/limitations**: no significance testing, no purged/embargoed CV, no holdout/walk-forward
protocol, and substantial unaddressed multiple-comparisons exposure (86,400 + 129,600 = over 200,000 unique
backtest combinations screened) — by this project's own standards this is an extensive, informal data-mining
exercise, not a validated finding. The author's own repeated small-trade-count caution partially mitigates
this by self-flagging the most extreme cases, but does not substitute for a formal variant-budget/deflated-
Sharpe treatment. All findings here remain rank-6 hypotheses to independently test, not evidence.

**Relation to project objectives**: directly relevant to this project's own regime-detection research
question (Q_HM14.2 and the three named candidates GARCH/Bayesian-SV/HMM) — this chapter suggests a **fourth,
simpler class of candidate** worth considering alongside the more sophisticated statistical models: a plain
trend/momentum-direction filter (e.g., current close vs. close N bars ago, or vs. a long moving average) as a
trade-direction gate, distinct in kind from all three existing candidates (which estimate volatility or
discrete regime state, not trade direction specifically). This is a genuinely new angle for the project's own
regime/filter research menu, not a duplicate of GARCH/Bayesian-SV/HMM.

### Open questions / research opportunities — Chapter 7

- **Q_CC7.1 (speculative)**: does a simple, long-lookback (100-200 bar equivalent, rescaled for MNQ's own bar
  frequency) trend/momentum-direction filter — only taking long entries when MNQ is in an established uptrend,
  shorts in a downtrend — improve both net profit and drawdown for a future candidate MNQ mechanism, as this
  chapter's cross-strategy result suggests it might? A fourth, simpler regime/filter candidate distinct from
  GARCH/Bayesian-SV/HMM, worth adding to this project's own regime-research menu.
- **Q_CC7.2**: when this project eventually validates any trade-filtering mechanism (regime filter or
  otherwise) on MNQ, always check average profit *per trade* alongside aggregate net profit and drawdown, to
  distinguish "the filter removes specifically bad trades" from "the filter just removes trades" — directly
  actionable per this chapter's own demonstrated multi-metric-robustness-check methodology.

### Candidate refinement log — Chapter 7 (continuing from 123)

- **#124**: when this project faces a choice between building one base MNQ mechanism plus a regime-conditional
  filter, versus multiple fully-separate regime-specific mechanisms, prefer the former — multiplying the
  number of independently-optimized strategies multiplies curve-fitting/variant-budget exposure roughly in
  proportion to the count, a specific architectural argument (not just a general overfitting caution). Source:
  Ch.7's own stated design rationale, consonant with AFML's variant-budget discipline.
- **#125 (speculative)**: a simple trend/momentum-direction trade-gate (long-only in established uptrends,
  short-only in downtrends, via a long-lookback moving-average or momentum comparison) as a fourth,
  structurally distinct candidate for this project's own future Phase 6 regime/filter research, alongside
  GARCH/Bayesian-SV/HMM — this chapter's own finding (profit AND drawdown both improved, unlike the volatility/
  loss-triggered overlays tested elsewhere) suggests directional filters may have a different, potentially more
  favorable benefit profile than risk-avoidance overlays. Source: Ch.7 Part 1.
- **#126**: when validating any future MNQ trade-filtering mechanism, report average profit *per trade*
  alongside aggregate net profit/drawdown, specifically to distinguish "removes bad trades" from "just removes
  trades" — directly reinforces, via a third independent source (after AFML Ch.4 and Halls-Moore Ch.31's
  candidate #112), the general principle that aggressive filtering can manufacture attractive aggregate metrics
  while destroying effective sample size. Source: Ch.7's own explicit multi-metric sensitivity analysis.

## Chapter 8 — Exit Testing (Which Exit Is Best?)

The book's single largest study (567,000 unique backtests: 40 markets × 5 bar sizes × 5 entries × 3 entry
lengths × 15 exits × 9 exit-parameter settings, 2010-2020, realistic costs included) and its most decisive,
surprising finding. Given full treatment, including an important scope caveat for this project specifically.

**Design**: 15 exit types spanning three complexity tiers — **Simple** (stop-and-reverse/always-in-market;
time-based; dollar stop; dollar target; dollar stop+target; ATR stop; ATR target; ATR stop+target),
**Intermediate** (trailing stop; breakeven stop), and **Complicated** (parabolic; chandelier; "yo-yo"; channel
exit; moving-average exit) — each tested against 5 common entry types (momentum, breakout, moving-average
cross, Bollinger Band, volatility breakout). Every exit configuration includes stop-and-reverse "baked in" by
construction (a TradeStation `buy`/`sellshort` command inherently closes any opposing position), so the
"complicated" exits are tested as *additional* overlays on top of the always-in-the-market baseline, not as
independent alternatives to it.

**The central, repeated, increasingly emphatic finding**: **plain Stop & Reverse — always being in the
market, immediately reversing position on the next opposite signal, with no separate stop-loss, profit
target, trailing stop, or any other exit logic at all — outperformed every one of the other 14 exit types,
consistently, across every market sector, every bar size, and every entry type tested.** This holds across
three separate rounds of comparison (simple exits; intermediate/complicated exits; two "entries-as-exits"
technical-indicator exits inspired by an idea from one of the author's own trader workshops). The author's own
reaction is genuinely surprised, not triumphant: **"this has been an interesting study so far, but also a bit
depressing. I thought for sure something — anything! — would beat the simple Stop & Reverse Exit. Yet nothing
has!"** — an honest, non-cherry-picked report of a result the author did not expect or particularly want,
consistent with this book's recurring pattern of reporting disconfirming/surprising results plainly. Breakeven
stops were the closest competitor ("almost as good as Stop & Reverse," with smaller thresholds performing
better), while dollar-based stops beat ATR-based stops in this particular study (explicitly flagged by the
author as *inconsistent* with a different, earlier study he ran, where ATR beat dollar exits — an honest
acknowledgment that his own findings are not perfectly stable across different studies/strategies, not
presented as absolute truth). Profit-target-only exits beat stop-only exits; combining a stop with a target
was consistently the *worst* of the three dollar/ATR combinations. The two "entries-as-exits" technical
indicator exits (channel exit, moving-average exit) — inspired by an informal finding from an advanced-trader
workshop the author hosted — performed poorly, well below Stop & Reverse.

**A critical scope caveat this project must apply, not present in the book's own text**: "Stop & Reverse" as
tested here means **no stop-loss at all** — an always-in-the-market design where the only way to exit a losing
position is the next opposite signal, which could in principle be arbitrarily far away in time and price. This
is **structurally incompatible with RESEARCH_RULES.md §0.1's non-negotiable capital/risk workflow**, which requires
every trade to have a market-structure-determined stop-loss *before* entry, used to compute a bounded
risk_$ figure and gate position sizing at 3% of current equity — a framework with no stop-loss at all cannot
compute this bounded per-trade risk figure, and is therefore **not a candidate mechanism this project can
adopt as literally tested**, regardless of its backtested performance in this study. This is not a flaw in
the finding itself (it is presented honestly, for markets/entries/bar-sizes different from MNQ, without
RESEARCH_RULES.md's specific $400/3%-of-equity constraint in view), but a **direct, important scope mismatch** worth
stating explicitly so this finding is not misapplied. The more transferable, genuinely useful lesson — separable
from the specific "no stop-loss" implementation — is the **simplicity finding**: added exit complexity
(trailing stops, parabolic/chandelier/yo-yo stops, technical-indicator-based exits) consistently
underperformed simpler alternatives in this large-scale test, and even simple stop/target combinations
underperformed a single-purpose exit alone. This general "simpler exits tend to outperform complex ones, more
exit parameters increase curve-fitting risk without proportional benefit" lesson is fully compatible with
RESEARCH_RULES.md's own simplicity-first discipline (§0.13) and *can* be applied within this project's mandatory
stop-loss framework (e.g., preferring a single, simple, market-structure-derived stop over a complex multi-
component trailing/parabolic exit scheme, once a stop-loss is present by requirement).

**Assumptions/limitations**: no significance testing, no purged/embargoed CV, no holdout/walk-forward
protocol, and massive unaddressed multiple-comparisons exposure (567,000 backtests) — by this project's own
standards this is an extensive, unadjusted data-mining exercise. The author's own honest acknowledgment that a
different prior study reached a different conclusion on dollar-vs-ATR stops is a useful, self-supplied
reminder that these specific rankings are not stable, universal facts even by the author's own track record.

**Relation to project objectives**: the specific "no-stop, stop-and-reverse" finding is **not adoptable** for
this project given RESEARCH_RULES.md §0.1's mandatory stop-loss requirement — logged with this caveat explicit, not
as a candidate mechanism. The **general simplicity-in-exit-design finding** is a genuine, if still-unvalidated,
reinforcement of RESEARCH_RULES.md §0.13, and the **specific ranking of exit *types* that remain viable within a
mandatory-stop framework** (breakeven stops performed second-best and are stop-loss-compatible; dollar/ATR
single-purpose stops beat stop+target combinations; trailing/parabolic/chandelier/technical-indicator exits
underperformed) is a useful, testable prior for this project's own future Phase 5/7 exit-design research —
once a market-structure-determined stop is already in place (as RESEARCH_RULES.md requires), this study suggests
keeping any *additional* exit logic on top of that stop as simple as possible, rather than adding trailing/
parabolic/technical-indicator complexity, is the better default hypothesis to start from.

### Open questions / research opportunities — Chapter 8

- **Q_CC8.1 (speculative)**: within RESEARCH_RULES.md's mandatory market-structure-determined-stop framework (§0.1),
  does adding exit complexity beyond a single stop (trailing stops, breakeven stops, technical-indicator-based
  exits) improve or degrade a future candidate MNQ mechanism's performance, consistent with this chapter's
  general "simpler is better" finding? A directly testable Phase 7 question, once any specific MNQ mechanism
  and its required stop-loss are defined.
- **Q_CC8.2**: is a breakeven stop (move stop to entry price once a threshold profit is reached) — the
  closest performer to "no exit" in this study and fully compatible with a mandatory-stop framework — worth
  including as a standard candidate exit-enhancement for any future MNQ mechanism?

### Candidate refinement log — Chapter 8 (continuing from 126)

- **#127 (general lesson, not directly adoptable as tested)**: this study's central finding — that added
  exit complexity (trailing/parabolic/chandelier/technical-indicator exits, and even simple stop+target
  combinations) consistently underperformed simpler alternatives across 567,000 backtests — reinforces
  RESEARCH_RULES.md §0.13's simplicity-first discipline specifically for exit design. **The literal "no stop-loss"
  finding itself is NOT adoptable**, since it is structurally incompatible with RESEARCH_RULES.md §0.1's mandatory
  bounded-risk-per-trade requirement — logged with this explicit caveat to prevent misapplication. Source:
  Ch.8.
- **#128 (speculative)**: breakeven stops as a candidate exit-enhancement for a future MNQ mechanism —
  the best-performing exit *compatible* with a mandatory stop-loss framework in this study (second only to
  the non-adoptable no-stop baseline). Source: Ch.8 Part 3.

## Chapter 9 — Reward To Risk Study

A focused, single-question study directly relevant to RESEARCH_RULES.md §0.1's own risk-architecture (unlike Ch.8's
central finding, this chapter's design **assumes both a stop-loss and a profit target are present** — fully
compatible with, not contradicting, this project's mandatory bounded-risk framework). Given full treatment.

**Motivation and methodology — a genuinely useful, reusable research technique**: the author sets out to test
a popular trading-forum claim (a "3:1 reward-to-risk ratio is optimal") against real market data, having
noticed the original claim was based on simulated, not real, data. The test design is a **random-entry study**:
flip a coin to decide whether to trade on a given day, flip again to decide direction (long/short), then apply
a stop-loss and profit target both sized as multiples of the 15-period Average True Range. This is a
well-known, legitimate technique (the author doesn't claim to have invented it) for **isolating the
statistical properties of an exit/money-management scheme from any entry signal's own skill** — since entries
are literally random, any measured edge or optimal parameter combination can only be attributed to the
exit/stop/target structure itself, not to entry quality. This is a directly reusable Phase 5/7 research
technique for this project: before crediting a candidate MNQ entry signal's backtested performance to the
signal itself, a random-entry control using the same exit/stop/target structure would reveal how much of the
apparent edge (if any) is actually attributable to the exit design rather than the entry. Logged as a
candidate methodology.

**Rigor note, genuinely above this book's own typical standard**: the author explicitly runs and reports a
**sanity check** before trusting the main results — confirming that, absent trading costs, the random-entry
win rate at each tested reward:risk ratio matches the value implied by pure chance (e.g., a 3:1 reward:risk
ratio should show a ~25% win rate under random entry with no edge, which the data confirmed). This is a good,
concrete instance of verifying a testing pipeline's basic correctness before drawing substantive conclusions
from it — a general research-hygiene practice worth noting, consonant with this project's own emphasis on
verifying methodology before trusting results.

**Central finding — no universal optimal reward:risk ratio, contradicting popular trading wisdom**: tested
across 7 futures markets spanning distinct sectors (ES/S&P mini, GC/gold, TY/10-year notes, CT/cotton,
EC/euro, S/soybeans, CL/crude oil), 10 years of daily data (2011-2021), ~980,000 random backtests per market
(~6.86 million total): **5 of 7 markets showed the best reward:risk ratio was well under 1.0** (a *small*
profit target relative to a *large* stop loss — the opposite of the popular "let profits run, cut losses
short" 3:1-or-better convention), while **2 markets (soybeans, crude oil) showed the opposite pattern**, best
around 3-4:1. The author's own conclusion is exactly the instrument-specific, no-universal-rule position this
project already holds for independent reasons: **"there is no universal optimum Reward to Risk ratio"** — a
further practitioner-level Convergence with RESEARCH_RULES.md's own evidence-first, nothing-assumed-to-transfer
philosophy (already established via multiple prior sources: Ch.3's Tip #2, AFML's own instrument-specific
caution, etc.) — now with a concrete, large-sample empirical demonstration behind it, even if from a single,
unverified source.

**A specific result requiring explicit, independent skepticism (the book's own framing is appropriately
cautious, but this project must apply its own additional scrutiny)**: for ES specifically, the best-performing
combination (2.0 ATR profit target, 7.0 ATR stop loss) showed an **89.4% chance of the random-entry strategy
ending the 10-year test with any net profit at all**. The author explicitly frames this as "food for thought,"
not a recommendation, and does not claim it constitutes a real edge. **This project's own additional caution,
not stated in the book**: a wide-stop/small-target combination on an index future during a historically
strong, sustained bull market (2011-2021 for the S&P 500) is very likely to show a high "chance of ending
profitable" simply because the underlying instrument had persistent favorable drift over that specific window
— this is a classic instance of the kind of regime-specific, historically-contingent result RESEARCH_RULES.md's own
regime-by-regime reporting requirement (§0.8) and staleness-gate discipline (§0.7) exist to catch, not evidence
of an exploitable statistical edge from randomness itself. If this project ever runs an analogous random-entry
study on MNQ, the same caution applies with particular force given MNQ's own short, single-regime-dominated
history within the owned 2020-2025 corpus (a period that itself contains a strong post-2022 recovery/uptrend) —
any "high win-rate from wide-stop/small-target" result must be checked against multiple, distinct regimes
before being taken as anything beyond a drift artifact.

**Assumptions/limitations**: daily bars only (the author explicitly flags that other bar sizes might show
different results, an honest, appropriately-scoped caveat); no significance testing beyond the sanity check;
substantial unaddressed multiple-comparisons exposure (14×14 PT/SL combinations × 5,000 iterations × 7
markets); results are for 7 non-MNQ markets over one specific 10-year window.

**Relation to project objectives**: the **random-entry control technique** is the chapter's most valuable,
directly reusable contribution — logged as a candidate Phase 5/7 methodology. The **instrument-specific
reward:risk finding** reinforces (does not newly establish) this project's existing evidence-first,
per-instrument-testing philosophy, and is a useful reminder that *if* this project ever needs to choose a
profit-target sizing relative to its market-structure-determined stop (RESEARCH_RULES.md §0.1), that choice should be
independently tested on MNQ specifically, never assumed from a market convention or from this book's other-
market results. The high-win-rate ES finding is logged with an explicit regime/drift-artifact caution attached,
not as a standalone candidate.

### Open questions / research opportunities — Chapter 9

- **Q_CC9.1 (methodology, not a strategy)**: for any future candidate MNQ entry mechanism reaching Phase 5+
  testing, run a random-entry control using the same exit/stop/target structure, to isolate how much of the
  candidate's apparent edge (if any) is attributable to the exit design itself rather than the entry signal.
- **Q_CC9.2 (speculative, regime-caution-flagged)**: does a wide-stop/small-target combination show an
  elevated "probability of ending profitable" on MNQ within this project's own 2020-2025 corpus, and if so, is
  this attributable to genuine structure or simply to the corpus's own net directional drift over that window?
  Must be checked regime-by-regime (RESEARCH_RULES.md §0.8), not accepted as a standalone finding even if replicated.

### Candidate refinement log — Chapter 9 (continuing from 128)

- **#129**: adopt the random-entry-plus-fixed-exit-structure technique as a standard Phase 5/7 control: before
  attributing a candidate MNQ mechanism's backtested performance to its entry signal, test the same exit/stop/
  target structure with randomized entries to isolate the exit design's own contribution. Source: Ch.9's own
  study methodology (a reusable technique, not the study's specific numerical results).
- **#130**: no universal reward:risk ratio should be assumed for any future MNQ mechanism's profit-target
  sizing (relative to its market-structure-determined stop) — must be independently tested on MNQ, per this
  chapter's own 7-market finding that the optimal ratio varied from well under 1:1 to roughly 4:1 depending on
  instrument. Source: Ch.9, reinforcing this project's existing evidence-first, no-assumed-transfer philosophy.

## Chapter 10 — Profitable Closes Study (Exiting After Profitable/Unprofitable Bars)

The book's final chapter, a direct methodological extension of Ch.9 (same random-entry-plus-fixed-exit-
structure technique, same 7 markets, same 2011-2021 daily-bar window, ~3.5 million backtests) applied to a
different exit family: exiting after N profitable closes or M unprofitable closes (a concept attributed to
trader Larry Williams, whose original simpler version exited after just one profitable close). Given concise
treatment, since its main methodological contribution (the random-entry control) is already logged from Ch.9
and this chapter mainly reinforces, rather than adds to, that finding.

**Core finding — a second confirmation of "no universal answer," and a mostly negative overall result**: like
Ch.9, results varied sharply by market with no consistent optimal N-profitable/N-loss combination — most
markets favored a *small* number of profitable closes before exiting relative to a *large* number of losing
closes tolerated (i.e., cut winners short, let losers run — the opposite of common wisdom), while gold,
soybeans, and especially crude oil favored the reverse (let winners run, cut losers short). **Except for crude
oil, this exit family was not profitable at all under random entry** — a more decisively negative overall
result than Ch.9's ATR-stop/target study, honestly reported as such ("except for CL, this strategy is not
profitable with random entries"). The one standout: crude oil showed a 72.5% chance of ending profitable with
the "let winners run" configuration (NProf=10, NLoss=1) — flagged by the author himself with appropriate
restraint ("let winners run and cut losses short seems to work best for Crude Oil, but not other markets"),
consistent with — not an escalation of — Ch.9's own already-logged regime/instrument-specificity caution
(Q_CC9.2 applies equally here: any single-instrument high-win-rate result over one historical window requires
regime-by-regime scrutiny before being trusted, per RESEARCH_RULES.md §0.8).

**Assumptions/limitations**: identical to Ch.9 (daily bars only, one 10-year window, substantial unaddressed
multiple-comparisons exposure, no significance testing). The author's own honest caveat that he did not test
the "N profitable closes" exit in isolation (Larry Williams' original, simpler version) — only in combination
with a loss-based exit — is a fair, self-aware limitation of this specific study's scope.

**Relation to project objectives**: no new methodology beyond Ch.9's random-entry-control technique (already
logged as candidate #129) — this chapter is best read as a second, independent application of that same
technique to a different exit family, reinforcing rather than adding to the "no universal exit-parameter
ratio, must test per-instrument" conclusion (candidate #130). No new candidates logged; this chapter's value
is corroborative, not novel.

### Candidate refinement — Chapter 10

No new candidates. This chapter reinforces candidates #129-130 already logged from Chapter 9 via a second,
independent application of the same random-entry-control methodology to a different exit family.

---

## Full-Book Synthesis — *Algo Trading Cheat Codes* (Kevin J. Davey)

All 10 chapters read and documented. This is the shortest and most narrowly-scoped book in the corpus so far
(186 pages vs. 393-517 for the first three), and the first read entirely under RESEARCH_RULES.md §0.12's **rank-6
"hypothesis generator only, never an authority"** posture — every finding here is a single, non-peer-reviewed
practitioner's own research, never evidence, regardless of the scale of the underlying backtests (several
chapters ran hundreds of thousands to millions of backtests, which speaks to computational scale, not
statistical rigor — no chapter in this book applies purged/embargoed CV, significance testing, or a formal
variant-budget/deflated-Sharpe treatment to any of its findings).

**Overall shape**: General Tips (Ch.1-3, mostly practitioner opinion, several direct Convergences with
already-adopted principles) → Improving Entries (Ch.4-5, the book's first genuine empirical studies) →
Improving Existing Strategies (Ch.6-7, risk overlays and regime filters) → Improving Exits (Ch.8-10, the
book's largest and most decisive studies). Contrary to the initial expectation that a short, retail-oriented
book would contribute mostly low-value material, **this book delivered a higher density of directly
actionable, well-specified candidate ideas than any single part of Halls-Moore** (excepting Halls-Moore's own
Part III/certain Part V chapters) — likely because its entire content is built from large-scale, real-market
empirical studies rather than textbook exposition, even though those studies fall well short of this project's
own validation standard.

**The book's single most important methodological lesson, distinct from any specific finding**: a decisive
demonstration, via Chapter 8's central result, of why **scope-verification against this project's own
non-negotiable constraints must be applied proactively, not just when a source's content is obviously
multi-instrument or otherwise out-of-scope** (as with Halls-Moore's cointegration/portfolio chapters). Chapter
8's headline finding (a no-stop-loss "stop and reverse" approach beat every tested alternative) is
**structurally incompatible with RESEARCH_RULES.md §0.1's mandatory bounded-risk-per-trade requirement** — a scope
mismatch the book itself has no reason to flag, since it isn't writing for this project's specific capital/
risk architecture. This is the first time in Phase 1 that a source's single most emphatic, best-evidenced
finding required this kind of explicit disqualification rather than mere skepticism — a valuable, concrete
demonstration of why every finding, however well-supported within its own source, must be checked against this
project's own binding constraints before being treated as a candidate.

**What this book validates in RESEARCH_RULES.md**: extensive, multi-chapter reinforcement of already-established
principles, arrived at independently via practitioner experience: the staleness/crowding thesis (Ch.1), the
overfitting/variant-budget discipline (Ch.1, Ch.3's Tips #8/#11, Ch.7's specific architecture argument),
out-of-sample testing (Ch.3 Tip #10), instrument-specific/no-universal-rule findings (Ch.3 Tip #2, Ch.9, Ch.10),
and — independently confirmed via Ch.6's risk-overlay tests and Ch.7's regime-filter tests — a genuine,
if nuanced, corroboration of Halls-Moore's own regime-filter evaluation-criteria finding (risk overlays reduce
drawdown more reliably than they improve profit; directional filters can improve both).

**What this book adds genuinely new**: the pre-registration-for-risk-rules discipline (Ch.6, extending an
existing principle into a previously-unaddressed context); a specific variant-budget architecture argument for
regime-filter design (Ch.7); a third independent corroboration of the trade-filtering/effective-sample-size
caution (Ch.7); the random-entry-control methodology (Ch.9), the single most directly reusable *technique*
this book contributes, applicable to any future MNQ mechanism's Phase 5+ validation regardless of this book's
own lack of rigor in applying it; and several specific, testable (though entirely unvalidated) candidate
mechanisms — moving-average-deviation mean reversion (Ch.5), a trend/momentum-direction trade gate (Ch.7),
breakeven stops (Ch.8) — logged at appropriately low confidence.

**What required disqualification or heavy caveating**: Chapter 8's no-stop-loss finding (structurally
incompatible with RESEARCH_RULES.md §0.1, logged with an explicit non-adoptability caveat); several high-win-rate
single-instrument results (Ch.9's ES finding, Ch.10's crude oil finding) flagged with regime/drift-artifact
cautions not present in the book's own text.

**Net candidate count**: this book contributed candidates **#116 through #130** (15 items) to the cumulative
log, bringing the corpus-wide total to **130** (AFML #1-62, MLAM #63-78, Halls-Moore #79-115, Cheat Codes
#116-130). Consistent with the discipline maintained across all four books read so far, **none have been
applied to RESEARCH_RULES.md** — per the owner's standing instruction, evaluated once, cumulatively, at the end of
Phase 1.

**Assessment of this book's place in RESEARCH_RULES.md's source hierarchy (§0.12)**: confirmed as an appropriate rank-6
placement — every specific claim, however large the underlying study, remains an unverified single-source
hypothesis. The book's genuine strength is as a **hypothesis and methodology generator** (the random-entry-
control technique, the specific candidate mechanisms, the architecture arguments) rather than as evidence of
anything — exactly the role RESEARCH_RULES.md's hierarchy assigns it, and a role it filled more productively than
initially expected given its short length and retail framing.

**Recommended next step**: Phase 1 continues with the fifth and final book, *Entry and Exit: Confessions of a
Champion Trader* (Kevin Dave) — the second and last rank-6 book, per the approved reading order. After that
book, Phase 1's comprehensive end-of-corpus synthesis (integrating all five books' 130+ candidate refinements
and recommending evidence-supported RESEARCH_RULES.md improvements) becomes the final Phase 1 deliverable before
Phase 2 (corpus audit) begins.
