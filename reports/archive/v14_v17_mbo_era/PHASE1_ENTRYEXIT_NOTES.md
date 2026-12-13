# Phase 1 — Detailed Reading Notes: *Entry and Exit: Confessions of a Champion Trader* (Kevin J. Davey)

Living document. Per RESEARCH_RULES.md §2/§0.12: read cover to cover, never skim.

**This is the fifth and final book in the approved reading order** (AFML → MLAM → Halls-Moore → Algo Trading
Cheat Codes → **Entry and Exit**) and the second of two books at **rank 6** of RESEARCH_RULES.md's source-authority
hierarchy: hypothesis generator only, never an authority. Same author as *Algo Trading Cheat Codes*
(Kevin Davey), same rank-6 posture applies in full: every idea, however specific, is a candidate to test, not
evidence, and earns no credibility from appearing in print.

**Book profile**: 214 pages, structured entirely differently from Davey's other book — not large-scale
empirical multi-market studies, but a **catalog of 41 individual entries + 11 individual exits + 2 bonus
entries (54 total short "recipes")**, each typically 2-4 pages: a short "General Concept" rationale, TradeStation
Easy Language code, an English-language restatement, and occasionally a sample equity curve. The author's own
explicit framing: these are raw ingredients ("bait and equipment"), not complete, ready-to-trade strategies —
he explicitly refuses to hand over complete parameter sets/markets/timeframes, both for realistic business
reasons (a genuinely complete edge is not given away in a book) and because published complete strategies
degrade after publication (a direct, independent restatement of the staleness gate already logged repeatedly
in this corpus). The author also states a clear preference for **mechanism-transparent entries over blind
machine-learning pattern-mining** ("I favor entries and exits that I can reasonably explain and understand" —
explicitly contrasted with an ML-found pattern like "close 13 bars ago > close 47 bars ago" with no stated
rationale) — a direct, independent practitioner-level convergence with RESEARCH_RULES.md §0.6's "name the loser"
mechanism-first discipline, worth noting as a recurring theme likely to run through the whole book.

**Given the book's sheer volume (54 short ideas) and rank-6 status, notes for this book are deliberately more
catalog-style and concise than the deep multi-paragraph treatment given to AFML/MLAM/Halls-Moore chapters** —
proportionate to the fact that this material is explicitly meant to be skimmed for candidate ideas and
independently tested, not deeply analyzed for methodological rigor (there mostly isn't any methodology here to
assess beyond the entry/exit rule itself — no backtests, no performance statistics beyond an occasional
illustrative equity curve, no claims of statistical significance). Each entry/exit is logged with: the core
mechanism, the stated rationale (if any — RESEARCH_RULES.md §0.6 relevance), any explicit market/context the author
mentions, and whether it's genuinely novel to this project's own corpus or a restatement of an already-seen
idea. Candidates are logged in batches, not one per idea, except where an entry is unusually distinctive or
raises its own scope/methodology point.

**Extraction note**: PDF extracted via `pypdf` (`python`, not `python3`), 214 pages → scratchpad
`entry_exit_full.txt`.

---

## Front Matter — Introduction, "What This Book Is Not," Structure, Suggested Plan of Attack

Beyond the mechanism-transparency point already noted above, several explicit author statements are worth
recording as Convergences with already-established principles, arrived at independently:
- **"Touch them lightly"** — don't over-test any single entry/exit until it finally shows good results, which
  the author explicitly names "testing success by torture," warning it produces "a curve-fit, over-optimized
  piece of garbage." A vivid, independent restatement of the overfitting/variant-budget discipline already
  logged extensively from AFML and reinforced repeatedly throughout *Cheat Codes*.
- **Explicit reversal-testing suggestion**: test each entry both as given and with buy/sell signals reversed,
  "effectively doubling the number of entries to test" — a practical technique, not a new methodological
  principle, but worth noting as a cheap way to extract more candidate hypotheses from a fixed rule set.
- **An explicit, complete strategy-component checklist** before testing anything: long entry, short entry,
  long exit, short exit, position sizing, "extras" — consonant with, though less specific than, this project's
  own already-detailed capital/risk workflow (RESEARCH_RULES.md §0.1).
- **"Document what you are doing"** — a plain restatement of this project's own research-logging discipline.

No candidates logged from front matter (process guidance only, already fully covered by existing RESEARCH_RULES.md
discipline). Proceeding to the entry catalog.

## Entries #1-7

Each logged concisely: mechanism, stated rationale, author's noted market (if any), novelty assessment.

- **#1 "Go With The Flow"**: reverse position on next-bar 1-bar-momentum direction; additionally, force a
  reversal immediately if the current position shows any open loss at bar close (a very tight, "cut losses
  short" rule — no fixed stop distance, just "any loss closes the bar as a signal to flip"). Rationale: combines
  "trade with momentum" and "cut losses short" folk wisdom. Author's noted market: metals. Structurally similar
  to Halls-Moore/Cheat-Codes' own already-logged simple-momentum and stop-and-reverse entries — not novel in
  kind, though the "any open loss reverses immediately" rule is a distinctively aggressive, untested variant.
- **#2 "Everyone Loves Friday"**: enter long (only) once per week, at Friday's close, if that close is the
  highest of the last N bars (daily bars only) — explicitly does NOT hold over the weekend (enters Monday's
  open). Rationale: none stated beyond "worked best on Friday" via testing. A day-of-week seasonality idea,
  genuinely different in kind from anything else in the corpus so far (no prior source tested calendar/day-of-
  week effects). Author's noted market: energies.
- **#3 "Books Can Be Great"**: a modified moving-average-crossover entry adapted from Tushar Chande's book
  *Beyond Technical Analysis* (explicit source credit, a rare instance of citation in this corpus's rank-6
  material) — enter when the short MA crosses below the long MA AND price is also below the short MA (a
  double-confirmation variant of plain MA crossover). Author's noted market: stocks/stock indices. Directly
  relevant to this project as a stock-index-tested idea, though the underlying MA-crossover family is already
  well-represented in the corpus (Halls-Moore Ch.10, Cheat Codes Ch.7).
- **#4 "Breakout With A Twist"**: a standard N-bar high/low breakout, but ONLY taken when the 15-period ADX is
  *below* 20 (i.e., during a *non-trending* period) — explicitly counter-intuitive, justified by the author's
  own stated hypothesis that breakouts emerging from flat/low-ADX periods are more likely to produce large
  trends (citing an unsourced "70-80% of breakouts fail" statistic). This is a genuinely distinctive,
  falsifiable mechanism (breakout timing conditioned on *low*, not high, trend strength) not seen elsewhere in
  the corpus. Author's noted market: metals.
- **#5 "Average True Range Based Breakout"**: similar to #4 but without the ADX filter — the breakout
  threshold itself is sized as a multiple of ATR rather than a fixed N-bar high/low, so the breakout must be
  "large enough" relative to recent volatility to trigger. Author's noted market: grains/ags. A volatility-
  normalized breakout — a reasonable, generic refinement of the breakout family already well-represented in
  the corpus, not novel in kind.
- **#6 "Percent Ranker"**: a mean-reversion entry — short when price is below the 25th percentile of the last
  N closes, long when above the 75th percentile (i.e., fade extremes) — restricted to a *moderate*-ADX window
  (14-bar ADX between 20 and 30, excluding both very flat and very trending conditions). The author is
  explicit and honest that this contradicts a purely momentum-following view ("low prices lead to lower
  prices, high prices lead to higher prices... seems to hold up quite often") — i.e., a mean-reversion entry
  justified by a momentum-style rationale for its *filter* condition, an internally interesting (if
  unexplained) combination.
- **#7 "Intraday Breakout"**: a high/low breakout restricted to a specific, narrow intraday time window (e.g.,
  10:30-11:30 AM Eastern for energies, 9:45-10:45 AM for stocks) plus an ADX trend filter. Rationale: certain
  intraday windows are more "meaningful" for breakout signals than others — no mechanism given for *why* those
  specific windows, beyond the author's own testing experience. Directly relevant to this project's own
  1-minute-bar MNQ data (an intraday, time-of-day-conditional signal), though the specific time windows given
  are for other markets and would need independent testing for MNQ/equity-index futures specifically.

### Candidate refinement log — Entries #1-7 (continuing the cumulative count from Cheat Codes' 130)

- **#131 (speculative)**: day-of-week seasonality (Entry #2) as a genuinely new candidate idea-type for this
  project — not yet considered anywhere in the corpus. Whether MNQ shows any day-of-week effect (e.g.,
  Friday-close-relative-to-recent-range predicting Monday's direction) is a cheap, directly testable Phase 3
  question, though day-of-week effects are also a very well-known, heavily-studied class of anomaly and should
  be treated with particular staleness-gate scrutiny (RESEARCH_RULES.md §0.7) if any positive result is found.
- **#132 (speculative)**: breakout timing conditioned on *low* (not high) ADX/trend-strength (Entry #4) — a
  distinctive, counter-intuitive, falsifiable mechanism worth logging on its own terms; requires an
  independently stated reason (beyond the author's own unsourced failure-rate statistic) before being taken
  seriously, per RESEARCH_RULES.md §0.6.
- **#133 (speculative)**: intraday time-of-day-conditional breakout signals (Entry #7) as a candidate research
  angle for MNQ's own 1-minute bars — directly relevant given this project's actual data granularity, though
  requiring independent time-window discovery for MNQ/equity-index futures rather than borrowing the book's
  own energies/stock-specific windows.

## Entries #8-23

- **#8 "Intraday Breakout With Expanding Range"**: Entry #7 (time-windowed, ADX-filtered high/low breakout)
  plus an additional condition that yesterday's range must exceed the range from two days ago (range
  expansion). Rationale: range expansion tends to persist ("up days beget more up days"). Direct extension of
  #7, not a new idea in kind.
- **#9 "Day Of Week Trading" — the chapter's most methodologically important entry so far**: trade only on a
  specific day of the week (Wednesday longs, Thursday shorts in the example), combined with a specific
  time-of-day trigger. **The chapter's own explicit, extended caution is the single most valuable content in
  this entry, more so than the mechanism itself**: the author directly warns against discovering a "best" day
  of the week via pure optimization ("you might find... Gold performs better on Tuesday... is it real, or just
  an artifact of the optimization test?"), and insists on having **a stated causal reason before running the
  test** — his own worked example is trading around the Wednesday EIA weekly energy report. This is a clean,
  independently-arrived-at, textbook-perfect restatement of RESEARCH_RULES.md §0.5's "theory before statistics" and
  §0.6's "name the loser" discipline, applied specifically and explicitly to calendar/day-of-week effects —
  **directly reinforcing and sharpening candidate #131** (day-of-week seasonality) from Entries #1-7: any
  future MNQ day-of-week research must be preceded by a stated, independent mechanism (e.g., a specific
  recurring scheduled event — CPI, FOMC, quad-witching, monthly OPEX), not discovered by scanning all five
  weekdays for the best-performing one.
- **#10 "Enhanced Day Of Week Trading"**: Entry #9 plus a momentum filter (only trade the flagged day if
  recent momentum agrees with trade direction). A direct extension, illustrating the author's own recommended
  practice of incrementally adding/removing filters — not a new idea in kind.
- **#11 "NOT Day Of Week Trading"**: the inverse framing — exclude one specific day rather than requiring one.
  Same day-of-week-effect caution applies (the author repeats it explicitly: "you ideally want a valid reason
  for including or excluding certain days of the week... [without one] any optimization 'best' day... might
  just be the result of data mining bias").
- **#12 "RSI Trigger"**: RSI oversold/overbought entry, filtered to only trigger in the direction of a short
  moving-average trend (buy on RSI weakness only if price is above its short MA, etc. — a "buy the dip in an
  uptrend" structure). Author's noted markets: stocks, ETFs, stock indices — directly relevant to MNQ's own
  asset class. Not novel in kind (RSI+trend-filter combinations are common), but the specific stock-index
  context is a relevant data point.
- **#13 "Moving Average Cross, With A Twist"**: standard MA crossover, gated by requiring the close to not
  have "run away" from the prior bar's low/high (filtering out crosses driven by a single price spike).
  Rationale: reduces false crosses from transient overshoots. Author's noted markets: softs/ags. A reasonable,
  generic MA-crossover refinement, not novel in kind.
- **#14/#15 "Split Week, Parts 1 & 2"**: an extension of the day-of-week idea — mid-week (Tue/Wed/Thu, #14)
  vs. adjacent-to-weekend (Fri/Mon, #15) are treated as structurally different regimes, each with its own
  highest-high/highest-close breakout entry plus a volatility (ATR-based) filter excluding high-volatility
  conditions. Rationale: the author asserts these calendar segments behave differently but states no specific
  causal mechanism for *why* — a lighter version of the day-of-week caution above; this pairing itself is
  logged as a candidate hypothesis, at appropriately low confidence given the missing stated mechanism.
  Author's noted markets: metals, currencies.
- **#16 "Introducing Serial Correlation" — a genuinely distinctive idea**: a trade-outcome-dependent re-entry
  delay — wait a *short* number of bars before re-entering after a *winning* trade, but a *longer* wait after a
  *losing* trade (the opposite of Cheat Codes Ch.6's "delay after loss" risk-overlay, which used a single delay
  regardless of outcome direction, and empirically found delays unhelpful). Rationale: after a big win, a
  trend-following signal is less likely to immediately repeat (the market "takes a breather"); after a loss,
  the strategy may be "out of sync," warranting an even longer pause. This is a **genuinely new idea-type**,
  not previously logged anywhere in the corpus — an asymmetric, outcome-conditional trade-spacing rule, distinct
  from Cheat Codes' single-fixed-delay risk overlay. Worth testing independently given it directly contradicts,
  in structure, the already-tested (and unhelpful) fixed-delay approach.
- **#17 "Back In Style"**: a specific multi-bar price pattern (a defined sequence of relative high/low
  positions across 3-4 bars) sourced and modified from Michael Harris's *Profitability and Systematic
  Trading*. Notable for the author's own honest, regime-aware performance history: "worked well with stocks in
  the early 2000s, and faltered from 2011 to 2017... in 2018, it made a roaring comeback" — explicitly flagged
  by the author as possibly confounded with whatever exit was used, not a clean entry-only read. A good,
  concrete illustration (independent of AFML/Halls-Moore) of regime-dependent performance requiring
  regime-by-regime reporting (RESEARCH_RULES.md §0.8), self-supplied by the author without prompting.
- **#18 "Where You At?"**: a stochastic-style entry — mean-reversion based on the close's position within
  the recent high-low range (short near the top of the range, long near the bottom), with a filter excluding
  early-nighttime hours (24-hour markets). Author's own explicit note: "works well in stocks and stock
  indices" — directly relevant to MNQ's own asset class, and structurally similar to already-logged mean-
  reversion candidates (Cheat Codes' moving-average "stretch," Entry #6's percentile fade).
- **#19 "Exponentially Better"**: a dual exponential-moving-average crossover (vs. simple MA elsewhere in the
  corpus) — no mechanism claimed beyond "no perfect moving average type." Not novel in kind.
- **#20 "Range Breakout"**: a breakout using the previous day's true range (not ATR) as the threshold,
  restricted to a specific time window. A reasonable, generic breakout variant.
- **#21/#22 "Asymmetric Triple" / "Asymmetric Again" — a valuable, explicit design-philosophy caution**: two
  entries with deliberately different long vs. short entry logic (not mirror images). **The author explicitly
  states he dislikes this design pattern and explains why in clear variant-budget terms**: "having separate
  calculation methods for long and short entries leads to more degrees of freedom in the strategy... more
  optimization will yield better backtest results, but my experience is that does not usually work well going
  forward." His stated conditional exception: asymmetric entries may be justified *if* the market itself has a
  structural asymmetry (his example: the stock market's own well-known upward drift/bias) — and even then,
  "use it with minimal optimization." This is a specific, actionable design guideline distinct from a generic
  overfitting warning: **prefer symmetric long/short entry logic by default; asymmetry requires an independently
  stated structural reason, not just a backtest that happened to look better asymmetric.** Directly relevant to
  any future MNQ mechanism design choice.
- **#23 "Stochastic Cross"**: a standard %K/%D stochastic crossover signal, no additional filter. Not novel in
  kind.

### Candidate refinement log — Entries #8-23 (continuing from 133)

- **#134**: any future MNQ day-of-week or calendar-effect research must be preceded by a stated, independently-
  motivated causal mechanism (e.g., a specific recurring scheduled event) — never discovered by scanning all
  weekdays/calendar segments for the best-performing one. Directly sharpens candidate #131. Source: Entries
  #9/#11's explicit, repeated caution — the clearest, most direct restatement of RESEARCH_RULES.md §0.5/§0.6 found in
  this book so far.
- **#135 (speculative)**: an asymmetric, trade-outcome-conditional re-entry delay (short pause after a win,
  long pause after a loss) as a genuinely new candidate idea-type, structurally distinct from — and worth
  testing independently against — the already-tested, unhelpful fixed-delay risk overlay from Cheat Codes
  Ch.6. Source: Entry #16.
- **#136**: general design guideline for any future MNQ mechanism: prefer symmetric long/short entry logic by
  default; asymmetric entry logic requires an independently stated structural reason (e.g., a known directional
  bias in the instrument), not merely a backtest result that happened to favor asymmetry — extra degrees of
  freedom in strategy design increase overfitting risk. Source: Entries #21-22's explicit design philosophy.
- **#137 (speculative, low confidence)**: mid-week vs. weekend-adjacent calendar segmentation (Entries #14-15)
  as a candidate MNQ research angle — logged at low confidence since the author states no specific causal
  mechanism for the segmentation itself, only the day-of-week/volatility-filter combination. Source: Entries
  #14-15.

## Entries #24-41 (completing the 41-entry catalog) + Exit #1

- **#24 "Show Me The Money (Flow)"**: Money Flow Index oversold/overbought crossover entry. Not novel in kind.
- **#25 "Classic Bollinger Bands"** / **#26 "Classic Keltner Channel"**: near-identical structure (bands
  crossed with a momentum-agreement filter, market-order entry) using two different band constructions
  (std-dev-based vs. ATR-based). Not novel in kind; both already well-represented idea families in the corpus.
- **A book "DANGER — WARNING!" interlude at the halfway point**, worth recording as a Convergence: a
  fourth-plus independent restatement across this corpus of the over-optimization warning, this time paired
  with an explicit personal admission ("I know both of those approaches are terrible, because I did them both
  earlier in my trading journey... both ended badly") and a clean 5-point statement of the author's own
  process discipline (fixed pre-defined testing process; acceptance that most ideas fail; continuous,
  never-ending strategy development as markets evolve). No new content, but a strong, personally-credible
  reinforcement of already-adopted principles.
- **#27 "Three Amigos" / #28 "Two Amigos"**: composite entries combining RSI + ADX + momentum (or ADX +
  momentum alone). The author explicitly repeats the over-optimization caution specifically for composite/
  multi-indicator entries ("the urge to optimize all parameters is huge... try to optimize as little as
  possible") — consistent with, not additive to, already-logged variant-budget discipline.
- **#29/#30 "Pitter Patter Pattern" 1 & 2**: short (3-4 bar) OHLC relative-position patterns, both explicitly
  sourced and modified from Michael Harris's book (same source as Entry #17). Not novel in kind, but the
  author's framing is worth noting: "you are less likely to optimize [simple patterns like this]... as
  compared to say a moving average length" — an interesting, informal claim that discrete pattern-matching
  rules may carry less curve-fitting risk than continuous-parameter indicators, since there's less to tune.
  Unverified, but a distinctive methodological claim worth logging as its own candidate.
- **#31 "Closing Pattern Only" — a concrete, valuable illustration of direction-flipping across markets**:
  a simple 3-close relative-ordering pattern. The author states plainly: this exact pattern works long-only in
  metals, but **the opposite (reversed) version of the identical pattern works in the energy sector** — not
  merely "works in some markets, not others" (already well-established in this corpus) but a specific,
  concrete case of the *same rule* being profitable in *opposite directions* depending on the instrument. A
  sharper, more specific illustration of instrument-specificity than any prior source has given.
- **#32 "Quick Pullback Pattern"**: a 3-bar higher-low/lower-high consolidation-then-breakout pattern. Not
  novel in kind. Author's noted market: energies.
- **#33 "Closing Pattern Only II"**: another close-ordering pattern, author's noted market: interest rates
  (non-daily bars). Not novel in kind.
- **#34 "Breakdown Dead Ahead"**: a countertrend entry — when momentum is strongly positive, place a *short*
  stop order below the current close (and vice versa), betting on trend exhaustion/reversal at an ATR-scaled
  distance. A "fade strong momentum, but wait for confirmation via a stop order" structure, distinct in detail
  from other mean-reversion entries already logged. Author's noted market: softs.
- **#35 "Commodity Channel Index"**: CCI overbought/oversold entry, used alone (explicitly, deliberately not
  combined with other indicators). Not novel in kind. Author's noted market: currencies.
- **#36 "Big Tail Bars"**: counts "rejection tail" bars (long lower wick + higher high = bull tail; long upper
  wick + lower low = bear tail) over a lookback window, entering in the majority direction once a count
  threshold is exceeded. A distinctive price-action/wick-based mechanism not seen elsewhere in the corpus,
  loosely related to candlestick-rejection concepts.
- **#37 "New High With Consecutive Highs" — directly relevant to MNQ**: a 4-condition momentum-confirmation
  entry (new N-bar high/low plus three consecutive-close-direction conditions). **The author's own explicit,
  specific hint: "I have used it in currencies and metals. The reverse might work really well in stocks and
  stock indices."** This is a direct, specific, actionable suggestion for MNQ's own asset class — logged as a
  candidate with above-average confidence given the author's own targeted guidance (still unverified, still
  rank-6, but more specific than most other entries' generic "test it and see").
- **#38 "Start With An Awesome Oscillator"**: a Bill-Williams-Awesome-Oscillator-derived divergence entry
  combined with a stochastic-style range-position condition. Not novel in kind; a specific combination.
- **#39 "Second Verse" — a seasonal (month-of-year) entry**: restricts trading direction by calendar half
  (long-only January-June, short-only July-December), justified by a *stated* seasonal mechanism — soybean
  prices historically rising in the first half of the year and falling in the second (a specific, named
  agricultural seasonality, not an unexplained optimization artifact). This is a second calendar-effect idea-
  type (after day-of-week), this time at the month/seasonal level — logged as a candidate, though seasonal
  agricultural patterns have no obvious analog mechanism for an equity index future like MNQ and would need an
  entirely different, independently-stated rationale if ever adapted (e.g., known equity seasonality patterns
  like "Sell in May," which is its own well-known, heavily-arbitraged claim requiring strong staleness-gate
  scrutiny).
- **#40 "It's About Time!" — a directly relevant intraday time-of-day idea, with an honest negative-result
  disclosure**: a time-of-day-conditional directional entry (originally developed for Bitcoin futures around
  specific UTC-referenced times), explicitly framed as adaptable to "practically any 24 hour market." **The
  author's own honest, unprompted disclosure**: "this idea went to breakeven after a nice start in Bitcoin
  futures... but the concept could well work in other markets" — a clean, non-cherry-picked admission that a
  specific instance of this idea decayed to breakeven, while still defending the general *concept* as worth
  testing elsewhere. A good, concrete instance of distinguishing a decayed specific instance from a
  potentially-still-valid general idea-type, worth noting as a research-discipline model.
- **#41 "Filtered Entry"**: an N-bar high/low-close breakout gated by a range-contraction filter (yesterday's
  range below the prior day's) — directionally the *opposite* filter condition from Entry #8 (which required
  range *expansion* to persist). The author does not reconcile this with Entry #8's opposite claim — worth
  noting as an unresolved internal tension within the book itself, not just across sources: range contraction
  and range expansion are both proposed, in different entries, as favorable breakout preconditions, with no
  discussion of when each applies. A caution to independently test both, not assume either without evidence.

**The 41-entry catalog is now complete.** The book continues into 11 Exits.

## Exit #1 — "No Exit Can Still Be An Exit"

A conceptually important clarification, directly relevant to correctly interpreting Cheat Codes Ch.8's own
"stop and reverse beats everything" finding (already logged with a scope-disqualification caveat, candidate
#127). This entry explains precisely *why* "stop and reverse" functions as an implicit exit: in most trading
platforms, a new opposite-direction buy/sell-short command automatically closes any existing opposing
position before opening the new one — so "stop and reverse" is not "no exit," it is a **specific, always-
active exit mechanism** (exit exactly when the next opposite signal fires), fully distinct from a genuinely
exit-less "entry only" variant (which the author shows produces "totally different performance" once coded to
only enter when flat, never reversing). This is a useful, precise clarification worth cross-referencing back
into the existing Cheat Codes Ch.8 write-up: **the "no stop-loss" scope caveat already applied to candidate
#127 remains fully correct and is, if anything, reinforced by this clarification** — "stop and reverse" still
has no *bounded* risk control between signals (a position can move arbitrarily far against the trader before
the next opposite signal eventually fires), which is precisely the structural feature making it incompatible
with RESEARCH_RULES.md §0.1's bounded-per-trade-risk requirement, now explained mechanistically rather than just
observed empirically.

### Candidate refinement log — Entries #24-41 + Exit #1 (continuing from 137)

- **#138 (speculative, above-average confidence)**: the reverse (mean-reversion-style) version of a
  momentum/consecutive-highs entry (Entry #37) as a candidate for MNQ specifically, per the author's own
  targeted suggestion that this reversal "might work really well in stocks and stock indices" — still
  unverified and rank-6, but more specifically targeted at this project's own asset class than most entries.
- **#139 (speculative, low confidence)**: discrete, short OHLC-relative-position patterns (as opposed to
  continuous-parameter indicators) may carry inherently lower curve-fitting risk, per the author's own informal
  claim (Entries #29-30) that there's "less to tune" in a pattern than in, e.g., a moving-average length. An
  unverified methodological hypothesis, not a specific trading idea — worth keeping in mind when this project
  eventually compares discrete pattern-based vs. continuous-indicator-based MNQ mechanisms.
- **#140**: standing implementation-review note: this project's own future entry-design work should not assume
  range expansion (Entry #8) or range contraction (Entry #41) is the "correct" precondition for a breakout
  entry — this book itself proposes both, in different entries, without reconciling them. Either claim requires
  independent MNQ-specific testing, not adoption by default.
- **#141**: cross-reference note, not a new candidate: Exit #1's mechanistic explanation of "stop and reverse"
  reinforces (does not change) the existing scope-disqualification caveat already applied to Cheat Codes
  candidate #127 — stop-and-reverse has no bounded per-trade risk control, confirming it remains structurally
  incompatible with RESEARCH_RULES.md §0.1 regardless of how it is described.

## Exits #2-11 + Bonus Entries #1-2 + Closing Material (completing the book)

- **Exit #2 "Start Simple" — directly engages the Cheat Codes Ch.8 finding, from the same author's second
  book**: the author states plainly that many of his own live strategies use *neither* a stop-loss nor a
  profit target, and that stop-losses "usually hurt the overall performance of a strategy" though people keep
  them for "peace of mind" — a personal-experience echo of Cheat Codes Ch.8's own large-scale empirical
  finding. **This project's existing scope caveat (candidate #127) applies identically here** — not
  re-logged, only cross-referenced, since RESEARCH_RULES.md §0.1's mandatory bounded-per-trade-risk requirement rules
  out a no-stop design regardless of how many independent sources report it working well elsewhere. **The
  genuinely useful, adoptable content**: four concrete stop/target sizing methods, the more interesting two
  being hybrids — an ATR-based stop/target with a **minimum-value floor** (avoids unrealistically tight stops
  during low-volatility lulls) and one with a **maximum-value ceiling** (avoids unrealistically wide stops
  during volatility spikes). This is a directly reusable, practical technique for this project's own
  market-structure-determined stop (RESEARCH_RULES.md §0.1 requires a stop derived from structure, but doesn't specify
  how to handle extreme-volatility edge cases) — logged as a candidate implementation detail.
- **Exit #3 "Timed Exit" — a notable, explicit Tension with the author's own other book**: the author calls
  a simple fixed-bar-count exit his "absolute favorite," reporting it performs well "in a variety of markets
  and timeframes," and states two other named, independently-credentialed traders (Andrea Unger, John Henry)
  also favor it. **This directly contradicts Cheat Codes Ch.8's own large-scale (567,000-backtest) finding
  that time-based exits were consistently worse than stop-and-reverse across every market/bar-size/entry
  tested.** This is a genuine, notable internal inconsistency — not across two different authors, but across
  the *same author's* two books, one making a sweeping empirical claim from a systematic study, the other
  making a personal-experience claim contradicting it. Logged as a formal Tension: neither claim should be
  trusted over the other without independent MNQ-specific testing; if anything, this strengthens the case that
  even a single, generally careful source's own claims must be checked against each other, not just against
  external sources.
- **Exit #4 "Timed Exit, By Date/Time"**: a twice-yearly calendar exit for a long-term Gold strategy. Narrow,
  market-specific; not novel in kind beyond the general calendar-exit idea-type already logged.
- **Exit #5 "Percentile Exit"**: a percentile-based mean-reversion-style exit (exit longs when price falls
  below the recent median, shorts when it rises above). Author's noted markets: stocks and stock indices —
  directly relevant to MNQ's asset class, structurally similar to already-logged percentile/stochastic-
  position ideas (Entry #6, Entry #18).
- **Exit #6 "Get Out, While The Getting Is Good" — a rare instance of a stated statistical justification**:
  exit after 3 consecutive same-direction closes, justified by an explicit (if simplistic) probability
  calculation: assuming independent up/down closes, P(4th consecutive same-direction close) ≈ 6%. **This
  project's own additional scrutiny, not stated in the book**: this calculation assumes closes are i.i.d.
  Bernoulli trials, an assumption this project's own corpus has already cast doubt on repeatedly (serial
  correlation is a central theme of Halls-Moore Part III, and Entry #16 elsewhere in this same book is
  explicitly titled "Introducing Serial Correlation," acknowledging trade-to-trade dependency) — the 6% figure
  should not be trusted at face value without an actual autocorrelation check (e.g., the ACF/correlogram tool
  already logged as candidate #82) on the specific instrument/timeframe in question.
- **Exit #7 "A Real Working End Of Day Exit" — a valuable, generalizable backtest-live parity gotcha**: the
  author reports that TradeStation's built-in end-of-day exit keyword works fine in backtesting but **fails in
  live trading**, because the exit order is sent only after the platform detects the market has closed, at
  which point the exchange rejects it. The fix shown (an explicit time-based exit sent one bar before the
  actual close) is TradeStation-specific implementation detail, but the **underlying lesson is directly
  relevant to RESEARCH_RULES.md §0.10's research-live parity requirement**: a mechanism that behaves correctly in
  backtesting can still fail in live execution due to platform/exchange session-timing mechanics near market
  close or session boundaries — this is exactly the class of parity risk this project must independently
  verify for MNQ once any mechanism reaches live/paper deployment (Phase 11), not assume away because the
  backtest looks clean.
- **Exit #8 "Don't Give It All Back"**: an ATR-based giveback trailing exit (exit once open profit retraces
  more than N×ATR from its running maximum). A standard trailing-stop variant.
- **Exit #9 "Profit Protector"**: exits once open profit falls below a fixed percentage of the position's
  running maximum profit, only active once a minimum profit floor is reached. A standard percentage-of-max-
  profit trailing exit.
- **Exit #10 "Exit Where You Like"**: fixed price-level exits (e.g., N-bar high/low as profit target/stop),
  independent of the position's own profit — a distinct category from profit-based trailing exits (#8-9),
  worth noting as a useful conceptual distinction (price-level exits vs. profit-level exits) for this
  project's own future exit-design taxonomy.
- **Exit #11 "Tiered Exit"**: a multi-tier extension of Exit #9 — the percentage of maximum profit protected
  increases in steps as maximum profit itself grows (keep 60% once $1,000 profit is reached, 75% at $2,000,
  90% at $3,000). A reasonable, generic refinement; a specific, ready-to-adapt technique for asymmetric profit
  protection that scales with trade success, worth noting as a candidate exit-enhancement.
- **Bonus Entry #1 "The Ultimate"**: a Larry-Williams-Ultimate-Oscillator local-extreme entry, explicitly
  using the indicator's own default parameters (rather than optimizing) — the author's own restraint here
  (deliberately not optimizing available parameters) is a good, concrete instance of the "optimize as little
  as possible" discipline already logged repeatedly.
- **Bonus Entry #2 "Day Of Week Strategy, With A Twist" — a genuinely new risk-management idea**: a Friday-
  open-to-Monday-open weekend-holding day-of-week strategy (directly contradicting Entry #2's explicit design
  choice to avoid weekend holds — an unremarked internal variation, not a resolved tension), combined with a
  **rolling-drawdown-based strategy circuit breaker**: if the strategy's own cumulative profit/loss over the
  last N bars has fallen by more than a specified dollar amount, no new trades are taken until performance
  recovers. This is a distinct risk-management idea-type from anything previously logged (Cheat Codes Ch.6's
  daily loss limiter is a single-day, not rolling-window, cutoff; this is a rolling, strategy-level performance
  circuit breaker) — logged as a candidate.
- **"Some Odds and Ends" (closing tips)**: point #3 ("Entry Symmetry") is the author's own explicit summary
  statement of the design guideline already logged from Entries #21-22 (candidate #136) — a direct, word-for-
  word-consistent confirmation from the same author, including the same stated exception (stock market's
  upward bias). Point #4 ("Order Types") is a genuinely useful, practical execution-method discussion directly
  relevant to RESEARCH_RULES.md §0.4's own open execution-method research question: the author states a revealed
  preference for market orders despite slippage (wanting certainty of fill), an important and often-overlooked
  point that **stop orders can also suffer significant slippage** (not just market orders), and an explicit
  aversion to limit orders due to fill-rate risk and partial-fill complications at multi-contract size — this
  is informative practitioner context for that still-open RESEARCH_RULES.md research question, not a decision, but
  worth recording as a data point when Phase 7 (execution-method research) is eventually reached. Point #5
  reinforces already-logged entry/exit-interaction-matters principles (Cheat Codes Tip #6/#9) without adding
  new content.

**The book is now fully complete** (41 entries, 11 exits, 2 bonus entries, closing material). A full-book
synthesis follows.

### Candidate refinement log — Exits #2-11 + Bonus Entries + Closing (continuing from 141)

- **#142**: adopt ATR-based stop/target sizing with an explicit minimum-value floor (for low-volatility
  periods) and/or maximum-value ceiling (for volatility spikes) as a practical implementation detail for this
  project's own market-structure-determined stop (RESEARCH_RULES.md §0.1) — directly reusable regardless of the
  specific mechanism eventually validated. Source: Exit #2.
- **#143**: standing statistical-verification caution: never trust a stated probability calculation (e.g.,
  "P(4 consecutive same-direction closes) ≈ 6%") that assumes i.i.d. returns without first checking the
  instrument's own actual serial correlation (via the ACF/correlogram tool, candidate #82) — this project's own
  corpus has repeatedly found serial correlation present in financial return series, making the independence
  assumption behind such round-number probability claims suspect by default. Source: Exit #6.
- **#144**: standing implementation-review item for Phase 11 (live/paper deployment): verify that any
  session-boundary-dependent exit (end-of-day, end-of-session) behaves correctly under live execution timing,
  not just in backtest — platform/exchange order-timing mechanics near market close can cause a
  backtest-clean exit to fail or be rejected live. Directly reinforces RESEARCH_RULES.md §0.10's research-live parity
  requirement with a concrete failure mode. Source: Exit #7.
- **#145 (speculative)**: a rolling-drawdown-based strategy circuit breaker (halt new trades if cumulative
  P&L over a trailing window falls below a threshold) as a genuinely new risk-management candidate, distinct
  from Cheat Codes Ch.6's single-day loss limiter — logged for future Phase 6/8 risk-architecture
  consideration. Source: Bonus Entry #2.
- **#146**: informative context (not a decision) for RESEARCH_RULES.md §0.4's open execution-method research question:
  this author's own revealed practitioner preference is for market orders (certainty of fill, accepted
  slippage cost) over limit orders (fill-rate risk, partial-fill complications) or an over-reliance on stop
  orders alone (which can also slip significantly) — to be weighed against, not substituted for, this
  project's own eventual Phase 7 execution-method research. Source: "Some Odds and Ends" point #4.

### Tension log — a formal cross-book (same-author) inconsistency

- **Tension #5 — Cheat Codes Ch.8 vs. Entry and Exit's Exit #3, on time-based exits.** Cheat Codes Ch.8's
  large-scale (567,000-backtest) empirical study found time-based exits consistently underperformed stop-and-
  reverse across every tested market, bar size, and entry type. Entry and Exit's Exit #3 calls a simple
  fixed-bar-count time-based exit the author's own "absolute favorite," citing corroboration from two other
  named traders and reporting it performs well "in a variety of markets and timeframes." **Same author, two
  different books, directly contradictory claims about the same general exit category.** Status: not resolved,
  not resolvable from either source alone — both are rank-6, unverified claims. This is independently useful
  evidence for this project's own standing practice (already established from Halls-Moore's own internal
  inconsistencies) that no source, however consistent or credentialed, earns blanket trust across its own body
  of work — every specific claim requires independent verification on this project's own MNQ data, regardless
  of which of the author's own books it appears in or how many times it's repeated.

---

## Full-Book Synthesis — *Entry and Exit: Confessions of a Champion Trader* (Kevin J. Davey)

All 54 entries/exits (41 entries, 11 exits, 2 bonus entries) plus front and closing matter read and
documented. This is the fifth and final book of Phase 1's approved reading order.

### Overall shape

Structurally the opposite of this author's other book: not large-scale empirical studies, but a **catalog of
raw, individually-stated hypotheses** — each a few pages, a stated (or absent) rationale, TradeStation code,
and rarely a supporting equity curve, with no backtest statistics, no significance testing, and no claim of
validation beyond the author's own trading experience. This is the purest instance of RESEARCH_RULES.md §0.12's rank-6
"hypothesis generator, never an authority" category in the entire five-book corpus — there is essentially
nothing here to evaluate for *methodological rigor* (there is none to speak of), only individual ideas to log
as candidates and a handful of recurring practitioner-wisdom statements to compare against the project's
already-established discipline.

### What this book validates in RESEARCH_RULES.md

Extensive, repeated, independent reinforcement of already-established principles, this time from a second
angle (individual practitioner commentary rather than large-scale studies): the mechanism-transparency/"name
the loser" discipline (explicit in the front matter, contrasted directly against blind ML pattern-mining); the
staleness gate (explicit reasoning for why the author won't publish complete strategies); the over-optimization/
variant-budget discipline (repeated at least five times across the book, including a specific, personally-
credible "DANGER — WARNING!" interlude); out-of-sample-testing discipline; and — independently arrived at,
stated as the author's own explicit design philosophy — a preference for symmetric long/short entry logic
unless a structural market asymmetry justifies otherwise (Entries #21-22, restated in the closing "Some Odds
and Ends" section almost verbatim).

### What this book adds genuinely new

- **A sharper instrument-specificity illustration** than any prior source: the same exact pattern rule
  profitable in *opposite* directions in different markets (Entry #31), not merely "works here, not there."
- **A targeted, above-average-confidence hint for this project's own asset class**: Entry #37's explicit
  suggestion that a reversed momentum-confirmation idea "might work really well in stocks and stock indices."
- **A genuinely new risk-management idea-type**: an asymmetric, trade-outcome-conditional re-entry delay
  (Entry #16), and a rolling-drawdown-based strategy circuit breaker (Bonus Entry #2) — both distinct in
  structure from anything previously logged in the corpus's risk-overlay candidates.
- **Two directly reusable implementation techniques**: ATR-based stop/target sizing with floor/ceiling bounds
  (Exit #2), and the general practice of testing discrete price-action patterns as potentially lower-
  curve-fitting-risk alternatives to continuous-parameter indicators (an unverified but distinctive
  methodological hypothesis from Entries #29-30).
- **A concrete, generalizable backtest-live parity failure mode**: Exit #7's report that a platform's built-in
  end-of-day exit can work perfectly in backtest while failing in live trading due to session-timing/order-
  rejection mechanics — directly relevant to RESEARCH_RULES.md §0.10 regardless of this project's own choice of
  platform.
- **A rare, explicit (if statistically naive) probability-based parameter justification** (Exit #6), useful
  primarily as a cautionary example: round-number probability claims assuming i.i.d. returns should not be
  trusted without an actual serial-correlation check, especially given this project's own corpus has
  repeatedly found such independence assumptions questionable for financial time series.

### The book's most important finding: a same-author internal contradiction

**Tension #5**: Cheat Codes Ch.8's large-scale (567,000-backtest) empirical study found time-based exits
consistently *underperformed* stop-and-reverse across every tested condition. This book's Exit #3 calls a
simple time-based exit the author's own "absolute favorite," corroborated by two other named traders. Same
author, two books, directly contradictory claims about the same general exit category — neither resolvable
from either source alone. This is the clearest, most concrete demonstration yet in Phase 1 of why **no source
earns blanket trust across its own body of work**, extending a lesson already learned from Halls-Moore's own
internal inconsistencies (Tension #4) to the rank-6 tier of the source hierarchy: even a source this project
has now read two full books from, written by a demonstrably experienced practitioner, can directly contradict
itself between a systematic large-sample study and a personal-anecdote claim. Every specific claim from any
source — regardless of the source's own track record, credentials, or internal consistency elsewhere —
requires independent verification on this project's own MNQ data before being trusted.

### What required disqualification or heavy caveating

Exit #2's own restatement of the "many strategies work fine with no stop/target at all" claim (echoing Cheat
Codes Ch.8) was **not re-logged as a new candidate**, only cross-referenced back to the existing scope
disqualification (candidate #127) — RESEARCH_RULES.md §0.1's mandatory bounded-per-trade-risk requirement rules out a
no-stop design regardless of how many independent sources or books report it working.

### Net candidate count

This book contributed candidates **#131 through #146** (16 items) plus one formal Tension (#5) to the
cumulative log, bringing the corpus-wide, five-book total to **146** (AFML #1-62, MLAM #63-78, Halls-Moore
#79-115, Cheat Codes #116-130, Entry and Exit #131-146). Consistent with the discipline maintained across all
five books, **none have been applied to RESEARCH_RULES.md** — reserved for the comprehensive end-of-Phase-1 synthesis.

### Assessment of this book's place in RESEARCH_RULES.md's source hierarchy (§0.12)

Confirms the rank-6 placement precisely: valuable exclusively as a hypothesis-generation catalog, with zero
standalone evidentiary weight — the Tension #5 finding is itself the clearest possible demonstration of why
this ranking is correct, since even this source's own internal consistency cannot be assumed.

### Phase 1 status: all five books now complete

With this book finished, **Phase 1's five-book reading program is complete**: AFML, MLAM, and Halls-Moore
(ranks 4-5, research monographs and engineering references) and Cheat Codes and Entry/Exit (rank 6, hypothesis
generators) have all been read cover to cover, each with full chapter-by-chapter notes and a full-book
synthesis. The cumulative candidate-refinement log stands at **146 items**, plus 5 formal Tensions and numerous
Convergences, none yet applied to RESEARCH_RULES.md per the owner's standing instruction that framework changes are
evaluated once, cumulatively, across the whole corpus. **The comprehensive end-of-Phase-1 synthesis —
integrating all five books' findings, resolving or explicitly carrying forward the open Tensions, and
recommending evidence-supported RESEARCH_RULES.md revisions — is now the final, single remaining Phase 1 deliverable**
before Phase 2 (the OHLCV corpus/schema audit) begins.
