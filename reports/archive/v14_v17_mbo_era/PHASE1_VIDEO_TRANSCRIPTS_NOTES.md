# Phase 1 — Video Transcript Notes: Claims Catalog

Organized by **claim/technique**, not by video, because all sources so far are the same recurring show (see
`PHASE1_VIDEO_TRANSCRIPTS_READING_PROGRESS.md` for corpus identity and why this changes how repetition should
be read). Each entry applies the 8-question mechanism framework (participant / objective / constraint /
resulting behavior / winner-loser / persistence-under-competition / MNQ-observability / mechanism-vs-pattern)
where the claim is concrete enough to warrant it, per the Claims Extraction Pipeline (RESEARCH_RULES.md 0.15). **Every
entry here is a candidate mechanism, not a trading strategy, and not yet a hypothesis** — construction of a
falsifiable, pre-registered hypothesis is explicitly deferred until reading is far enough along to judge the
corpus has been adequately covered. **As of this update, all 88 genuinely distinct transcripts in the nominal
93-file corpus have been read in full** (video16 is empty/unreadable; videos 40, 75, 76, 77 are confirmed
exact duplicates of already-read files — see the corpus-duplicate note below). **This was verified via a
directory listing (`Glob`) against the full 93-file set before being declared, not assumed from the last file
processed** — a deliberate check, per the correction logged in this file's revision history after an earlier,
premature completion claim this same session. Video 45 also gave the first explicit
numeric confirmation of the technique-family count referenced throughout this catalog: "we have six different
trade setups that we look for" — consistent with, and a useful cross-check against, the roughly six core
techniques already catalogued here (EMA trend/pullback, FFMA reversal, momentum/multi-touch-break, reversal
swing trade, ORB, and the generic moving-average/pivot/Fibonacci level trade).

**Corpus-integrity note, added 2026-08-05 (video 40's read attempt): four files are exact byte-for-byte
duplicates of other files in the corpus, confirmed via MD5 checksum of the entire `video_transcripts/`
directory.** `video40.txt` is byte-identical to `video39.txt`; `video75.txt` and `video76.txt` are both
byte-identical to `video73.txt`; `video77.txt` is byte-identical to `video74.txt`. This means the corpus's
true count of *distinct* transcripts is at most 93 − 1 (video16, empty) − 4 (these exact duplicates) = 88, not
89. None of these duplicate files need to be independently read — their content is already fully captured by
the file they duplicate — but this is flagged explicitly rather than silently adjusting the denominator,
per RESEARCH_RULES.md 0.7's survivorship/data-quality-check discipline (this is the same category of concern as the
already-required OHLCV corpus roll/schema audit, just discovered in a different corpus). Not yet checked:
whether any *additional* duplicate pairs exist among files not yet read (a full-corpus MD5 pass was run, so
this is actually complete — no further duplicates were found beyond these four — but partial-content
duplicates, e.g. the same session re-exported with a different trailing/leading segment, would not be caught
by an exact-byte-match check and remain possible).

---

## Catalog entry 1 — EMA trend/pullback trade (the hosts' own stated highest-conviction setup)

**Claim** (videos 1, 2, 3, consistent): using a fixed 5-EMA stack (9, 15, 30, 65, 200 — explicitly stated as
"in order of strength," 200 being strongest), when an instrument is trending, wait for a pullback to the 9
or 15 EMA (the "weakest," i.e. tightest/most-frequently-touched) to enter in the trend direction, then hold
through the move, taking partial profits and trailing, until price closes back through the trend line (a
visually-drawn trendline, not a specific rule given precisely in videos 1–3). Explicitly named by the hosts
as **their single most profitable setup type** ("this is a trade we're going to make the most money on... we
will ride that until the cows come home"), in contrast to their scalp setups (2–5 point targets).

- **1. Participant**: Retail/systematic trend-followers on the winning side (the hosts' own trade); on the
  losing side, a genuinely stated population — participants who fade or fight an established trend early
  (the video repeatedly warns "the market can go one direction longer than we can stay solvent," an implicit
  reference to short-side or contrarian participants losing to a persistent trend).
- **2. Objective / 3. constraint**: not stated with the rigor RESEARCH_RULES.md 0.6 requires — no specific,
  structurally-forced counterparty is named (e.g., no "hedgers must," no "market makers are required to").
  This is a discretionary technical-analysis claim, not a microstructure or institutional-flow mechanism
  claim.
- **4. Resulting behavior claimed**: price pulls back to a short EMA and resumes the trend rather than
  reversing.
- **5. Winner/loser**: **weak** — "slow to recognize/fight the trend" is a plausible but generic story, not a
  named, structurally-disadvantaged population. This is the same "no crisp loser" weakness that downgraded
  several candidates in this project's own prior mechanism-landscape sweeps
  (`MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V2.md`).
- **6. Persistence under competition**: unaddressed by the source. EMA-pullback trend continuation is
  functionally the same underlying claim this project has already tested and falsified twice, at two
  different horizons: **Hypothesis A/D** (20-day breakout, daily bars, short lookback) and **Hypothesis N**
  (63/126/252-day sign-based continuation, long lookback) — both closed
  (`MNQ_EDGE_DISCOVERY_PHASE_SURVEY.md`, `PHASE5_HYPOTHESIS_N_RESULTS.md`). This video corpus's version
  differs in *intraday* horizon and in signal construction (a specific EMA pullback level, not a breakout or
  sign-of-return), which per this project's own novelty standard (0.22, distinguishing on signal type,
  horizon, and source pedigree) may or may not clear the reopening bar — **not decided here**, flagged for
  when hypothesis construction is reached.
- **7. MNQ-observability**: fully observable on owned 1-minute OHLCV; EMAs, trendlines, and pullback levels
  are all computable from close prices alone.
- **8. Mechanism vs. pattern**: **closer to pattern than mechanism** as stated — the hosts assert the
  technique "works" and cite hit-rate (73–80% claimed, unverified, self-reported, and explicitly conflated
  with profitability by the hosts' own later caveat that hit rate alone doesn't imply profitability) but do
  not explain *why* price should behave this way beyond generic trend-following folklore. Flagged for the
  staleness gate (0.7): EMA pullback trend-following is an extremely well-known, decades-old retail technique.

**Addendum (video 22) — precise trail/partial-exit mechanics, via a worked numeric example.** Once entered on
a 9/15 EMA touch, the position is **not exited as a single unit** — instead, a portion is covered each time
price subsequently reaches the *next* lower-timeframe support level (e.g., a pivot point), with the remainder
held; the trade is only closed out entirely once the trend structurally breaks (a close back through the
higher-timeframe trend line). The video's own example: entered at 4037 on the 9 EMA touch, held through a
25-point move, covering a portion at 4011 (the first pivot-point support reached), continuing to trail the
remainder rather than exiting the whole position at the first target — explicitly contrasted with the
scalping setups' fixed 2–5-point-then-flat management. This is the most operationally precise statement of
this setup's trade-*management* half (as opposed to its entry rule) logged so far — worth retaining verbatim
if this setup is ever carried into hypothesis construction, since "how the trend trade is managed once
entered" was previously only described qualitatively ("ride it until the cows come home").

**Addendum (video 93, new) — a quantified stop-sizing rule for wide 9/15-EMA gaps.** When the 9 and 15 EMA
have separated by roughly a full ATR or more (stated live: "this is the entire ATR between a nine and a
15... I don't want to be losing six points before I have to average in"), Dave states an explicit two-step
entry/stop procedure rather than accepting the full 9-to-15 gap as the trade's risk: enter on the 9-EMA touch
with a tight stop (his example: 3 points, vs. the ~6-point full gap), and only take the full trend trade sized
to the 15 EMA if that tight-stopped entry is first stopped out — "if it breaks that, then we get in with a
full trend trade on the 15." Framed explicitly as a risk-management refinement, not a new entry signal ("if
you're doing that in an ES, you're losing $300" — i.e., accepting the full gap as a single stop is treated as
avoidable, unnecessary risk). This sharpens catalog entry 1's already-logged trend/pullback trade with a
previously-unlogged, mechanically precise stop-placement rule conditional on EMA-gap width — worth retaining
if this setup is ever carried into hypothesis construction, since it is stated as a general procedure, not a
one-off comment. No new mechanism; an execution/risk-sizing refinement of an already-catalogued setup.

**Video 93, other content (no new catalog entries)**: an extended options-earnings-play lesson (SpaceX,
Palantir, AMD), using each stock's options-implied "expected move" to size candidate strike prices ahead of
earnings — single-stock options, out of MNQ/futures scope per RESEARCH_RULES.md 0.12, not logged in detail, consistent
with how other single-stock-specific content has been handled throughout this catalog; a restated
"never leave a resting order unattended, even with a stop, because news can blow through it" risk-management
point (already implicit in the news-avoidance theme, catalog entry re: scheduled news); and a restated
"green-and-slow beats red-and-slow" psychological point about revenge-trading risk after a losing stretch —
generic trading psychology, not a testable mechanism.

## Catalog entry 2 — "Far-from-moving-average" (FFMA) reversal trade

**Claim** (videos 1, 2, 3, very consistent, described in detail with a precise mechanical entry rule): on a
5-minute chart, when RSI(14, default period not stated explicitly but implied standard) exceeds 80 (or drops
below 20) **and** price is significantly stretched away from its EMAs, switch to a 1-minute chart and enter
on the **first** 1-minute reversal-colored candle (red after an overbought stretch, green after an oversold
stretch) with a **market order**, placing the stop at the high/low that candle just made (a very tight,
often 2-point, stop on ES). Target: 2–5 points, often taken in two tranches (partial off at +2, stop moved to
breakeven, let the rest run for the full target). **Explicit, repeated rule: only the FIRST time a level/RSI
extreme is hit is tradeable — a retest of the same level is explicitly NOT traded** ("the first time
something hits one of our technicals is the only time we will do that trade... it comes back and hits that
level again, we are not doing that trade").

- **1–4. Participant/objective/constraint/behavior**: implicit claim is short-term mean reversion after an
  overextended, one-directional move — classic overbought/oversold contrarian logic.
- **5. Winner/loser**: **not named** beyond "it got too far too fast" — this is exactly the pattern-not-
  mechanism failure mode RESEARCH_RULES.md 0.6 warns against; no specific forced/slow/structurally-disadvantaged
  population is identified as the source of the overextension being reversed.
- **6. Persistence under competition**: RSI(80/20) overbought/oversold mean reversion is one of the most
  famous, most heavily back-tested retail indicators in existence — maximal staleness-gate concern (0.7).
  This project has already tested closely-related mean-reversion mechanisms at multiple horizons and found
  clean nulls or falsifications: **Hypothesis E** (10-day-high + 3-consecutive-close overextension fade,
  daily) and the closed idea #1/#7/Hypothesis G/L family (intraday transient liquidity-impact reversion).
  The FFMA claim's specific operationalization (5-minute RSI trigger → 1-minute first-candle entry, 2–5 point
  target, ~2-point stop) is a genuinely different intraday timeframe/construction than anything in that
  closed list — **not yet judged for novelty-bar clearance, flagged for later.**
- **7. MNQ-observability**: fully observable on 1-minute OHLCV (a 5-minute RSI can be derived by resampling).
- **8. Mechanism vs. pattern**: pattern-shaped as stated. The "first touch only, never the retest" rule is the
  single most specific, mechanically precise, and *falsifiable* claim in this catalog so far — worth
  flagging specifically: it is testable as a **conditioning variable** (does a first-touch RSI-extreme signal
  outperform a repeat-touch signal, holding everything else constant?), which is a genuinely different,
  narrower question than "does RSI(80/20) mean-reversion work at all" and has not been tested by this
  project's existing closed hypotheses.

**Addendum (videos 32 and 33, both boot-camp Monday sessions, rule stated near-verbatim in each) — a second
explicit conditioning rule, on *duration* rather than touch-count.** Do **not** take the FFMA trade when the
RSI has been sitting past 80/20 for an extended stretch (the hosts' own rough threshold: "10, 15, 20 minutes")
rather than reaching the extreme quickly — explicitly because a prolonged extreme produces repeated 1-minute
"fake-out" reversal candles that fail before the real turn, so entries during a long-persisting extreme have
a much worse hit rate than entries at a fresh, fast-reached extreme. Combined with the first-touch-only rule
above, this gives the setup **two independent conditioning variables** (touch count *and* time-at-extremity)
worth keeping distinct if this setup is ever operationalized into a hypothesis: (1) is this the first time the
extreme has been reached, and (2) how long has price already been past the RSI threshold when the entry
signal fires. Recurring across two separate sessions with matching wording is weak evidence (per this
project's own repetition-as-corroboration caveat) that this is a stably taught, not post-hoc, rule.

**Addendum (video 38, new) — a third conditioning exception: suspend the setup entirely during an unexplained,
news-driven spike.** Live example: an abrupt ~40-handle ES/gold move with no visible scheduled catalyst.
Dave's explicit response was to cancel resting orders and refuse to treat the resulting RSI extreme (27, then
26, then 23, sliding further before a bounce) as a tradeable far-from-MA signal at all — repeating "our
technicals aren't going to mean anything until we find out what the hell is going on" and "let's just take a
chill pill" — waiting instead for a materially deeper extreme (target ~20 RSI) than the setup's normal 80/20
trigger before considering re-entry, and even then treating the eventual bounce as lower-conviction ("we're
going to get a bounce, but who knows from where"). Pete's framing of *why*: unattributed news can be
algorithmically read and acted on instantly ("there are robots... that read the news... it can be one word,
one tweet... and the market can sell off 50 handles"), making the move's cause, and therefore its likely
persistence/reversal behavior, unknowable in real time — qualitatively different from a "just got stretched too
far, too fast" mechanical overextension. This is a **third conditioning variable** alongside touch-count and
time-at-extremity: (1) first touch, (2) time-at-extremity, and now (3) whether the extreme was reached during
an identifiable news/headline shock versus ordinary price action — plausibly the most decision-relevant of the
three, since it is the only one the hosts describe as a reason to suspend the setup rather than merely lower
size or wait longer. Directly relevant to RESEARCH_RULES.md 0.18's open news-avoidance research question (there framed
around scheduled releases; this is the unscheduled/headline-shock analogue) — filed here as a candidate
conditioning rule, not yet a hypothesis.

**Addendum (video 41, new) — the same caution generalized beyond FFMA to the whole technical system, and tied
to a rough time constant.** In direct response to a viewer question ("should we treat aggressive moves" around
news), Dave states a general rule, not FFMA-specific: around scheduled data releases (unemployment numbers
named as the example), "I'm always going to give things a while to settle in... 15, 20 minutes before I make
any trades." This matches the ~10-20-minute order of magnitude already logged for the *unrelated*
duration-conditioning rule on FFMA (touch-count/time-at-extremity addendum above) — worth noting as a loose
numerical coincidence, not evidence the two rules share a mechanism, since one is about news settling and the
other is about RSI fake-out risk. Reinforces that "wait some number of minutes after a shock before trusting
technical levels" is a general house rule, not limited to the FFMA setup specifically.

## Catalog entry 3 — Momentum / multi-touch-then-break trade

**Claim** (videos 1, 2, 3): when price tests the same support/resistance level (an EMA, a pivot point, a
prior high/low) multiple times without breaking, then finally breaks through, enter in the direction of the
break with a market order, targeting 2–5 points. Distinguished by the hosts from the FFMA trade (which is a
reversal at an extreme) and the trend/pullback trade (which is a continuation entry at a shallow retracement)
— this is specifically a **breakout-after-repeated-failed-tests** setup.

- **5. Winner/loser**: **not named** — again framed purely as a chart pattern ("it broke, so I get on that
  side"), no stated population who is forced to lose from a level finally giving way (e.g., no stop-cluster,
  no forced-liquidation story, no dealer-hedging story).
- **6. Persistence**: this is close in spirit to Pete's own separately-stated momentum-trade example, which
  he explicitly ties to the market-on-close order-imbalance mechanism (catalog entry 4 below) — i.e., in at
  least one concrete instance in the transcripts, a "multi-touch-then-break" pattern was **directly caused
  by** a real, named institutional mechanism (closing-imbalance order flow), not an unexplained pattern. This
  is a meaningful distinction: the *pattern* (repeated test, then break) may sometimes be the visible surface
  of a real, mechanism-driven event (order imbalance, a scheduled news release, a stop-cluster) and sometimes
  just noise — the hosts do not distinguish between these cases in their own trading rule, which is itself an
  honest limitation to note, not something to paper over.
- **7–8**: fully observable on OHLCV; pattern-shaped as a general rule, but **specific instances may be
  mechanism-driven** (see entry 4).

  **Addendum (video 62, new) — a specific, named instructor's own hit-rate claim for a related setup.** Dave
  previews an upcoming boot-camp segment: "we are going to do the Ken's momo trade, which is about 90% success
  rate if you do it properly." Unverified, self-reported, and offered with the same hedge/escape clause ("if
  you do it properly") already seen throughout this catalog's other performance claims — filed as a further
  instance of the unverified-claims pattern rather than as new mechanism content, and not yet confirmed
  whether "Ken's momo trade" is this entry's own momentum/multi-touch-break setup or a distinct technique not
  yet directly observed (Ken's own segments have not yet appeared in a read transcript).

## Catalog entry 4 — Market-on-close (MOC) order-imbalance mechanism (Pete, ex-NYSE floor broker)

**Claim** (video 1, stated in unusual detail for this corpus — this is the single most rigorous, named-
mechanism explanation in the three videos read so far): large institutional orders are frequently executed
via a three-part schedule (a portion at the open, a portion algorithmically worked through the mid-day, and a
portion specifically targeted at the closing auction) to avoid revealing full order size and to be able to
report involvement "throughout the day" to whoever gave them the order. NYSE floor brokers/traders have
visibility into the *net* closing-auction imbalance from 2:00 PM onward (continuously updating, not fixed),
and the *public* imbalance number is disseminated at 3:50 PM via Bloomberg (a paid feed). This creates
observable, mechanism-driven price moves clustered at 2:00, 3:00, 3:30, and especially 3:50 PM as the
imbalance information reaches progressively wider audiences.

- **1. Participant**: large institutional traders/index-benchmarked funds needing to execute at the close
  (named, specific); NYSE floor brokers/traders with early visibility into the imbalance (named, specific,
  Pete's own former role); the broader market, which only learns the number at 3:50 PM.
- **2–3. Objective/constraint**: institutions must complete large orders without moving the market against
  themselves and must be able to demonstrate involvement throughout the trading day to whoever originated the
  order — a genuine, structurally-forced behavior, not a discretionary choice.
- **5. Winner/loser**: **the clearest, most specific loser-identification anywhere in this catalog so far** —
  whoever is on the other side of the closing-imbalance flow without pricing it in until 3:50 PM, when
  informational asymmetry closes. This maps closely onto this project's own **already-closed** cash-index
  closing-auction convergence candidate (`MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V2.md` §3.1), which was
  downgraded specifically for (a) a weak loser identification and (b) decisive competition-infrastructure
  concerns (requires direct cash-basket access, real-time cost-of-carry, colocation). **This video corpus's
  version of the same mechanism actually has a *crisper* loser than this project's own prior treatment gave
  it credit for** (the specific "who learns the number when" staggered-information structure), but the
  competition-infrastructure objection is unchanged and, if anything, reinforced: Pete's own account confirms
  this information is genuinely proprietary/paid (Bloomberg, $25,000/month) and only available at 3:50 PM to
  the general public — by the time a retail MNQ trader could react to the *public* 3:50 PM number, the
  professionally-informed side (floor brokers, direct Bloomberg subscribers) has already had up to 110 minutes
  of informational lead time.
- **6. Persistence under competition**: **this is already a closed candidate in this project's own research
  history** (§3.1 of the mechanism-discovery map), and nothing in this video's account changes that verdict —
  it sharpens the mechanism story without resolving the competition-infrastructure objection that closed it.
  **Not a new candidate; recorded here as confirmation/cross-reference, not reopened** (RESEARCH_RULES.md 0.22 —
  no new dataset, no new methodology, no new mechanism actually changes; this is the *same* mechanism
  described in more narrative detail by a source who lived it professionally, which is corroborating color,
  not new evidence per 0.22's own standard).
- **7. MNQ-observability**: the *timing clustering* (2:00/3:00/3:30/3:50 PM moves) is observable on owned
  1-minute OHLCV as a pure price/volatility pattern; the *actual imbalance number* driving it is not owned
  and would require a paid subscription (same data-access category as the already-flagged options-dealer
  gamma/pinning candidate, §3.2 of the same document) — not authorized to acquire without a separate,
  explicit scope decision (RESEARCH_RULES.md 0.9's "no new subscriptions without justification").
- **8. Mechanism vs. pattern**: **genuine mechanism**, professionally sourced, internally consistent with
  known market structure (NYSE closing-auction rules are public and well-documented) — the strongest-sourced
  claim in this catalog, even though it does not survive this project's own competition/data-access
  standard for a new trial.

## Catalog entry 5 — "Reversal swing trade": 3-days-same-direction + RSI extreme, with a stated behavioral mechanism (video 6, new)

**Claim**: on a *daily* chart (swing, not intraday), after a stock has closed up (or down) 3 consecutive days
**and** reached RSI ≥80 (or ≤20), anticipate a pullback the following day, expressed via an option (a put
after 3-up-days, a call after 3-down-days) rather than the underlying, specifically to cap risk to the
premium paid. **Explicit rule: do not act on day 1 or day 2 even if RSI is already extreme — day 3 is
required.** This is the same general RSI-extreme-reversal logic as catalog entry 2, but at a daily/swing
horizon instead of intraday, and — unusually for this corpus — **with an explicitly stated behavioral
mechanism**, not just a bare pattern claim: "day one after earnings, everybody jumps in... day two, people
who missed day one get anxious and buy... day three is all the people who are late to the party... that's
usually when you get the pullback." This names a specific participant sequence (early-informed buyers → FOMO
buyers → late/last buyers) and an implicit loser (the day-3, latest, most FOMO-driven buyers, who are also
by construction the ones with the weakest information edge) — **a real, if informal, "named loser" story**,
better than most claims in this catalog on RESEARCH_RULES.md 0.6's own standard, though still far short of a rigorous
academic mechanism (no citation, no data, purely narrative).

- **Relationship to this project's own closed research**: this project's Phase 5 program already tested a
  closely related idea — **Hypothesis E** ("overextension fade," a 10-day-high + 3-consecutive-close daily
  trigger) — clean null. The 3-days-up-plus-RSI≥80 trigger here is similar in spirit (multi-day extension +
  overbought confirmation) but not identical in construction (RSI threshold vs. a rolling-high threshold;
  the video's version is on individual *stocks/earnings reactions*, not MNQ/index futures directly, and is
  explicitly options-based to cap risk rather than a direct short). Given RESEARCH_RULES.md's MNQ-only scope (0.12,
  §1), any eventual hypothesis from this claim would have to be re-expressed on MNQ/NQ itself, which changes
  the participant story (index futures don't have "day 1/2/3 post-earnings" the way a single stock does) —
  **this claim may not transplant to MNQ at all**, a real, honest limitation to weigh once/if this reaches
  hypothesis construction, not a reason to discard the note now.
- **Staleness gate (0.7)**: multi-day overextension-then-reversal (individual equities, post-earnings) has
  real academic proximity to well-documented short-term reversal literature (Jegadeesh 1990, Lehmann 1990) —
  elevated, not reduced, skepticism warranted precisely because the underlying idea is well-known.

## Catalog entry 6 — Market-on-close mechanism, refined: momentum-of-the-break, not blind imbalance-following

**New nuance from video 6, refining catalog entry 4**: Pete explicitly describes a case where the *stated*
closing-imbalance side (a large sell imbalance) was followed by the market moving in the *opposite*
direction, and states the actual trading rule is **"we're following the market's momentum and not
necessarily the imbalance"** — i.e., the practical rule is to trade the direction of the 3:50 PM break itself
(whichever way price actually moves once the imbalance becomes public), not to pre-position based on the
announced imbalance direction. This is an important, honest refinement: it means the *tradeable* signal, as
actually practiced, is a **momentum/breakout signal timed to a known news-release clock (3:50 PM)**, not a
direct bet on the imbalance sign — closer to this catalog's entry 3 (momentum/multi-touch-break) than to a
pure order-flow-prediction mechanism. Does not change entry 4's disposition (already-closed candidate, not
reopened) but sharpens what, if anything, would ever be MNQ-testable here: **the observable, testable part is
"does price show a directional move around 3:50 PM ET that persists," a pure timing/momentum question
answerable on owned OHLCV data without needing the actual (unowned, paid) imbalance feed at all** — worth
remembering if a scheduled-intraday-event-clustering angle is ever developed, though this is not proposed as
a hypothesis here.

**Addendum (videos 30, 34, 35) — the same imbalance-vs.-implied-move mechanism, applied to the market OPEN
instead of the close, now stated as a generalizable heuristic across three separate sessions.** Pete describes
a specific tradeable comparison he makes from the NYSE floor each morning: compare the **notional dollar size
of the pre-open buy/sell imbalance** to the **size of the price gap already implied by where futures are
trading pre-market**. His stated rule of thumb: a given number of index handles requires a roughly
proportional notional-dollar imbalance to be sustained at the open (e.g., "$300 million to buy" was, in his
account, roughly consistent with a 30-handle gap); if the disclosed imbalance is **smaller** than what the
pre-market gap implies, the open likely fails to hold and reverts; if **larger**, the move likely continues
or extends. He states explicitly this is "a significant edge... on the orb trade" — i.e., this is offered as
a real, usable input to the same opening-range-breakout setup already catalogued as a lighter-touch item
below, not a separate trade in itself. Structurally, this is the **same mechanism family as entries 4/6**
(institutional order-imbalance flow at a scheduled aggregation point) applied to the open rather than the
close — a fourth periodicity for the same family (daily close, month-end, quarter-end, quarterly rebalance,
now the daily open), reinforcing that this is one recurring mechanism type appearing under many labels.
**Not separately pursued**: (a) the underlying imbalance-size data is a paid, floor-specific feed this project
does not have and has no plan to acquire (same category as the already-flagged blocked/paywalled data
sources); (b) even if it were owned, the disclosed heuristic ("compare imbalance size to implied gap size") is
qualitative as stated, not yet a precise, falsifiable rule. Filed for completeness since it recurred
independently, with matching mechanics, across three separate sessions — the strongest same-source repetition
of any single non-technical-analysis claim in this catalog so far.

**Addendum (video 42, new) — a fifth periodicity for the same institutional-order-imbalance family: options
expiration.** Pete's live floor commentary describes the same broad mechanism (large, floor-visible order
imbalances driving short-term flow) recurring around a monthly options-expiration morning: "a lot of the price
action this morning was option expiration... we had $2.7 billion for sale early this morning and then ended
up pairing off and ended up flipping to the buy side... there is a lot of flow going on." Same
institutional-order-imbalance family as entries 4/6/10/13 (now six distinct periodicities: daily close,
month-end, quarter-end, quarterly index rebalance, daily open, and now monthly options expiration) — not a
new mechanism, filed as further corroboration that this is one recurring structural phenomenon recognized
across many labels, still not independently pursuable without the same paid floor-order-flow data already
flagged as unavailable.

**Addendum (video 49, new) — by far the most mechanistically detailed, quantified version of this entire
family, applied to the opening bell rather than the close.** Pete gives a real-time worked example rather than
a general description: pre-market showed the S&P up 33 handles; he states a specific, experience-based
conversion rate ("I know what 33 handles on the S&P is worth. It's about worth about 400 million notional
dollar value"); the actual pre-open notional imbalance disseminated for the opening auction was $600 million
to buy; because $600M exceeds the ~$400M "already priced in" by the pre-market handle level, he predicted
*additional* upward pressure at the open beyond the pre-market level — which is exactly what happened. He
states the general rule explicitly: if the disclosed opening imbalance exceeds what the pre-market level
already implies, the open gets an extra push in that direction; if it falls short, the market "opens and
fades" back toward pre-market levels. This is the same imbalance-vs.-implied-move logic already logged for
the close (entries 4/6) and the open (video 30/34/35 addendum), but for the first time given an actual
dollar-to-handle conversion ratio (~$12.1M notional per S&P handle) rather than only a qualitative
comparison. **Addendum (video 80, new) — the first genuinely mixed/ambiguous real-time outcome logged for this mechanism,
a useful corrective after many consecutive "correctly predicted" tellings.** Pete's live call: market up 60
handles pre-market, only $200M disclosed to buy against an estimated $800M-1B needed, so "I would put out a
little bit of a short pre-market and then cover in a tight fashion... there are extenuating circumstances."
Dave shorted small in an eval account on the call. What followed was genuinely ambiguous, not a clean
confirmation: the market initially moved against the short ("Peter said the fade is not a fade, it's going
higher, it worked early"), prompting Dave to cover most of the position at a loss/small gain, and a second,
smaller attempted fade later in the session was explicitly characterized by both Dave and Pete as a wash
("it was a no trade... nobody made any money"). This is worth logging specifically because every prior
real-time example of this mechanism in this catalog (videos 49, 56, 57, 62, 63, 68, 74) was framed as a
correct prediction — this is the first case read where the outcome was mixed/uncertain even by the
participants' own account, a useful check against this catalog inadvertently over-representing the
mechanism's apparent hit rate by selective reporting in the source material itself (RESEARCH_RULES.md 0.7's
staleness/confirmation-bias checks).

**Addendum (video 81, new) — a second consecutive session with an explicitly stated failed outcome, the day
immediately following video 80's mixed result.** Pete again called an opening short based on insufficient
disclosed imbalance ($120M-200M against an estimated ~$2B needed to sustain a ~100-handle pre-market gap up);
Dave took a small short in an eval account. This time the outcome was unambiguous and negative: "that trade
did not work right out of the gate, that's for sure," and later, explicitly: "fading the opening did not work
in any way, shape or form. Losing proposition. That's why we only did it in our eval[s]." Combined with video
80's mixed/ambiguous outcome the prior session, this is now **two consecutive real-time failures** for this
mechanism immediately following a long run of "correctly predicted" tellings — a meaningfully stronger version
of the same corrective already logged: whatever this mechanism's real-world validity, its actual recent
real-time hit rate in this source's own hands is materially worse than the earlier, heavily-confirmatory
tellings (videos 49, 56, 57, 62, 63, 68, 74) would suggest on their own, reinforcing RESEARCH_RULES.md 0.7's
staleness/confirmation-bias caution rather than the mechanism's own confident framing.

**Addendum (video 89, new) — a third instance of a poor real-time outcome, immediately characterized as a
failure before ultimately proving directionally correct only after an initially painful move against the
position.** Pete's opening call again argued for insufficient imbalance to sustain the pre-market gap; Dave's
immediate reaction once the market opened: "Peter's trade did not work at all. Matter of fact, it was pretty
bad." Only later, after the position had already moved against the room, did Dave concede "I guess Pete's
trade worked. It's just the first 10 minutes were painful." Filed as further corroboration of the pattern
established in videos 80-81 (this mechanism's real-time hit rate, at least across this stretch of the corpus,
is materially worse and messier than the earlier confirmatory tellings alone would suggest) — no further
addenda planned for this specific thread unless a qualitatively new outcome type appears.

**Addendum (video 74, new) — a seventh telling, this time framed as a range rather than a point estimate.**
Pete: "for every $400 [million] to buy or sell is equivalent to about 10, 15 handles on the S&P" (implying
~$27-40M/handle), worked through with two fresh hypotheticals (a 20-handle pre-market gap needing ~$800M to
confirm; a 40-handle gap needing ~$1.2B). Sits within the already-established ~$12M-$47.5M/handle range this
catalog has tracked across six prior tellings — filed as further corroboration of the existing precision-
inflation concern (RESEARCH_RULES.md 0.7), not a new data point requiring separate discussion; notable only in that
this is the first time the source itself frames the conversion as a range ("10, 15 handles") rather than a
single confident number.

**Addendum (video 68, new) — a further live example with a dollar-per-handle data point that is a substantial
outlier from every previous telling.** Pete reports the opening imbalance as "$475 million to buy... that's
the first threshold, enough to make it actually move. That's equivalent to 10 handles on the spy." That
implies **~$47.5M/handle** — roughly double even the higher of the two previously-clustered bands (~$25M,
videos 56/57) and about 4x the lower band (~$12.1M, video 49), and well outside the "middle ground" values
from videos 62/63 (~$18-23M/handle). This is now the widest single outlier in a set of dollar-per-handle
figures already flagged as internally inconsistent, further reinforcing (not resolving) the threshold-
artifact/precision-inflation concern already logged for this mechanism (RESEARCH_RULES.md 0.7): six tellings now span
roughly $12M to $47.5M per handle, a nearly 4x range, from the same source describing what is presented each
time as a precise, calculable constant.

**Addendum (video 62, new) — a further live, correctly-predicting real-time example of the same opening-bell
version of the mechanism, with a dollar-per-handle data point that sits between the two previously-clustered
bands.** Pre-market down 44 handles; Pete reports the disclosed opening imbalance as only "$50 million" then
updates it to "$66 million... a nothing burger," and states "you would need about 800 million to a billion
dollars for sale" to justify the full pre-market gap holding at the open. Because the actual imbalance was
roughly 1-2% of that threshold, he predicted the open would "probably pop off" the pre-market low rather than
hold it — and it did (a ~14-handle rally off the pre-market low was observed live before the cash open even
occurred). Implied conversion rate here (~$800M-1B needed for 44 handles, i.e. ~$18-23M/handle) sits between
the ~$12.1M/handle (video 49) and ~$25M/handle (video 56/57) bands already flagged as internally inconsistent
— neither resolving nor worsening that rigor concern, just adding a fifth data point in between. Otherwise
this is the same mechanism, same qualitative logic, and a fourth separate session in which the live prediction
played out correctly (after videos 49, 56, 57).

**Also new and highly relevant to RESEARCH_RULES.md 0.16's execution-algorithm mechanism-type row**: Pete
describes, from direct institutional experience, how a large order is actually split across a trading day —
"if I was an institutional guy... I'd put 200,000 to buy on the bell on the open... I'd put 400,000 in an algo
from 10 o'clock to 2 o'clock and then I would put 400,000 to buy market on close... so I could go back to my
customer and tell him I was involved everywhere the stock went all day" — an explicit, named description of
open/VWAP-or-TWAP-style midday execution/close order-splitting, offered as the reason institutional clients
get filled throughout the day rather than in one block. He also states explicitly when this specific edge
stops applying: "once that trade is over, once all the stocks have opened... then the market can do what it's
going to do... you've got to revert to technical analysis" — i.e., the opening-imbalance edge is explicitly
scoped to the first 5-8 minutes after the bell, not an all-day signal. Still not independently pursuable by
this project without the same paid floor-order-flow/imbalance data already flagged as unavailable (0.3's
paywalled-data-source protocol), but this is the single best-sourced, most mechanistically complete
description of institutional execution practice anywhere in this catalog so far — worth citing specifically
if this project ever revisits execution-algorithm mechanisms (0.16's table) as a discovery source.

**Addendum (videos 56/57, new) — a genuine internal inconsistency in the mechanism's own stated conversion
constant, worth flagging explicitly as a rigor concern.** Pete restates the same opening-imbalance mechanism
live, twice more, with fully worked real-time examples that both played out correctly (video 56: down 91
handles pre-market, only ~$250-300M for sale against a stated ~$1.4B needed, correctly predicting a bounce;
video 57: down 65 handles, ~$1M for sale against a stated ~$1.2-1.4B needed, again correctly predicting a
pop). But the stated conversion rate itself is different from the video-49 telling: here Pete states "for
every $250 million to buy or sell, it's equivalent to about 10 handles on the spy" — roughly **$25M notional
per S&P handle**, about double the ~$12.1M-per-handle rate implied by video 49's "33 handles... worth about
400 million." Both individual predictions happened to play out correctly on the day, so this is not evidence
the underlying mechanism is false, but a claimed "precise, experience-based" constant that varies by roughly
2x across different tellings by the same source is a real, concrete instance of the threshold-artifact/
precision-inflation concern RESEARCH_RULES.md 0.7's bias checklist already asks this project to watch for — this
mechanism is better understood as "directionally informative, roughly calibrated" than as a precise, stable
numerical relationship, if it is ever taken further than Discovery-phase cataloging.

**Further addendum (video 58, new) — a third, differently-worded telling, closer to video 49's rate than to
video 56/57's.** Pete restates the constant a third way: "for every 10 handles in the S&P movement, you've
got to have 100 to 150 million dollars of notional dollars to take it up there" — i.e., **$10-15M per
handle**, close to video 49's ~$12.1M/handle and roughly half of video 56/57's ~$25M/handle. So across four
tellings by the same source, the implied per-handle conversion has now been given as approximately $12.1M,
$25M, $25M, and $10-15M — clustering into two different bands rather than one stable number. This reinforces
rather than resolves the rigor concern above: whatever this mechanism's real-world basis, its own proponent
does not state it with the numerical consistency the confident framing ("I've worked out these numbers,"
"metrics that I've developed for years") would suggest. Also new in video 58: Pete states the same
imbalance-dissemination logic applies to **every trading day's close, not only MSCI rebalance days** — "the
same thing happens on the closing bell... orders come in at 2:00, updated every 5 seconds... that's why the
market does something big at 2:00, something big at 3:00, something big at 3:50" — generalizing the specific
intraday pivot-times claim already logged for the MSCI rebalance (video 53's addendum) into a claimed
*daily* pattern, not a special, rare-event-only one. And a concrete data-access cost figure for anyone who
might someday want to verify this independently: Pete states a Bloomberg terminal (needed to see the actual
disseminated imbalance order flow) costs "about $25,000 a month" — filed alongside this project's other
paywalled/costly-data notes (RESEARCH_RULES.md 0.3/0.9) as a specific price point, not a recommendation to acquire it.

**Addendum (video 53, new) — a seventh periodicity, the MSCI global index rebalance, with specific intraday
pivot times given for the first time.** Pete describes the mechanism in more structural detail than the
previously-logged quarterly S&P/Russell rebalance mention: the MSCI is "the largest index in the world,"
~7,500 stocks, rebalanced based on each stock's target index weight versus its current one, producing "7.5
billion to buy, 7 billion to sell" — net-neutral in aggregate but not stock-by-stock, so individual names (and
the indexes/futures tracking them) can show a real directional bias depending on the valuation-driven
reweighting. Distinctively, Pete names **specific clock times when this flow is expected to hit**: "2:00,
3:00, 3:50 are pivotal times to see the market make its move," tied to when index funds actually execute their
rebalancing trades, not just "near the close" as the daily-MOC version of this family states. Same
institutional-order-imbalance family as entries 4/6/10/13 and the video-42/49 addenda (now seven distinct
periodicities: daily close, month-end, quarter-end, quarterly index rebalance, daily open, monthly options
expiration, and now a less-frequent global-index rebalance) — not a new mechanism, but the most precise
intraday timing given yet for any member of this family, worth keeping if this recurring theme is ever
formalized into a testable hypothesis (a specific, checkable prediction: elevated realized volatility/volume
in MNQ around 2:00/3:00/3:50 PM ET on stated MSCI rebalance dates, a small, dateable event calendar unlike the
still-blocked CPI/NFP dates).

## Catalog entry 7 — "Five Commandments" risk-management rule set (video 4, explicit, named, consistent with videos 1–3's scattered mentions)

Stated as a named, packaged rule set ("Dave's five commandments of day trading"), directly relevant to
RESEARCH_RULES.md 0.18's winning-trade-management question and to 0.2's general trade-management research area:

1. **Daily goal + stop when hit.** Set a specific daily profit goal in advance; stop trading entirely once
   hit (or close to it) — do not keep trading "for more."
2. **Stop order on every trade, no exceptions** (already covered, catalog entries 1–4's fixed-point stops).
3. **Never average into a losing position** ("recipe for disaster" — stated as the single most common
   account-blowing mistake the hosts claim to have seen).
4. **Stop trading after 3 consecutive max-loss trades in a day** (a stated, specific circuit-breaker —
   directly relevant to RESEARCH_RULES.md 0.1's "no martingale, no revenge sizing" rule, which this independently
   corroborates from a practitioner-discipline angle rather than a statistical one).
5. **Take partial profit immediately at the first target, then move the stop to breakeven on the remainder**
   (already covered in catalog entries 1–2, restated here as a named commandment rather than an incidental
   habit — raises its evidentiary weight slightly, since it is explicitly taught as a rule, not just something
   that happened to occur in specific trade examples).

**Assessment**: this is psychology/discipline guidance, not a market mechanism — RESEARCH_RULES.md 0.6's "name the
loser" framework doesn't apply to a risk-management rule the way it applies to an entry signal. Rules 1, 3,
and 4 are consistent with, and independently corroborate (from a different, practitioner-experience angle),
this project's own existing §0.1 risk discipline (no martingale/revenge sizing) — not new information, but a
point of agreement worth recording. Rule 5 (partial-profit-then-breakeven) is the one component of this set
that is a genuine, testable trade-*management* claim (as opposed to a position-*sizing* discipline) and is
the most directly relevant item here to RESEARCH_RULES.md 0.18's "winning-trade-management... adopt a rule only if a
statistically defensible improvement is demonstrated" question — **not tested here, flagged for when this
project reaches trade-management research on any validated entry mechanism** (0.2 already requires this to
be "tested head-to-head, not assumed," regardless of source).

**Addendum (video 14, Pete's independent retelling of the same "five secrets")**: gives rule 5 more granular
structure than video 4 did — scale out in stages as a winner extends (e.g., sell a fraction at the first
target and move stop to breakeven, sell an additional fraction at a further level and lock in a partial gain,
then trail the remainder), rather than a single partial-off-then-breakeven step. Same underlying claim, more
detail on the staging; still not tested, still flagged for future trade-management research, not elevated to
a separate entry since it's the same rule retold by the second host independently — itself a data point for
"stable and consistently described across hosts/sessions" per this file's own repetition-tracking discipline (see reading-progress file intro), not new evidentiary weight beyond that.

## Catalog entry 8 — Session-timing and execution-discipline refinements (video 5, "boot camp day 1")

Several new, specific procedural rules, none of them mechanism claims (no named loser applies), but worth
recording precisely since they refine/quantify entries already in this catalog and are directly relevant to
RESEARCH_RULES.md 0.18's flagged research questions:

- **"Do not trade during lunch" (~11:30 AM–12:30 PM ET), explicitly because of near-zero volume.** A specific,
  named session-timing rule distinct from anything cataloged so far — potentially relevant to a future
  session-dynamics mechanism investigation (0.16's table lists "session dynamics" as a legitimate mechanism
  type with its own natural timeframe), though as stated here it is a discretionary habit, not a mechanism
  claim with a named counterparty.
- **Trend trade entry sizing made precise**: enter 1/3 of the position on the 9-EMA touch, 2/3 on the 15-EMA
  touch (previously only vaguely described as "enter on the nine, then the fifteen"). This is the *one*
  explicitly named exception to the "never average into a trade" rule (catalog entry 7's Commandment #3) —
  worth remembering if entry 1 (EMA trend/pullback) is ever operationalized precisely.
- **"Do not watch your P&L while in a trade"** — a psychological-discipline rule (avoid the urge to exit a
  large winning trend trade too early out of anxiety), not a market mechanism.
- **Scotty's ORB mechanics, described in more technical depth than earlier videos**: a custom-built study
  that, once an opening-range breakout occurs, computes R-multiple profit targets (1R, 2R, 3R, 4R, 5R,
  measured from the range's own size) and explicitly frames the trade sequence as **"Momo out [ride the
  initial breakout momentum] → see money, take money [partial profit at 1R] → retest [wait for price to
  retest the broken range] → go [re-enter/hold for continuation]."** This is a more precise, three-stage
  operationalization of the momentum/breakout family (catalog entry 3) than previously captured — if a
  breakout-continuation hypothesis is ever developed, this retest-confirmation structure is the more specific
  version to test, not a naive "breakout, then chase" rule.
- **Scotty's personal Fibonacci-zone overlay method** (drawing supply/demand zones from wicks, then applying
  Fibonacci retracement *and extension* levels — not just the standard 0–100% range — inside those zones,
  looking for rejections at the negative/beyond-100% extension levels) — an idiosyncratic, self-referential
  technique ("I fib my zones... this is how I've learned to trade") with no stated mechanism beyond
  "these are levels a lot of traders watch." Filed as color, not a candidate, absent a more specific,
  falsifiable operationalization than currently given.

## Catalog entry 9 — Ken's statistical/psychological framework (video 5 continued) — corroborating, not a new mechanism claim

A different presenter (Ken, stated background in psychology/statistics) gave an unusually rigorous, internally
consistent explanation of hit-rate vs. risk-to-reward mathematics (the coin-flip-with-a-known-edge thought
experiment; "you only need a slight edge, combined with a risk-to-reward that doesn't let losers outweigh
winners"; the explicit instruction to journal every trade into a rolling 20-trade data set specifically to
get a *statistically meaningful*, not anecdotal, hit-rate estimate) and repeatedly, explicitly stated that
**individual trade outcomes are irreducibly random and that no participant — human, AI, or otherwise — can
predict where thousands of instruments driven by millions of participants will move next; the only
controllable variable is one's own rule-following behavior.** This is **not a market-mechanism claim** (no
loser is named; the entire framing is "treat this as a repeatable system with a known edge, like a casino,"
which presupposes an edge already exists rather than explaining why one would) — it is a discipline/statistics
framework, and a well-reasoned one, that **corroborates rather than adds to** this project's own existing
methodological commitments (effective-sample-size discipline, `binHR`, journaling-equivalent variant-budget
logging) from an independent, practitioner-education angle. Recorded for completeness, not as a new candidate.

## Catalog entry 10 — MOC "house money only" rule and trade-copier/account-multiplication tooling (video 5, end-of-day)

Two closing items from video 5, neither a new market mechanism:

- **"Only trade the 3:50 PM MOC move with money already banked that day, never with risk capital on a flat or
  red day."** A risk-management refinement specific to the already-catalogued (and already-closed, per entry
  4/6) MOC mechanism — narrows *when* the hosts themselves are willing to act on it, not a new mechanism claim.
- **Trade-copier / multi-account order-replication tooling** (Scotty and Kevin experimenting with software
  that mirrors one account's orders across several funded prop accounts simultaneously). This is a scaling/
  automation mechanism, not a market mechanism — directly analogous to RESEARCH_RULES.md 0.17's Capacity Validation
  Requirement (added v15.8): multiplying *account count* via a copier is the same category of claim as
  multiplying *contract count* — "scaling is not a substitute for an edge," and a copier that faithfully
  replicates an edge-less system just loses money faster across more accounts. Recorded for completeness,
  not a candidate.

## Catalog entry 11 — "Stale insider-buy headline" skepticism (video 8, new)

**Claim**: when a headline reports a large insider or investor purchase (e.g., "Elon bought $1B of Tesla stock"), the purchase itself often already happened (sometimes weeks earlier, disclosed on a lag), so retail chasing the headline is buying into FOMO from *already-stale* information, not genuine new news — explicitly framed as **"more an opportunity to short it... because it's where everybody's pumping it up"** rather than a reason to buy. This has a real, nameable structural basis (SEC Form 4 insider-transaction disclosure deadlines genuinely lag the actual trade by up to two business days, and larger 13D-type disclosures can lag further), and a plausible loser (retail traders who treat a lagged disclosure as live, actionable information). It is conceptually adjacent to catalog entry 5's "day-3 FOMO buyer" story — both describe late, information-disadvantaged chasers as the losing side — but the trigger here is a specific, dateable, structurally-lagged public disclosure rather than pure price/RSI extension. Filed as a distinct claim; not pursued further here (individual-stock-specific, not MNQ-observable directly).

## Catalog entry 12 — "Sell Rosh Hashanah, buy back Yom Kippur" calendar effect (video 12, new)

**Claim** (Pete): an old Wall Street trading-desk adage — short the market before Rosh Hashanah (Jewish New
Year), cover/buy back after Yom Kippur (~10 days later) — stated as "historically it actually works... this
trade has worked more times than not," attributed informally to Jewish market participants "purging
themselves or their belongings" (paying off debts/selling positions) around the High Holidays.

- **5. Winner/loser**: **no real structural mechanism** — this is pure market folklore/anecdote, not a
  stated forced-flow story. No named population is structurally required to sell in this window the way,
  e.g., index-rebalance funds are (catalog entries 4/6/10).
- **6/7. Persistence, testability**: even taking the claim at face value, this is a **once-per-year event**.
  Over this project's entire 6-year owned corpus (2020–2025), that is at most 6 occurrences; over the
  2020–2023 development block specifically, at most 4. This is a far more severe power problem than
  Hypothesis F's own already-disclosed n=31 FOMC-event limitation, or the still-blocked pooled-FOMC+CPI+NFP
  candidate (`MNQ_EDGE_DISCOVERY_PHASE_SURVEY.md` Category 6) — 4 events cannot support any statistical test
  this project's standards would accept, regardless of data availability. **Not pursued, not because the data
  is blocked, but because the event frequency itself is fatally low** — a different, and in this case
  decisive, disqualifying reason than the data-access blockers logged elsewhere in this project.
- **8. Mechanism vs. pattern**: pure pattern/anecdote, explicitly folkloric in its own telling ("old Wall
  Street adage"). Fails the staleness gate doubly: it is both a well-known, decades-old public saying *and*
  structurally untestable at this project's sample-size standards. Recorded for completeness; disposition is
  clear-cut rejection, not "blocked" — this is the rare case where the reason is the event's own irreducible
  rarity, not access to data.

## Catalog entry 13 — Quarter-end "window dressing" institutional buying-pressure claim (video 13, new)

**Claim** (Pete, live commentary near end of Q3/start of Q4): near the end of a quarter that has been
strongly up, expect continued or additional buying pressure into the close because institutional portfolio
managers ("hedge fund guys") buy into strength "to have their P&L profit and loss look really good" for
end-of-quarter client-facing reporting — the classic "window dressing" effect. Distinguished explicitly from
a *sell-off* into quarter-end (which the hosts say they'd otherwise expect after a big up move, but don't,
specifically because of this effect).

- **1. Participant / 2. objective / 3. constraint**: institutional portfolio/fund managers, motivated by how
  their holdings will look on a client-facing statement at the reporting date; the "constraint" is
  reputational/business (client retention, career risk), not a regulatory or margin requirement — weaker than
  a forced-seller mechanism but still a real, well-documented, named participant and motive (window dressing
  is a long-established academic finance finding, e.g. studied around fund turnover near quarter-ends).
- **4. Resulting behavior claimed**: incremental buying pressure in strong stocks/indices concentrated near
  quarter-end, on top of whatever trend already exists — an amplification claim, not a standalone directional
  signal (the hosts frame it as "why we're not seeing a pullback we might otherwise expect," not as its own
  entry trigger).
- **5. Winner/loser**: the named loser is diffuse — anyone on the other side of the incremental buying (a
  short, or a seller who exits before the window-dressing flow arrives). Weaker loser story than MOC (entries
  4/6), but has a real, independently-documented literature base outside this source, unlike entry 1's generic
  "trend-fighters."
- **6. Persistence under competition**: this is one of the most well-known, widely-cited calendar effects in
  finance — a strong staleness-gate concern (RESEARCH_RULES.md 0.7). If real and exploitable, it would very likely
  already be arbitraged away by institutions with far better information about their own peers' rebalancing
  flows than this project could obtain from OHLCV alone.
- **7. MNQ-observability**: same event-frequency concern as entries 4/6/10 and, more severely, entry 12 —
  quarter-end is a **4-times-a-year event** (quarterly, not monthly), giving at most ~24 occurrences across the
  full 2020–2025 corpus and ~16 in the 2020–2023 development block — thin, though less fatally thin than
  entry 12's once-a-year Rosh Hashanah claim. Conceptually the same institutional-order-imbalance mechanism
  family already covered by entries 4/6 (daily MOC) and 10 (already-closed candidate) and the video-10 note on
  quarterly S&P rebalancing — this is arguably a fourth restatement of the same underlying family at a
  different periodicity, not a fully independent claim.
- **8. Mechanism vs. pattern**: real mechanism, well short of MNQ-testable at this project's sample-size
  standards, and already substantially covered by the closed candidate this project logged for entries 4/6/10.
  **Not pursued as a distinct hypothesis** — filed as further corroboration that the institutional-flow-driven
  closing/period-end mechanism family recurs under many labels (daily close, month-end, quarter-end, quarterly
  index rebalance) without changing that family's already-determined disposition.

**Addendum (video 25) — same story, applied to fiscal/calendar-year-end book closing, not just quarter-end.**
Pete's fuller version of this narrative: hedge funds, mutual funds, and fixed-end funds "close their books" at
month- and fiscal-year-ends (explicitly named: end of October, end of November), and a fund already up double
digits for the year has a career/reputational incentive *not* to keep risk on into a choppy period, producing
selling/rotation pressure distinct from (in fact opposite in sign to) the buying-pressure version of entry 13.
Same participant and motive (portfolio managers optimizing how their book looks at a reporting date), just the
sign and the specific calendar trigger differ (buy-side window dressing near a strong quarter-end vs.
sell-side de-risking/profit-protection near a fiscal-year-end) — reinforces that this is a broad, flexible
narrative capable of explaining price action in either direction depending on which reporting date is nearest,
which is itself a mild staleness/just-so-story concern (0.7) worth remembering if this family is ever
revisited: the story is stated post-hoc to fit whatever the market just did, in both directions, across at
least four different tellings (video 13, 14, and now two variants in videos 24/25) — not evidence against a
real underlying effect, but a reason for extra skepticism about how much explanatory work "it's window
dressing" is actually doing versus being a flexible narrative fitted after the fact.

**Addendum (video 39, new) — a fifth telling, generalizing the family to "fresh-money" calendar narratives at
the *start* of a period rather than the end.** On the first trading day of a new year, Pete attributes a
400+ point Dow rally partly to "fresh money coming into the market" at the start of the year — the same
institutional-flow-timing story as entries 13's window dressing, just inverted in calendar position (new-year
inflows vs. quarter/year-end positioning) and, notably, **offered with explicit host skepticism this time**:
in the same segment Pete says of a related seasonality claim (the "January effect") "I'm not a big fan of
that... because we're in a new world," directly voicing the staleness-gate concern this catalog has already
raised independently about this narrative family. This is now the fifth distinct telling of "institutional
calendar-driven flow explains today's move" across videos 13, 14, 24, 25, and 39 — reinforcing rather than
changing the existing disposition (real, well-documented mechanism family; already substantially covered by
entries 4/6/10; not pursued as its own hypothesis), and adding a data point that even the source's own hosts
apply this narrative inconsistently/skeptically rather than as a settled rule.

**Addendum (video 83, new) — a sixth telling, this time with the most extreme quantified example in the
catalog and an explicit account of window dressing *overriding* a much larger opposing disclosed imbalance.**
Pete, describing the prior Friday (quarter-end): "we had 12 billion for sale. Largest sell imbalance I've ever
seen in my career... it never really broke... we ended up going up as high as 87 handles after the close."
His explanation ties directly to entry 13's mechanism: funds are "judged and graded off their P&L... mark to
market... if they close out the month and they're long these stocks, the higher they are, the better their
P&L looks," so despite the largest sell-side imbalance Pete had personally ever disclosed on this show, enough
buy-side window-dressing flow arrived late in the session to reverse the imbalance's implied direction
entirely. This is the single most extreme illustration yet of window dressing as a claimed override mechanism
— worth noting because it makes the same staleness/just-so-story concern sharper, not weaker: a narrative
flexible enough to explain both a rally in line with a large buy imbalance *and* a rally against the single
largest sell imbalance this source has ever reported explains too much to be easily falsified from anecdote
alone, reinforcing why this family remains filed as corroboration, not pursued as its own hypothesis.

## Catalog entry 14 — Execution-method claim: limit orders used ~90% of the time on futures (video 13, new)

**Claim** (Dave, direct answer to a viewer question): "You always use limit orders on futures... 90% of the
time we are using futures[,] limit orders on futures." This is a concrete, falsifiable-in-principle statement
about **execution method** (RESEARCH_RULES.md 0.4), not a market mechanism — it says how the hosts enter, not why
price should move. Notable because it sits in tension with catalog entry 2's FFMA rule, which explicitly calls
for a **market order** on the first reversal candle — meaning the 90% figure is an aggregate across their
whole trade mix (most setups are resting-limit entries at pre-identified levels: EMA touches, pivot points,
Fibonacci levels), with market orders reserved specifically for the FFMA setup's "get in immediately" case.
Recorded as a data point for a future Phase 7 execution-method study (which order type actually nets better
after realistic slippage/fill modeling, RESEARCH_RULES.md 0.4) — not itself a mechanism claim, no loser to name, nothing to test yet in Discovery phase.

## Catalog entry 15 — "Turn and burn" dual-account volatility straddle around scheduled news (video 17, new — most operationally detailed version of a previously lighter-touch claim)

**Claim** (Dave, live, walked through mechanically in real time ahead of a Michigan Consumer Sentiment release):
around a known scheduled high-impact release, open two separate small prop-firm evaluation accounts
(cost ~$18-37 each). At a precise pre-announcement instant (T-minus ~20-30 seconds), send a market order to
**buy N contracts in account A and simultaneously short N contracts in account B** (the video uses 10 ES
contracts per side). In whichever account moves favorably, a resting order takes profit at a fixed distance
(6.25 points in the example, ≈$3,025 on 10 ES contracts) — enough to instantly satisfy that evaluation
account's entire funding-qualification target in one trade. The other account is capped by the evaluation
account's own **hard max-loss rule** ($2,000 in the example), so the downside on the "wrong" side is bounded
by the prop firm's own risk rule, not by the trader's own stop-placement choice. Explicitly justified by the
hosts' own stated track record ("we know by journaling thousands of trades that it works more often than it
doesn't") that scheduled high-impact releases reliably produce a big enough one-directional move to hit the
profit target on at least one side before the loss cap is hit on the other — i.e., a bet on **post-release
volatility expansion**, direction-agnostic, not a bet on which way the number surprises.

- **1. Participant / 2. objective**: not a claim about who else in the market loses — this is a **structural
  arbitrage of prop-firm evaluation-account economics**, not a market-mechanism claim in RESEARCH_RULES.md 0.6's
  sense. The "edge" being claimed has two separable components: (a) a market claim — scheduled high-impact
  news reliably produces a move exceeding some threshold shortly after release — and (b) an account-structuring
  claim — because evaluation accounts are cheap and disposable and have a firm-defined (not self-chosen) max
  loss, a symmetric long/short bet is a favorable-asymmetry wager on (a) being true, since the "cost" of being
  wrong is capped at a small, known, sunk amount ($18-37 plus, at most, the account's max-loss threshold before
  it auto-liquidates) while the payoff (a fully qualified funded account) is disproportionately large relative
  to that cost.
- **4. Resulting behavior claimed**: realized volatility in the minute(s) immediately following a scheduled
  high-impact release exceeds, often enough to be worth betting on, the round-trip cost of a symmetric
  long/short bet placed just before the release.
- **5. Winner/loser**: no counterparty is named in the market-mechanism sense — this claim does not assert
  someone else structurally loses when this trade wins; it asserts a **statistical property of post-news
  volatility** (a real, well-studied phenomenon in market microstructure literature generally, distinct from a
  directional edge). The closer analogy in this project's own vocabulary is a **volatility/regime claim**
  (0.16's macro/scheduled-event row), not an order-flow-imbalance claim like entries 4/6/13.
- **6. Persistence under competition / staleness gate**: post-scheduled-announcement volatility expansion is
  extremely well documented and extremely well arbitraged by professional volatility traders and market
  makers with vastly better information (options-implied vol term structure, order-book depth) than this
  project could reconstruct from 1-minute OHLCV alone — a strong staleness-gate concern. The genuinely
  interesting, MNQ-testable question this claim reduces to is narrow and falsifiable on **owned data alone,
  independent of any prop-firm account mechanics**: *does MNQ's realized 1-minute-bar range in the minutes
  immediately following known, dateable high-impact scheduled releases (FOMC decisions, which are NOT blocked —
  the Fed's own publicly-dateable release calendar requires no paywalled source, unlike the still-blocked
  CPI/NFP calendar per `MNQ_EDGE_DISCOVERY_PHASE_SURVEY.md` Category 6) exceed a round-trip-cost-adjusted
  threshold often enough to make a symmetric straddle profitable net of realistic slippage on both legs?* This
  is a volatility-expansion hypothesis, testable independent of the prop-firm-specific account-economics
  wrapper described in the video, and independent of the still-blocked CPI/NFP date-calendar problem for at
  least the FOMC subset of releases.
- **7. MNQ-observability**: the underlying volatility claim is directly testable on owned 1-minute OHLCV around
  FOMC dates (a small, known, unblocked event list, unlike Category 6's pooled CPI+NFP+FOMC candidate). The
  **account-structuring wrapper (two cheap evaluation accounts, firm-defined max-loss instead of self-chosen
  stop) is a Stage 2/3 capital-vehicle/operational question (RESEARCH_RULES.md 0.14), not a Stage 1 market-mechanism
  question** — explicitly out of scope for Discovery-phase mechanism cataloging beyond noting it exists.
- **8. Mechanism vs. pattern**: a real, nameable statistical property (post-news volatility expansion), not
  folklore — but the specific, testable core claim (volatility expansion around scheduled releases) is
  **already the same underlying phenomenon this project's existing scheduled-news research already touches**
  (the "turn and burn" stand-down-then-react protocol noted in the lighter-touch section below, and RESEARCH_RULES.md
  0.18's news-avoidance research question) — this entry sharpens that into a specific, falsifiable,
  volatility-expansion (not avoidance, not directional-prediction) sub-claim, worth flagging distinctly for
  whenever this project's news-related research question is next revisited, rather than treated as a wholly
  separate candidate. **Not elevated to a hypothesis here** (Discovery phase, 0.20) — filed as the most
  precisely operationalized version of a claim this catalog had previously only touched lightly.

**Addendum (video 24) — two mechanics/scope clarifications that materially narrow the account-structuring
wrapper's real-world applicability.** (a) **No self-chosen stop-loss is used on either leg** — the position is
bounded only by the evaluation account's own firm-defined max-loss/drawdown rule, confirmed explicitly
("No stop loss on turn and burn, guys... no stop loss on turn and burn"), not merely implied as in earlier
videos. (b) **The technique is explicitly restricted to evaluation ("eval") accounts only, not funded/PA
accounts** — stated as a compliance fact, not a preference: "it's illegal to do it in the PA accounts... Top
step will not let you trade during this event. Take Profit Trader will not let you trade during this event.
Apex is the only one who will let you do it and it's only in your eval accounts." This is an important scope
correction to 0.14's "Stage 2/3 account-structuring question" note above: this specific wrapper isn't a
general capital-scaling technique available on any funded account — several prop firms contractually forbid
it outright, and even the one firm permitting it restricts it to pre-funding evaluation accounts. If this
thread is ever revisited at Stage 2/3, this restriction (not just the underlying volatility-expansion
question) would need to be re-verified against whatever firm is actually in use at that time, since firm
rules on this specific practice already vary and can change. Also confirmed live in this video: the
technique fails as often as it succeeds even by the hosts' own admission — one leg of a two-account attempt
was blown out (mis-executed as long/long instead of long/short) and the other still qualified, underscoring
that this is a manual, error-prone process even before considering whether the underlying volatility-expansion
premise is statistically real.

**Addendum (video 50, new) — the PA-account restriction sharpened from "not permitted" to "grounds for a
permanent trading ban."** Dave's warning is now explicit about consequences, not just rule text: "do not do
this in a PA account. I repeat, do not do this in a PA account. They will immediately bar you from trading...
you can never ever hedge in a PA account... you can't have conflicting positions in any two instruments. They
will blow you out of the water and never let you trade again. Never, ever, ever." This is materially stronger
than the video-24 addendum's "it's illegal to do it in the PA accounts" — it confirms the restriction is
enforced with a severe, terminal penalty (permanent account/relationship termination), not merely a rule
violation with an ordinary consequence (e.g., a fine or a reset). Reinforces this technique's already-noted
scope limitation (0.14): it is bounded to disposable, cheap evaluation accounts specifically because the
downside of misusing it in a funded account is total and irreversible, not just financial.

**Addendum (video 54, new) — a dated, concrete before/after record of the eval-account wrapper itself being
tightened by rule change, not just the PA-account prohibition.** Apex announced a package of rule changes
this show's own timeline places around early March 2026, materially raising the cost of the turn-and-burn
technique itself: contract count per side reduced from 10 to 6 ("you can only do six contracts now"), and the
profit target needed to auto-qualify an account increased from 6.25 points to 10 points ("you got to make 10
points now... you got to stay in it for an awful long time" — confirmed again in video 55, "we can't earn and
burn with Apex anymore... you got to make 10 points"). Also bundled into the same announcement: a new
end-of-day drawdown option (stated as "80%" of some reference, unclear from context) alongside the existing
trailing-drawdown rule, and increased daily payout caps ($200-250/day, up from an unstated prior figure). This
is useful less for the specific numbers (which will likely be stale by the time this project could act on
them) than as a second, concretely dated instance of the general finding already logged for gold/metals
(videos 48-51): **a prop firm's operational rules for an already-in-use technique can and do change
unilaterally and materially, mid-relationship, without the trader's input** — directly relevant to any future
Stage 3 planning that assumes a specific rule set (contract limits, profit targets, drawdown structure) will
remain stable over the life of a deployed strategy.

**Addendum (videos 58/59, new) — a further-tightened rule directly targeting the account-multiplication
scaling method this project has already flagged as a Capacity Validation concern (0.17), not just the
turn-and-burn wrapper.** Apex now caps cumulative profit per individual account at **$13,000-13,500**: once
an account hits that ceiling, it must be reset or converted to a live account rather than continuing to pay
out from the same eval/PA account indefinitely. Dave does the multiplication explicitly for a trader running
many accounts: "if you have 20 accounts, they're limiting you to $260,000 in profits [before requiring
resets/conversions]." This is a distinct mechanism from the turn-and-burn contract/target tightening logged
above — it directly targets the *account-multiplication* scaling method itself (the same method already
flagged as a correlated-risk point in videos 22/46, and as the firms' own stated incentive for restricting
gold in videos 48-51: "10 contracts times 20 accounts, that's $160,000-$1,000,000 on one trade"). Read
together, this project now has three concretely dated instances of the same underlying pattern — a prop
firm's rules evolving specifically to blunt the profitability of running the same edge across many accounts —
reinforcing that account-count scaling is a firm-recognized, firm-limited method, not a stable, unlimited way
to scale a validated edge (RESEARCH_RULES.md 0.17's Capacity Validation Requirement: scaling must be separately
validated, and here the validation constraint is imposed externally by the capital vehicle itself, not just by
market-impact/liquidity considerations).

**Addendum (video 66, new) — external, independently-checkable corroboration that prop-firm rule instability is
a recognized industry problem, not just this room's own anecdotal experience.** Dave mentions a class-action
lawsuit against Topstep (naming a plaintiff, "Patrick Whelan") over "constantly changing their rules," adding
his own view: "when we sign up for a Topstep or Apex or Tradovate or any of those things... it says in there
they can do whatever they want basically whenever they want to... whether that's legal or not, I don't know."
This is qualitatively different from the show's own repeated internal examples (gold ban, turn-and-burn
tightening/ban, profit caps) — it is a named, externally-verifiable claim (a specific firm, a specific legal
action) that this project could in principle check independently if Stage 3 planning around any specific prop
firm's rule-change risk (0.14) ever becomes operationally relevant. Not independently verified by this
project as of this reading; filed as a lead, not a confirmed fact.

**Addendum (video 69, new) — a further, differently-worded restatement one video later.** "Did everybody see
that Topstep has now changed their payout rules? ... I don't know what's going to happen in the whole industry
as far as trading futures is concerned." Corroborates, without adding new specifics beyond, the video-66
lawsuit mention — the underlying claim (Topstep changing payout rules, prompting complaints) recurs
independently across two separate sessions.

**Addendum (video 69, new) — a distinct, newly-described prop-firm operational mechanic: a "consistency
rule" that penalizes single-day outsized ("windfall") profits relative to a trader's own average, not just
absolute daily/trailing-drawdown limits.** Discussing Vanquish's payout rules specifically (context suggests
this may generalize to other prop firms, stated as "they have a consistency rule... like they do in any other
prop firm"), Scotty explains: "the consistency rule doesn't hurt you unless you have a windfall day... you
really want to base your daily targets relative to your personal average performance... if it's $5,000 a day,
then make $5,000 every day and you're still consistent... there's no cap [on the target itself]." Dave
confirms this session was itself "a windfall day" and that as a result "you just got to take a little longer
to get paid now." This is a distinct mechanic from every previously-logged prop-firm constraint in this
catalog (the $1,100 daily-loss/$2,000 trailing-drawdown figures already disclosed per RESEARCH_RULES.md 0.1's v15.6
dual-disclosure requirement; the $13,000-per-account profit cap; the turn-and-burn contract/target
restrictions): those all cap or restrict *how much or how a trade is placed*, while a consistency rule instead
penalizes *day-to-day variance relative to one's own average*, i.e. it can effectively delay or restrict
payout for the exact kind of large, favorable outlier day this project's own edge-classification work (0.17)
would otherwise treat as pure upside. Directly relevant to any future Stage 3 planning (0.14) around a
specific prop firm's real payout mechanics, filed for that purpose, not as a research finding.

**Addendum (video 63, new) — the technique itself is now stated as fully disallowed, not merely tightened.**
Asked directly why "there is no more churn and burn," Dave answers "because they limited us on evals to six
contracts, so you would need a 10-point stop, and they actually have a rule now that you can't do it. They've
always had the rule, they just never enforced it... they're enforcing the rule now." This is a step beyond
the video-54 addendum (contract count reduced 10→6, target raised 6.25→10 points, which raised the cost of
the technique but didn't ban it outright) — Apex is now stated to be actively enforcing a pre-existing
anti-hedging/anti-correlated-account rule specifically against this technique, not just making it less
profitable via parameter changes. A fourth concretely-dated instance of prop-firm rules evolving to close off
a scaling/technique pathway this project had already logged as a candidate (0.14/0.17), now potentially closed
off entirely rather than merely narrowed — worth revisiting if this project ever reaches Stage 3 planning
around this specific firm.

## Catalog entry 16 — "Liquidity sweep" / stop-hunting by market makers, explicitly rejected by the source itself (video 31, new)

**Claim under scrutiny** (not the hosts' own claim — a popular retail-trading narrative Pete explicitly argues
against): the idea, widespread on retail-trading social media, that market makers can see resting stop orders
and deliberately push price to trigger them ("liquidity sweep") before reversing, extracting retail traders'
stops as a systematic edge. Pete (a former NYSE floor market maker) rejects this explicitly and in detail: (a)
market makers today cannot see individual stop orders the way a manual floor specialist once could decades
ago; (b) market makers are regulated against trading on straight uptick/downtick sequences in ways that would
be required to "hunt" stops; (c) a market maker handling hundreds of instruments has no individual incentive
or spare attention to target one retail trader's small stop order; (d) his read on the narrative's real
origin is motivated reasoning — "people who are losing money love to blame somebody for their losses."

- **1-4. Participant/mechanism as claimed**: a market maker with stop-order visibility and the regulatory
  freedom to trade against retail stops for profit. **Directly and specifically rejected by a source with
  actual floor-trading market-maker experience**, on structural/regulatory grounds (no longer able to see
  individual stops electronically; tick-rule constraints; no economic incentive at the scale involved).
- **5. Winner/loser**: the claim's own proponents assert retail traders are the systematic losers to
  market-maker stop-hunting; this source's rebuttal is that the causal story is backwards — retail traders
  losing money for unrelated reasons (poor risk management, no consistent system) look for an external actor
  to blame, and "liquidity sweep" is the current name for that explanation.
- **6. Staleness/persistence**: highly relevant precedent — this project's own closed queue-position research
  (`CME_MNQ_MATCHING_ALGORITHM_RESOLUTION.md`, confirming FIFO price/time priority matching for MNQ/NQ, no
  pro-rata) and the broader MBO-cycle conclusion that queue position is dominated by co-located speed, not
  discretionary market-maker targeting, is **independently consistent with this rejection** — neither this
  project's own microstructure research nor this rank-6 practitioner source finds support for a
  market-maker-targets-retail-stops mechanism.
- **8. Mechanism vs. pattern**: explicitly identified, by the source itself, as an unfounded folk narrative
  rather than a real mechanism — the rare case in this catalog where the source is *debunking* a candidate
  rather than proposing one. **Filed as a pre-emptively closed candidate**: if "stop-hunting" or "liquidity
  sweep" claims are ever encountered again in this or another source, this entry is the reason not to treat
  them as a fresh candidate requiring new investigation — both this project's own prior research and this
  practitioner's structural argument already weigh against it. Not elevated to a hypothesis (nothing to
  test — the claim as stated has no operationalizable, falsifiable structure beyond "sometimes stops get
  triggered right before a reversal," which is also exactly what would be observed under pure noise).

## Catalog entry 17 — Options-dealer gamma-hedging "core wall" levels, converted from QQQ to NQ (video 68, new)

**Claim** (a viewer, "Bloom," asks whether Dave uses "core wall conversion levels, converted to NQ"; Scotty
answers in detail): options market makers/dealers hedge their net options exposure by trading the underlying
(here, buying/selling NQ futures) at specific price levels tied to where large open-interest options
strikes/"walls" sit on the QQQ. Because QQQ and NQ track the same underlying index at a fixed ratio, a trader
can build (or use a pre-built) conversion table to translate a QQQ options-derived level ("gamma wall,"
"call wall"/"put wall") into an equivalent NQ price, then use that converted level as a support/resistance
line exactly like the EMA/pivot/Fibonacci levels already catalogued. Scotty's own framing: "essentially,
trading with the money of market makers instead of the institutions... I call levels off of that... a great
way to see some of the underlying support and resistance within the market... you guys trade those levels,
you just don't know you trade those levels."

- **1. Participant**: options market makers/dealers with large net options positions requiring delta/gamma
  hedging in the underlying — a named, structurally-specific participant, not a vague "smart money" reference.
- **2–3. Objective/constraint**: dealers are not directionally motivated; they are functionally obligated to
  hedge net options exposure by trading the underlying as its price moves, a mechanically-forced flow (this is
  the same general dealer-hedging mechanism class RESEARCH_RULES.md 0.16's table names explicitly — "dealer hedging
  (options-market-maker gamma effects)," typical natural timeframe hours-to-days).
- **5. Winner/loser**: **not clearly stated by the source.** Unlike catalog entries 4/6 (MOC imbalance, clear
  loser: whoever is on the other side of imbalance flow before the 3:50 PM disclosure), this claim describes a
  mechanically-forced hedging flow but does not identify who is structurally disadvantaged by trading against
  or ahead of it — a real gap if this is ever taken further, per RESEARCH_RULES.md 0.6's "name the loser" gate.
- **6. Persistence/staleness**: gamma-hedging/dealer-positioning effects are a well-known, non-secret
  phenomenon in options-literate retail and institutional circles (not a novel claim invented by this show) —
  raising a legitimate staleness concern (0.7) that would need to be checked against actual evidence, not
  assumed either way from this source alone.
- **7. MNQ-observability**: **not observable from OHLCV alone.** Constructing the underlying conversion table
  requires options open-interest/gamma-exposure data (e.g., CBOE or a dealer-positioning data vendor) for QQQ,
  which this project does not currently own and has not evaluated — squarely the kind of "determine the
  required data" step RESEARCH_RULES.md 0.15's Claims Extraction Pipeline calls for before any hypothesis
  construction, not an OHLCV-native candidate by default.
- **8. Mechanism vs. pattern**: **stated with an actual causal story** (dealer hedging flow, a named,
  structurally-forced participant), clearing the bar entry 1/2/3 struggled with — but the practical
  implementation detail undermines confidence in its current precision: Scotty notes "you can do it in
  TradingView pretty easy... but they don't agree [with ThinkOrSwim's built-in calculation]... the
  calculations always differ" — i.e., by the source's own account, different tools computing the "same"
  conversion level disagree with each other, a concrete instance of the same threshold-artifact/
  precision-inflation concern already flagged elsewhere in this catalog (opening-imbalance dollar-per-handle
  figures, catalog entries 4/6 addenda). **Not elevated to a hypothesis**: no loser identified, no owned data
  source to construct the levels, and the source's own admission of cross-tool disagreement in the underlying
  calculation — but this is the first genuine dealer-hedging/gamma-exposure candidate mechanism this catalog
  has surfaced (RESEARCH_RULES.md 0.16's institutional-positioning/dealer-inventory layer), worth remembering if this
  project ever evaluates acquiring options positioning data for a different, better-specified hypothesis.

## Catalog entries 18+ — Lighter-touch claims, not yet given full 8-question treatment (flagged for revisit as more videos confirm/extend them)

- **Market-breadth and cross-sector-rotation commentary (video 73, new)**: Pete introduces two market-internals
  concepts not previously mentioned in this catalog. (1) An oil-price-to-transports-sector linkage: "we've seen
  transports under so much pressure... it's got airlines, it's got railway in it... as long as we have oil
  trading $100-110 a barrel, you're going to have a massive impact on the transports... even though the market
  doesn't seem to go down, there are certain things [that are]... a lot of rotation." (2) An advances-vs-
  declines breadth ratio as a sentiment/quality-of-rally gauge: "if the market is up... 40, 50 handles on the
  S&P and the advances versus declines is 8 to 1, well that means... irrational enthusiasm... probably a
  mixture of that plus a bit of short cover." Both are standard, well-known market-internals concepts (not
  novel to this source), offered as descriptive color rather than a stated tradeable rule — filed as
  lighter-touch context, not a mechanism claim, since neither is operationalized into an actual entry/exit
  rule anywhere in this transcript.
- **Firms terminating accounts for trading through scheduled news, restated more severely (video 73, new)**:
  "couple firms won't even let you trade this news... if you put an order out during this time, they're going
  to take your accounts away." This sharpens the existing news-avoidance/stand-down-then-react protocol
  (already logged) from "we choose not to trade the print" to "some firms actively enforce this and will
  terminate an account caught doing it" — an operational/regulatory-style constraint on a specific candidate
  execution behavior (trading through a scheduled release), relevant if this project's own execution-method
  research (0.4) ever considers that behavior at Stage 2/3.
- **Federal Reserve chairman-transition seasonality claim (video 71, new)**: Pete states, ahead of the
  scheduled May 15 transition from Jerome Powell to a new Fed chairman: "historically... the last eight times
  this has happened... the first month there's a 5% pullback in the market. The first three months has been as
  much as 10%. And the first six months we've had as much as 16%." A specific, quantified, and in-principle
  falsifiable macro claim — RESEARCH_RULES.md 0.16's macro-forces mechanism row (typical natural timeframe: days to
  months) — distinct from every other claim in this catalog in that it names a concrete historical base rate
  ("the last eight times") rather than a qualitative pattern. Not independently verified by this project (no
  historical Fed-chair-transition date list or S&P drawdown data has been checked against this claim); filed
  as a candidate worth a cheap fact-check (a list of Fed chair transition dates is public, non-paywalled
  information) if this project ever revisits macro/regime-conditioned candidates, though note this claim's own
  natural timeframe (weeks-to-months, tied to a single index-level event) sits awkwardly with this project's
  MNQ-only scope (0.12) and would need its own mechanism story (0.6) beyond "historically this happened" before
  being taken further.
- **Ken's formal psychology/risk-management lecture (video 82, new format — a promotional webinar recording,
  not a regular trading session)**: a ~30-minute prepared lecture giving the single most complete, formally
  articulated statement anywhere in this corpus of themes already logged piecemeal elsewhere — no-averaging-in
  (catalog entry, already logged), journaling/hit-rate discipline (already logged), the casino/edge framing
  ("we do the exact same thing [as a casino]... a certain set of rules played in a certain order gives them a
  mathematical edge"), "operate the system, don't be the system," and an explicit win-rate arithmetic example
  (60% hit rate → 6 wins/4 losses out of 10, "you have to get through the losers to get to the winners").
  Nothing here is a new mechanism or claim type — filed only as a pointer to the most complete single
  statement of this catalog's already-logged psychological/discipline themes, useful for reference if this
  project ever needs one canonical citation rather than the many scattered partial statements across other
  videos.
- **Explicit skepticism toward automated trading systems and signal services (video 70, new)**: unprompted,
  during boot-camp orientation, Dave states: "there is no such thing as an automated trading system... there
  are 100 people trying to sell you one on the internet on TikTok and Twitter for $49.99... if anyone had one,
  look, Scotty and Kevin and Ken are the best coders I've ever seen in my life, and there ain't one," and
  separately, "we also do not believe in signal services." Not a mechanism claim — a stated marketing/
  epistemic-hygiene position from a source that itself sells trading education, worth noting mainly as
  context for how this source frames its own credibility relative to competitors, not as a testable claim.
- **Margin-call cascade as an accelerating-decline mechanism, illustrated via Bitcoin (video 79, new)**: Pete
  describes a specific forced-deleveraging mechanism: large buyers who entered Bitcoin on 50-100% margin near
  the $65,000 level, having neither sold nor profited as price later revisited that level, "get margin calls
  and they start dumping. They need to raise cash because they don't want to lose the position. And that's why
  you'll see that wild spike down." A genuine mechanism claim with a named forced participant (over-levered
  buyers hitting maintenance-margin thresholds) — structurally the same general class of mechanism (forced,
  non-discretionary selling by a specific over-levered participant group) as this project's own **already-
  closed** Hypothesis M (participant-composition capitulation-reversion, tested against real CFTC COT data,
  not supported — `PHASE5_HYPOTHESIS_M...` per project history). This instance is about Bitcoin specifically,
  not MNQ, and is offered with no data/verification beyond narrative plausibility, so it does not itself
  reopen Hypothesis M (RESEARCH_RULES.md 0.22's reopening bar is not met — no new mechanism, dataset, or evidence
  specific to MNQ is presented here) — filed only as a reminder that this general mechanism *class* keeps
  recurring across sources and instruments, worth noting if a genuinely new, MNQ-specific version of it is
  ever encountered later in this reading.
- **Reverse stock split as a bearish signal (video 78, new)**: "anytime a stock does a reverse split, it's a
  short... especially these ETFs. Reason they do the reverse split is because it got so cheap that nobody
  wants to trade it... 90% of the time when these cheap ETFs have to do a reverse split, they always go back
  down. 90% of the time." A specific, quantified claim distinct from anything else in this catalog — unlike
  most of this catalog's technical setups, this one has at least a sketched participant/behavior story
  (a company/ETF sponsor reverse-splits specifically because the underlying is already structurally weak, and
  the split doesn't fix that), but **no named loser** in RESEARCH_RULES.md 0.6's sense (who is structurally forced to
  keep buying a post-split, still-weak name?) and the "90%" figure is asserted with no stated sample or
  source. Also out of scope for this project's MNQ-only instrument universe (0.12) as stated — an equity/ETF-
  level corporate-action signal, not an index-futures mechanism — filed for completeness only, not as a
  candidate this project would pursue.
- **London/European session directional persistence, distinct from the New York open (video 90, new, from
  Scotty)**: "the thing about Europe is that it always opens in a consolidation and then typically once it
  chooses a direction, it stays in that direction, very much unlike New York... if you can get ahead of that,
  you can do very, very well in Europe." Scotty describes trading this via an automated bot on the "base trade"
  (the 5-minute candle immediately preceding the London open, boxed for a breakout — the same underlying
  technique as video 87's pre-market box trade, now explicitly tied to the London/European session specifically
  rather than the NY pre-market). This is a genuine session-dynamics claim (RESEARCH_RULES.md 0.16's session-dynamics
  mechanism row) — a specific, falsifiable claim that one session (London) trends more persistently
  post-consolidation than another (New York) — offered anecdotally ("I just put a bot on, traded it... it came
  right up to target and just miss[ed]") with no disclosed sample size or win rate, unlike the NY-session
  version's stated "100% win rate this week." Not pursued further, but distinct enough from the already-logged
  NY-session box trade to warrant its own note, and notable for being explicitly about MNQ's own overnight
  session (the London window), which this project's OHLCV data can directly observe.
- **Market-internals indicators named and operationalized with specific thresholds (video 90, new — extending
  video 73's lighter-touch mention)**: after Pete's advances-vs-declines commentary, Scotty names the specific
  tickers and thresholds: "$ADD" (advance-decline, an oscillator scaled roughly -1000 to +1000) and "$TICK,"
  with "600 to 1000... considered aggressive." This moves the already-logged market-breadth item from purely
  descriptive color (video 73) to a specific, checkable indicator with named tickers and stated numeric bands
  — still offered only as general market-condition context ("not a buy or sell signal... one component of
  overall market analysis"), not as an operationalized entry/exit rule.
- **A seasonally-conditioned "box trade" using the pre-market candle (video 87, new, from Scotty)**: "consolidate
  into the open, box the pre-market candle, and exploit the volume of the first opening candle... it's the box
  trade we trade in the summer... I just finished my confirmation that I think the season has changed. That
  trades [is now] on the playbook." Distinct from the already-logged standard ORB (which boxes the *post-open*
  5-minute range) — this instead treats the pre-market consolidation candle itself as the box to break out of,
  and is explicitly framed as seasonally activated/deactivated ("the season has changed") rather than a
  standing rule. Offered with a stated "100% win rate this week" — a small, explicitly-labeled sample, worth
  flagging as a concrete instance of the tiny-sample overconfidence RESEARCH_RULES.md 0.7's bias checklist already
  anticipates, not evidence of anything yet. Filed as a new, previously-unlogged execution variant, not
  elevated further.
- **A minimum-ATR "no-trade" threshold (video 67, new)**: with the day's ATR reading roughly 2-3 points, Dave
  states as a general rule: "sub sub three ATRs, I'm a spectator." This is a distinct, previously-unlogged
  rule from the already-catalogued ATR-based position-sizing formula (which determines contract count given a
  chosen stop distance) — this one instead gates whether to trade *at all*, treating a compressed ATR itself
  as a signal that the instrument is not offering enough room for the technique family's own target/stop
  structure to make sense that session. Stated as a round-number heuristic ("sub three"), not derived from any
  disclosed calculation — filed as a candidate volatility-regime filter if this technique family is ever
  formalized, distinct from, and layered on top of, the entry- and exit-level rules already catalogued.
  **Addendum (video 92, confirmation with a threshold-artifact flag)**: the same no-trade-below-a-minimum-ATR
  rule is restated, but with different numbers than video 67's — "when the ATR contracts is under one... I
  will not trade," and separately "I won't trade the ES's if it's a three ATR or less... that means we're
  maxing out our possible gain at one and a half," plus a stated preferred range ("what range do you like for
  the ATR? I like 10... that's where we can get the most action"). The specific numeric cutoff is inconsistent
  across tellings (video 67: sub-3; video 92: under-1 in one breath, sub-3 in the next, referencing what reads
  as different instruments/contexts within the same answer) — exactly the kind of threshold instability
  RESEARCH_RULES.md 0.7's threshold-artifact-risk check flags as a sign of a round-number heuristic rather than a
  precisely-held rule. No new mechanism; logged as a corroboration-with-caveat, not a fresh catalog entry.
- **Contract-rollover timing practice (video 67, new)**: asked how to decide when to roll a futures position
  to the next expiry, Scotty answers: "historically, monitor the prop firms... the TopSteps, the Apexes, and
  whatever — when they roll, we tend to roll... I roll the moment NinjaTrader says go, and then I hardcode the
  previous month," with liquidity and volume named as the underlying consideration. This is a genuinely
  distinct piece of practical information from anything else in this catalog: a retail practitioner's actual
  contract-roll decision rule is anchored to *when the prop-firm platforms switch front-month contracts*,
  not an independently-computed volume/open-interest crossover — worth keeping in mind as a point of contrast
  if this project's own non-lookahead front-month-resolution principle (`engine/instruments.py`, re-applied to
  OHLCV per RESEARCH_RULES.md 0.3's Phase 2 audit) is ever compared against how retail practitioners actually roll
  positions in practice, though it is not itself a testable mechanism claim.
- **A dedicated news-monitoring role ("Trent," video 67, new)**: the room credits a named team member,
  "Trent," with tracking scheduled news and warning the room away from trading around it in real time ("don't
  forget your news lady... keeps us out of trouble... Trent saved us a ton of money [today]"). This is an
  operational detail about how the already-logged scheduled-news stand-down-then-react protocol is actually
  staffed/executed (a dedicated live monitor, not just a pre-checked calendar), not a new mechanism claim.
- **Regular moving-average support/resistance trade**: trade a bounce/rejection at ANY of the 5 EMAs when
  price approaches from a distance ("far enough to hit one of our levels"), not just the shallow 9/15
  pullback (entry 1) or the extreme RSI stretch (entry 2) — a middle case. Same "no named loser" weakness as
  entry 1.
- **Double-top/double-bottom trade**: trade a rejection at a level tested exactly twice, then failed a third
  time (distinguished from entry 3's "several times then breaks" by direction — this one *fades* the level).
  **Addendum (video 20)**: the hosts stated explicit, precise validity criteria for the first time — for a
  double-top/bottom to be tradeable, (a) price must retrace **at least 10 points** away from the first
  high/low before the second approach, and (b) **at least 30 minutes** must elapse between the first touch and
  the second touch. A touch that doesn't satisfy both conditions is explicitly not traded. This is the most
  mechanically precise, most directly operationalizable statement of this setup's rules so far — worth keeping
  in mind if this setup is ever carried into hypothesis construction, since it removes most of the
  discretionary judgment the setup otherwise appears to carry.
- **Deliberate 60-second entry delay at the open (video 63, new)**: after a live short trade at the open
  worked exactly as planned (a ~55-handle pop that immediately reversed, "a classic fake"), Dave explains the
  entry wasn't taken instantly at 9:30 but one minute later: "we wait till 9:31 before we put out the short...
  it gives the market a little chance to shake out what everybody's doing from 9:30 to 9:31." Pete's
  simultaneous commentary supplies the stated mechanism: the apparent 55-handle move was "opinion," not
  supported by real order flow ("reality had the market up... $87 million to buy, which is... four or five
  points on the spy, not 55 points") — i.e., the first 60 seconds of trading is treated as disproportionately
  driven by reflexive/algorithmic reaction to the opening print itself rather than the disclosed imbalance,
  and is deliberately not traded until it has had a chance to revert. Distinct from, but potentially
  compounding with, the already-logged opening-imbalance-vs.-implied-gap mechanism (entries 4/6 addenda) and
  the ORB setup's own 5-/15-minute windows — this is a much shorter, specifically-timed exclusion window
  layered in front of both. Also gives a further, consistent data point for the opening-imbalance
  dollar-per-handle question: **$87M for ~4-5 handles ≈ $17-22M/handle**, sitting in the same middle ground
  between the two previously-flagged inconsistent bands (~$12.1M and ~$25M/handle) as video 62's data point.
- **Manual-execution operational risk (recurring theme, not a mechanism)**: five independent incidents
  logged so far of real, costly execution mistakes or infrastructure failures experienced live by the hosts
  themselves — trading the wrong contract size (video 19, MGC vs. GC, turning an intended ~$50 loss into
  ~$629), a third-party infrastructure outage taking multiple broker/prop-firm platforms offline
  simultaneously (video 20, an AWS outage affecting Rithmic/Topstep/tradovate-based platforms, with the hosts
  explicitly advising "don't trade in any PA accounts" until it resolved), a straddle sized incorrectly by a
  factor of 10 (video 21, the "turn and burn" trade meant to be 10 contracts per side executed as 1 per side
  by mistake), and a fifth wrong-order-direction mistake caught and reversed immediately (video 23, bought
  when meaning to short, or vice versa — "I don't know what the hell I did... I put the wrong order in").
  **A conceptually distinct sixth data point (video 22)**: the host's own anecdote of having previously run
  ~10 funded/PA accounts simultaneously and having *all of them* "blown out of the water in one day" —
  explicitly why he now trades accounts sequentially (one at a time, moving to the next only after hitting a
  goal) rather than copy-trading identical orders across many accounts at once. This is analytically different
  from the other five (a single mistake in one place) — it is a **correlated-tail-risk** point directly
  relevant to RESEARCH_RULES.md 0.17's v15.8 Capacity Validation Requirement: scaling an edge by multiplying account
  count (rather than contract count) does not diversify risk the way it might naively appear to, since all
  accounts are typically driven by the same underlying signal and can be wiped out by the same single adverse
  move — multiplying exposure, not creating independent bets. None of these six is a market mechanism; they
  are concrete, repeated evidence for RESEARCH_RULES.md 0.14's Operational Deployment Readiness dimension (added
  v15.8): execution consistency, operational complexity, and execution quality under realistic conditions are
  real, non-trivial failure modes for manual discretionary execution, independent of whether the underlying
  edge is real. Worth citing collectively if/when this project reaches Stage 2/3 execution- and
  scalability-validation work for any validated mechanism.

  **Addendum (video 46, new) — the correlated-tail-risk point traced to a specific, named platform feature,
  not just an anecdote.** Apex/Tradovate-family platforms offer an explicit "hook up your accounts" grouping
  function that mirrors one order across up to 20 accounts simultaneously (Dave: "you can have up to 20
  accounts... and you can hook them all up together"). Dave's own explicit warning, given as general advice
  to a room member with 13 accounts: group a subset (five, say) rather than all of them, "because that's...
  one bad move or your stop order [doesn't take] and you've blown them all" — quantifying the correlated-risk
  concern with a real dollar figure (20 accounts at ~$100 each = ~$2,000 exposed to one adverse move). This
  converts the video-22 anecdote into a documented, named platform mechanic — worth citing specifically,
  alongside the anecdote, if this project ever evaluates account-multiplication as a scaling method for a
  validated edge (0.17's Capacity Validation Requirement).

  **Addendum (video 44, new) — an explicit house rule for handling execution errors, stated for the first
  time rather than only shown via anecdote.** "If you have an error, just get out of the trade... don't ever
  do that [try to average into or otherwise 'trade' a mistaken fill]... 'Oh, I hit the button by mistake.'
  That's nonsense... that's excuses traders make when they're in a bad trade." This is a prescriptive
  discipline rule directly responding to the same failure mode the six anecdotes above illustrate — worth
  keeping distinct from the anecdotes themselves since it is the house's own stated corrective policy, not
  just a description of what went wrong. Relevant to RESEARCH_RULES.md 0.14's Operational Deployment Readiness: "can
  the rule actually be followed the same way every time" includes having a predefined response to one's own
  execution errors, not just to the market.
- **Platform outage causing direct financial loss mid-trade, with an implied firm-restitution norm (video 51,
  new — a distinct operational-risk data point from the earlier outage precedents)**: during live trading, the
  order-management platform ("Trade of Eight") went completely down while a position was open — "I just blew a
  PA account because of that... I'm down $2,000... they should give it back to us... usually they will make
  good on that." This differs from the previously-logged AWS/CME-Globex outage incidents (which caused
  precautionary trading *halts*, avoided rather than caused losses) and from video 50's outage anecdote (where
  a disconnection accidentally let a position run into profit) — here a platform failure directly caused a
  losing outcome the trader could not have prevented, with an informally-stated expectation that the firm will
  compensate for platform-caused losses, though no confirmation is given in this video that it actually
  happened. Filed as further Operational Deployment Readiness evidence (RESEARCH_RULES.md 0.14): platform reliability
  is a real, recurring failure mode across this corpus, with outcomes ranging from neutral to directly costly,
  and any compensation for platform-caused losses appears to be an informal firm courtesy, not a stated
  guarantee — a genuine Stage 2/3 operational risk if automation depends on continuous connectivity.
- **Fill-quality variance across traders in the same live room, same setup, same orders (video 38, new — a
  seventh, distinct operational data point)**: live during an ordinary session, multiple room participants
  placed the same resting orders at the same levels and got materially different fill outcomes — "some of us
  are getting filled and some of us aren't," one participant reporting they'd only been filled on their one
  losing order all session. Dave's own explanation is purely platform/infrastructure-side, not
  market-structure-side: "if you are consistently not getting fills... seriously consider changing your
  platform" — i.e. attributed to differences in brokers/platforms' own order-routing and fill quality between
  retail participants, not to queue-position competition at the exchange level. Worth flagging explicitly
  against this project's own **already-closed, resolved FIFO-matching finding**
  (`reports/CME_MNQ_MATCHING_ALGORITHM_RESOLUTION.md`): that finding concerns the exchange's own matching
  priority (FIFO, no pro-rata) and says nothing about *retail broker/platform*-level latency or routing
  differences upstream of the exchange, so this observation neither confirms nor contradicts it — it is a
  distinct, platform-layer phenomenon, not a market mechanism, filed here as further Operational Deployment
  Readiness evidence (RESEARCH_RULES.md 0.14): execution quality is observably inconsistent even among simultaneous,
  identically-instructed retail participants, a real consideration for broker selection (Phase 11) once a
  strategy reaches Stage 2 execution validation.
- **Prop firms unilaterally suspended trading of an entire instrument class (gold, silver, and other metals
  futures) platform-wide, mid-relationship, across the industry — a significant, well-corroborated Stage 3
  operational-risk finding (videos 48-49, new)**: starting the session logged as video 48, Dave reports that
  Apex, Topstep, and "basically every firm" stopped allowing metals futures trading on funded/eval accounts
  entirely (down to "two micro contracts" maximum, effectively a ban), reiterated and explained in detail
  across both videos. **The stated reason, given by Dave explicitly and repeatedly, is not risk disclosed to
  traders as investor protection but firm self-protection**: "don't let anyone believe for a minute that
  they're doing it for our protection. They're doing it for their protection... people were making too much
  money by yoloing into gold... if it worked they were making shitloads of money." He quantifies the scale of
  what firms were exposed to using the same account-multiplication math already logged as a correlated-*risk*
  point (video 46's addendum, video 22's original anecdote) — but here from the *reward* side, explaining the
  firm's incentive to act: "you buy 10 contracts when we broke the orb... that's 16 points, that's $16,000...
  how about 10 contracts times 20 accounts? That one trade, $160,000." This is a concrete, dated, real-world
  instance (this show's own timeline places it early February 2026) of a named prop-firm operational risk that
  RESEARCH_RULES.md's existing framework has not yet had a concrete example for: **a capital-access vehicle can
  unilaterally restrict or remove access to an instrument, mid-relationship, in direct response to traders
  succeeding with it** — not a hypothetical rule-interpretation risk (like the already-disclosed daily-loss/
  trailing-drawdown limits, RESEARCH_RULES.md 0.1/0.14) but a demonstrated willingness to change what is tradable at
  all. Directly relevant to RESEARCH_RULES.md 0.14's Stage 3 planning and the Earn2Trade-as-intended-vehicle decision
  (0.14, v15.7): if a future validated MNQ strategy's edge depended on trading conditions a prop firm later
  restricts, this is a real, demonstrated failure mode, not a remote possibility — worth citing specifically
  if/when this project does its required fresh Stage-3 review of Earn2Trade's operational constraints. Not
  applicable to MNQ specifically in this instance (the restriction was on metals, not equity-index futures),
  but the *mechanism* — a firm restricting a profitable-for-traders instrument — is general and could recur for
  any instrument, including MNQ, if a validated strategy ever became visibly, collectively profitable enough
  to threaten a firm's own risk book.

  **Addendum (video 50, new) — the firms' own public justification, explicitly named and explicitly rejected as
  false.** Apex apparently framed the restriction publicly as a compliance/risk-management measure: "they tried
  to make it a compliance issue" and (per video 51) implied it was CFTC-driven risk management. Dave rejects
  this explicitly: "that's nonsense... don't let anyone believe for a minute that they're doing it for our
  protection." This is a useful, specific data point beyond the bare fact of the restriction: it documents a
  case where a prop firm's own stated rationale for a rule change (regulatory/compliance framing) is directly
  contradicted by a long-time participant's read of the real motive (protecting the firm's own risk book) —
  relevant if this project ever needs to evaluate a prop firm's stated rules and justifications at face value
  versus skeptically during a future Stage 3 review.

  **Addendum (video 51, new) — a further-quantified version of the same incentive math, and an explicit
  expectation of permanence.** Dave restates the firms' exposure with a bigger illustrative number than video
  49's $160,000 figure: "you could have YOLO'd into 10 contracts... made 70 points, that's like $700,000...
  imagine having it on 20 accounts... someone could have just made a million dollars on that trade. That's why
  they took it away for no other reason." Asked directly "is the gold ban permanent?", Dave answers "I would
  say so, yes" — not a confirmed fact (no firm announcement is cited), but the informed expectation of someone
  with direct, ongoing exposure to these firms' rule-making, worth noting as the operative assumption this
  show's own traders are working under going forward.

  **Addendum (videos 56/57, new) — the same restriction is now explicitly anticipated for a second instrument
  (oil), for the identical stated reason, generalizing this from a one-off gold/metals event to a recognized,
  repeatable pattern.** During a period of extreme oil volatility (the Iran war spike to ~$120/barrel), Dave
  states unprompted: "I wouldn't be surprised if that's the next thing that our prop firms take away from us
  because again, there are people who are just crushing this" (video 56), and again in video 57: "I wouldn't
  be shocked if they take this away from us again... when people start making the money that people are making
  in this volatile market... they're going to start taking those things away because they can't even support
  the levels that people are making money on." This is a forward-looking prediction, not yet a confirmed
  second restriction, but it comes from within the source itself and treats the gold/metals precedent as a
  general, recurring firm behavior rather than an isolated incident — strengthening this catalog's disposition
  that this is a genuine, repeatable Stage 3 operational-risk pattern (any sufficiently profitable-for-traders
  instrument is a candidate for unilateral restriction), not a one-off event specific to gold.
- **Prop-firm "PA account" structure — most funded traders never actually trade a real live brokerage
  account (video 27, new, a Stage 3 capital-vehicle scope clarification)**: the host states outright he will
  "never move to a live account in any Apex, Topstep, or anything else," explicitly because live accounts cap
  size to one account and offer no advantage over cycling through evaluation-and-payout ("PA") accounts
  indefinitely, and cites a self-reported industry figure (unverified, sourced from Scotty in the room, not
  independently confirmed) that only "1.6%... 0.1%" of funded traders at these firms ever convert to an
  actual live account. If accurate even approximately, this means the realistic Stage 3 capital-access model
  most funded traders (including this show's own hosts) actually use is **perpetual simulated-account
  evaluation-and-payout cycling**, not "eventually graduate to trading real capital directly" — a materially
  different picture of what "getting funded" means in practice than the term suggests, worth keeping in mind
  for RESEARCH_RULES.md 0.14's Stage 3 planning if a prop-firm vehicle is ever seriously evaluated: the operational
  question isn't just "which firm" but "does this project intend to ever hold a live account, or design
  around the PA-cycling model these firms actually monetize."

  **Addendum (video 28) — the withdrawal-throttling rule quantified precisely.** A PA account's "30% rule"
  (mentioned vaguely in earlier videos) is stated exactly: a trader cannot withdraw more than 30% of the
  account's *total* cumulative profit in any single day — e.g., a $3,000 profit day caps that day's withdrawal
  until cumulative P&L exceeds $9,000 (3,000 / 0.30). Explicitly does **not** apply to evaluation accounts,
  only funded/PA accounts. This sharpens (doesn't change the disposition of) the PA-cycling picture above:
  the payout structure itself is throttled in a way that further discourages ever needing a live account —
  large single-day wins can't be withdrawn immediately regardless, so the "1-2% ever go live" figure is
  consistent with, not merely correlated with, how the payout mechanics are actually structured.

  **Addendum (video 39, new) — a broader, differently-sourced statistic pointing the same direction.** In the
  same sponsor-pitch segment (not the prior "1.6%/0.1%" figure, a separate claim from Dave/Pete themselves):
  "80 plus percent of people who try to learn to trade don't succeed" (Pete initially; Dave revises upward to
  "90%... it's higher than that" live in the same breath), and separately, "the percentage of people who open
  up a futures account and actually take money from that account is less than 5%." Unverified, self-serving
  (stated inside a course-sale pitch, i.e. motivated to make the hosts' own claimed 10x-better outcomes sound
  more impressive by contrast) and internally inconsistent in its own delivery (Pete and Dave revise the figure
  upward mid-sentence without reconciling it) — treated as weak corroboration of the general shape of the
  earlier PA/live-conversion figure, not as an independently reliable statistic. Filed under the same
  Operational Deployment Readiness heading as that entry: whatever the true base rate, multiple tellings across
  this corpus agree that sustained fund extraction from small discretionary futures accounts is a small-minority
  outcome even among people who actively try, independent of whether any specific mechanism in this catalog is
  real.

  **Addendum (video 41, new) — a trailing-drawdown-cushion withdrawal heuristic, Apex-specific.** Live coaching
  to a room member ("Pablo") near a $53,000 PA-account balance: don't withdraw yet — wait until the account
  reaches $53,000 before taking out $1,000, because withdrawing earlier drags the account's trailing drawdown
  floor up with it, whereas waiting preserves a stated "$2,000 cushion." This is a distinct operational
  mechanic (trailing-drawdown-floor management) from the already-logged 30%-of-cumulative-profit withdrawal cap
  (video 28 addendum above) — both are real constraints on funded/PA accounts, but this one concerns *when* to
  withdraw relative to the trailing floor, not *how much* is withdrawable at once. Notable only as a
  coincidence, not a cross-firm confirmation: the "$2,000" figure here is specific to this room's Apex account
  parameters and is unrelated to RESEARCH_RULES.md 0.1/0.14's already-disclosed Earn2Trade GAU50 $2,000 EOD trailing
  drawdown figure — different prop firm, different rule, same round number. Filed under the same Operational
  Deployment Readiness heading for future Phase 11 broker-comparison relevance (trailing-drawdown mechanics
  differ meaningfully across firms and matter operationally regardless of which firm is eventually used).
- **Speed-of-approach as an explicit invalidation condition for standard EMA/pivot-point trades (video 41,
  new — a rule implicit across dozens of prior videos, now stated as a named criterion for the first time)**:
  in direct response to a viewer question ("what invalidates the pending order on a regular moving average
  trade?"), Dave states explicitly: "if it doesn't move far enough or fast enough to hit one of our levels,
  then it is invalid." This generalizes a phrase pattern ("get there fast, then take it slow"; "the longer it
  takes, the less I like it") that has recurred informally throughout this catalog's source videos without
  previously being logged as its own rule, since it always appeared folded into specific live trade narration
  rather than stated as a general principle. Distinct from catalog entry 2's RSI-duration conditioning (which
  governs whether an *already-triggered* FFMA signal is trustworthy) — this rule instead governs whether a
  *resting order at an untouched level* remains valid at all, for the EMA/pivot/Fibonacci setups generally.
  Operationally significant if this project ever attempts to replay-validate or backtest this technique family
  (RESEARCH_RULES.md 0.16's Replay Validation step): "fast enough" is asserted but never quantified in the transcript,
  making this rule easy to state and hard to operationalize precisely — a concrete instance of the
  discretionary-judgment gap RESEARCH_RULES.md 0.15's automation-preference tie-break (§4) already anticipates.

  **Addendum (video 45, new) — the stated causal rationale for why speed matters, given explicitly for the
  first time.** "The most important thing for us when something is moving towards one of our levels... is
  speed. The faster something gets to one of our levels, the better chance it is of reversing off that
  level." Previously this rule was logged only as a stopping/invalidation condition ("cancel if it's too
  slow"); this is the first time a *reason* is offered — a fast, sharp move to a level is treated as more
  likely to represent a genuine overextension worth fading than a slow grind to the same price. This is
  closer to a testable mechanism claim than the bare rule was (RESEARCH_RULES.md 0.6): it implies a specific,
  falsifiable prediction — that price reaching a technical level via a fast move should reverse more often
  than price reaching the same level via a slow move — which is a real, if still qualitative, candidate for a
  conditioning variable if this technique family is ever formalized, distinct from (and potentially
  compounding with) the FFMA setup's own touch-count and time-at-extremity conditions (catalog entry 2).

  **Addendum (video 61, new) — the complementary "almost hit, then retreated" cancellation rule, finally
  explained with its own stated rationale, unifying two previously-separate observed behaviors.** Asked
  directly why orders get canceled when price comes close to a resting level without quite touching it, Dave
  gives the reasoning for the first time: "if we come within a couple of points of hitting our level, chances
  are that if it goes up a little from there and back down, it's going to break through that level... the
  faster we get to one of our levels, the better the trade will be... one or two bars is ideal." This is the
  mirror image of the speed-of-approach claim above (fast-and-direct hits are treated as more reliable), now
  extended to a related but distinct claim: a level *approached* quickly but not quite touched, which then
  pulls back, is treated as *more* likely to be breached on a subsequent approach, not less — used as the
  stated justification for canceling rather than waiting. Combined with video 58's own admitted uncertainty
  about whether this specific practice actually helps ("sometimes it's going to work, sometimes it's not...
  I think the odds are if we never cancel the order, we do okay"), this is a rule the source itself is not
  fully confident adds value even though it offers a mechanism-shaped rationale for it — a useful example of
  the gap between an offered "reason" (RESEARCH_RULES.md 0.6) and actual demonstrated evidence for a rule (0.5), worth
  remembering if this touch-count/approach-speed family is ever taken past Discovery phase.

  **Addendum (video 65, new) — the first explicit numeric quantification of this rule's own claimed hit rate,
  specific to the 200 EMA.** Explaining a resting order placed at the 200 EMA to a viewer, Dave states: "the
  odds of that trade working are about 90%. The further something moves to get to one of our levels, the
  better the trade is going to be." This is the first time any specific percentage has been attached to the
  speed/distance-of-approach rule itself (previously always qualitative — "the better chance," "the faster the
  better") — worth flagging for the same reason RESEARCH_RULES.md 0.7's threshold-artifact/precision-inflation concern
  already applies elsewhere in this catalog (the opening-imbalance dollar-per-handle figures): a specific,
  confident-sounding number offered once, in passing, with no stated sample or measurement behind it, is not
  yet evidence — but it is a concrete, falsifiable claim ("~90% win rate on 200-EMA far-touch entries") worth
  remembering if this technique family is ever taken into hypothesis construction, since it gives a numeric
  target this project's own statistical validation (0.5) could test directly against.
- **Multi-timeframe escalation rule, explicitly named for the first time (video 43, new — another rule
  implicit across dozens of prior videos' live narration, now stated as a general principle in words)**: "if
  we have something that fits on a five-minute chart... we do not have to look any further. But when we don't
  have anything on a five-minute chart, that's when we have to start looking at higher time frames." This
  formalizes a search sequence (5-min → 15-min → 30-min → 1-hour → 4-hour → daily) that has appeared as
  observed *behavior* in essentially every session read so far (hosts routinely narrate stepping through each
  higher timeframe in order when the 5-minute chart offers no nearby level), but had not previously been
  stated as an explicit decision rule. Directly relevant to any future Replay Validation attempt (RESEARCH_RULES.md
  0.16, Phase 10) of this technique family, since it specifies a search order and an explicit stopping
  condition ("do not look further" once a 5-minute-chart level fits), unlike the still-unquantified
  "fast enough" criterion noted above.
- **Gold/equities inverse-correlation heuristic used operationally, not just narratively (video 43, new)**:
  during an unexplained tariff/Greenland-news equity rally, Dave used a stated rule — "if this market keeps
  going up, gold is going down" — to actively manage (exit at a 1-point loss) an open gold position, rather
  than waiting for gold's own technical levels. This operationalizes the same "flight to safety" narrative
  Pete had described descriptively in video 41 (people sell the market and buy gold, and vice versa) — here
  it is used as a live risk-management trigger, not just after-the-fact commentary. Same weak-mechanism
  caveat as the narrative version: a real, well-known cross-asset relationship, but stated qualitatively, with
  no threshold for when the correlation is expected to hold versus break down (both assets have, elsewhere in
  this corpus, been observed moving together during other news events).

  **Addendum (video 44, new) — Pete explicitly states the relationship is regime-dependent, not a fixed
  correlation.** "Sometimes they go up together. That was the amazing rise that gold had up to above 4500 that
  we had over the last couple months. But now it's back to the old days where we're trading this inverse way."
  This is a materially more careful claim than a simple "gold and equities move oppositely" rule — it asserts
  the sign of the relationship itself switches between regimes (a co-movement regime driven by broad
  risk-on/bullishness in both, versus a flight-to-safety regime where gold benefits specifically *from*
  equity weakness), with no stated rule for identifying which regime is active except after the fact. This
  matters directly for RESEARCH_RULES.md 0.16: any future hypothesis built on this heuristic would need to treat
  regime identification as part of the mechanism, not assume a stable, always-on inverse correlation — a
  naive fixed-sign version of this rule would have been wrong for a multi-month stretch shortly before this
  video was recorded, by the source's own account.
- **Debunked-conspiracy-theory aside (video 42, not logged as a candidate mechanism)**: Pete relays, then
  explicitly dismisses, a room narrative attributing silver's 2025 rally partly to a "JPMorgan has a massive
  short position in silver" conspiracy theory and to Venezuela's silver reserves — his own framing: "it's
  wonderful to listen to how people can make stuff up... it's fascinating." Noted only as a second instance
  (alongside catalog entry 16's liquidity-sweep debunking) of the hosts applying real skepticism to
  narrative-driven explanations circulating in their own community, rather than accepting every plausible-
  sounding story — a small, favorable data point for this source's general epistemic hygiene, not a mechanism
  claim itself.
- **"Journaling" explicitly equated with "backtesting" (video 52, new — a methodology/terminology observation,
  not a mechanism claim)**: asked directly "what system do we use to back test?", Dave's answer is unambiguous:
  "we journal every single one of our trades. That is our back testing." This is worth flagging plainly against
  this project's own vocabulary (RESEARCH_RULES.md 0.5): a retrospective log of discretionary, already-made live
  trading decisions is categorically different from a systematic historical simulation of a fixed rule set —
  it cannot detect what a pre-registered rule would have done on trades never actually taken, cannot separate
  skill from luck or regime-specific performance, and carries all of discretionary trading's own hindsight and
  selection biases baked in. This does not invalidate the source's practical experience, but it means every
  track-record or hit-rate claim in this catalog sourced from "journaling" (e.g. "75-80% hit rate," discussed
  further below) should be read as a self-reported discretionary log, not a backtest in this project's sense
  of the word — relevant context for calibrating how much evidentiary weight this source's own performance
  claims should carry (RESEARCH_RULES.md 0.12, rank-6 hypothesis-generator-never-authority status).
- **Self-reported, unverified track-record claims, with an explicit refusal to independently verify them when
  directly asked (video 53, new)**: asked point-blank by a viewer, "would you consider sharing your verified
  track record so we can evaluate your win and overall performance?", Dave's answer is "Absolutely not. No...
  I don't show my P&L anymore." In the same video he nonetheless states specific, striking performance figures
  verbally: "for this year... we're about 80% [win rate]... I think we have had one losing day this year," and,
  narrower but more falsifiable, "we have never had a losing session on YouTube since we started doing this...
  two months we haven't had a losing trade on YouTube" (immediately softened to "losing day" when pressed).
  This is a specific, useful pattern to keep in mind for this whole corpus going forward: extraordinary,
  specific-sounding track-record claims are made verbally and repeatedly, while the one thing that would let an
  outsider check them (an actual, continuous, verifiable P&L record) is explicitly and permanently declined,
  even when a viewer asks directly and reasonably. Not evidence the claims are false — the source may simply
  value privacy or fear FOMO-driven copy-trading, both explanations offered elsewhere in this corpus — but a
  concrete instance of exactly the gap RESEARCH_RULES.md 0.12 already anticipates: this source's own claims about its
  own results carry no more evidentiary weight than any other unverified claim in this catalog, regardless of
  how specific or confidently stated.

  **Addendum (video 55, new) — the same refusal pattern holds even under direct, hostile public challenge.** A
  viewer ("Mark") explicitly mocked the technical system ("who uses five different moving averages to trade...
  laughing my ass off"); Dave's response restates the same unverifiable claim rather than offering evidence:
  "how about we've had one losing day this year using five moving averages," followed immediately by "show us
  your P&L, Mark... take a hike" when the challenger persisted — deflecting the challenge back rather than
  substantiating the original claim, and the user was subsequently muted/removed from the channel. This is a
  second, sharper instance of the same pattern already logged: the claim is repeated confidently, confidence
  does not change under public pressure to prove it, and the actual verification request is met with
  deflection rather than evidence, reinforcing rather than changing this catalog's existing disposition on how
  much weight to give this source's self-reported results.

  **Addendum (video 61, new) — a third, even more extreme version of the same unverifiable win-rate claim.**
  Asked again about performance, Dave states: "I think we've had three losing trades... three losing days this
  year," further specified against "63 trading days" elapsed — an implied ~95% winning-day rate, more extreme
  than both the video-53 figure ("one losing day," ~80% win rate framing) and video-55's repetition of the
  "one losing day" figure. The specific number changes across tellings (one losing day, then three) without
  acknowledgment of the discrepancy, while the underlying pattern (a specific, falsifiable-sounding number,
  no verifiable record ever produced) repeats exactly. This is now the third instance of the same claim family
  and the numbers are not even internally consistent with each other — treated as a further, strengthening
  data point for this catalog's existing disposition (unverified self-reported claims carry no evidentiary
  weight, RESEARCH_RULES.md 0.12), not a new mechanism or claim type. Separately in video 61, Pete explicitly declines
  to endorse a viewer-proposed Bitcoin/NQ correlation trading idea, again declining to assert an unverified
  causal claim rather than validating it uncritically — a small additional instance of the epistemic-hygiene
  pattern noted elsewhere in this corpus (the hosts do sometimes push back on ungrounded viewer claims, not
  only make their own).

  **Addendum (video 62, new) — a fourth, again numerically-inconsistent telling.** Dave states "we had one
  losing day this week... I think we've had one losing day in the last 40 days... I think we lost 150 bucks,"
  describing a "40-day winning streak" that just ended. This is a fourth distinct version of the same
  claim-family (video 53: "one losing day this year"; video 55: repeats "one losing day"; video 61: "three
  losing days" in "63 trading days"; now "one losing day in the last 40 days") — the figures are not
  mutually consistent under any single reading, still with no verifiable record ever offered. Separately in
  the same video, Scotty's own slow-market track record is given identical unverified treatment: "I think
  Scotty has had one losing slow market since he started doing it months ago" — the same self-reported,
  unverifiable-claim pattern extended to a second person in the room, not just Dave. Filed as further
  corroboration of this catalog's existing disposition, not a new claim type.

  **Addendum (video 63, new) — a fifth telling, and the corpus's own most extreme claim yet ("never had a
  losing day on YouTube... since we started doing this"), stated in the same video as a contradicting,
  more modest figure.** Earlier in the same session Dave says "we had a losing day last week. Might have had
  two. But they were very small... it was our first two losing days in months" — already a fifth distinct
  version of the streak claim, inconsistent with video 62's "one losing day in the last 40 days" read only one
  video earlier. Later in the same video, without reconciling the two statements, Dave restates the strongest
  form of the claim yet: "we've never had a losing day on YouTube, guys, since we started doing this." Within
  a single session, the source states both "we had a losing week last week" (a specific, recent, named
  exception) and "we've never had a losing day" (an absolute, unqualified claim) — the clearest within-session
  self-contradiction in this claim family so far, not just drift across sessions. Reinforces rather than
  changes this catalog's existing disposition on the evidentiary weight of self-reported results.

  **Addendum (video 64, new) — a sixth telling, now paired with an explicit superstition about stating the
  claim aloud.** Restating the same "never had a losing day on YouTube" claim, Dave immediately adds: "So, I'm
  never going to broadcast again because that was the kiss of death" — the source itself treats asserting the
  streak publicly as bad luck/a risk to the streak, a small but genuine tell that even the speaker holds some
  superstitious weight around this specific claim rather than treating it as a simple, confidently-known fact.
  Filed as further corroboration of the existing disposition, not a new claim type.

  **Addendum (video 65, new) — a seventh telling from Dave, plus the same unverified-claim pattern now
  observed from viewers/room members rather than only the hosts.** Dave: "I think we've had three, maybe four
  losing trades this entire — four losing days this entire year" — a seventh distinct figure in this claim
  family (compare video 53/55 "one," video 61 "three... in 63 days," video 62 "one in 40 days," video 63 "two
  in months" alongside "never"). Separately, two unverified viewer/room-member claims surface with the
  identical shape: "Moonchild," a first-time visitor, states he is "up over $8,000 across three prop accounts"
  this week; another participant states "after journaling for 5 weeks, my win rate is 87%." Neither claim is
  independently verifiable from the transcript, and both are volunteered inside the same promotional context
  (a free trial week aimed at converting visitors into paying course members) already flagged as a source of
  bias for the hosts' own claims — extending, not just repeating, this catalog's existing disposition: the
  unverified-self-report pattern is not unique to the two named hosts, it recurs among the room's participants
  too, under the same commercial incentive structure. A separate, unrelated observation in the same video —
  Elijah notes "Apex sells when big news [comes out]," confirmed by Dave ("Yes, always... you'll see a
  gigantic Apex sell") — is filed only as a marketing-timing curiosity, not a market mechanism.

  **Addendum (video 68, new) — an eighth telling, with a second, differently-worded superstition marker.** "If
  anyone who's been with us on YouTube for the last few months, [we have] not had a losing day on YouTube yet.
  Knock on wood." Following video 64's "kiss of death" comment, this is a second distinct superstition
  attached to the identical claim ("knock on wood" rather than "kiss of death") — further reinforcing that the
  source itself treats the streak as fragile/luck-dependent enough to warrant a verbal superstition nearly
  every time it is restated, not a routine, confidently-known fact.

  **Addendum (video 69, new) — a concrete, specific anecdote that actually ties the superstition to a real
  observed outcome, not just a vague feeling.** Dave states: "we had a winning streak of 70-something days.
  Literally. 70-some-odd days in a row we made money, and I mentioned it, and the next day we had a maximum
  loss losing day. So, I'll never mention that again." This is the most concrete version yet of the
  "mentioning the streak jinxes it" belief — a specific number (70-some days), a specific claimed causal
  sequence (mentioned it → very next day, a max-loss day), and an explicit stated resolution ("I'll never
  mention that again"). Two things worth flagging: (1) this is a single anecdote with an obvious selection
  effect (a 70-day streak has to end sometime regardless of whether it was mentioned; nothing here establishes
  the mention *caused* the reversal, only that they were adjacent in time — exactly the kind of coincidence
  vs. causation confusion RESEARCH_RULES.md 0.7's confirmation-bias check flags); (2) it is directly contradicted by
  this catalog's own record — this same source went on to restate versions of the streak claim repeatedly in
  later-numbered videos (53, 55, 61, 62, 63, 64, 65, 68, all read chronologically before this one but
  apparently recorded across a longer span), meaning the stated resolution ("never mention it again") did not
  hold. Filed as the clearest single illustration in this catalog of the gap between a stated intention/belief
  and actual observed behavior.

  **Addendum (video 78, new) — the first real-time, in-session acknowledgment anywhere in this catalog that the
  streak was actually at risk, not just a retrospective claim.** Mid-session, after a losing trade left the day
  negative, Dave says live: "the first time we've ever had a losing day in YouTube," met with laughter from the
  room. The day was **not** ultimately closed as a loss — a subsequent oil trade recovered the full loss and
  more ("certainly got my whole day back in oil... $8,006 bucks on that trade"), so this was a near-miss, not a
  confirmed break of the streak. Still notable: this is the first time in the corpus the claim was treated, in
  the moment, as something that could plausibly have just failed, rather than asserted with total confidence
  after the fact — a small additional reason to discount the many after-the-fact "never had a losing day"
  tellings already logged, since at least one of those days apparently came within a single trade of not being
  true.

  **Addendum (video 84, new) — the single most important finding in this entire claim family: a plain,
  unambiguous, real-time admission of an actual losing day, directly contradicting the many "never had a
  losing day" tellings already logged.** Wrapping up trading, Dave says: "It's the way we want to go into a
  weekend, especially after yesterday. We had a losing day yesterday. For the first time, I don't know how
  long I remember." Categorically different from video 78's near-miss (which recovered into a green day and
  never actually broke the streak): this is a flat, undisputed statement that an actual loss occurred, offered
  with no qualifier and no attempt to explain it away. It directly falsifies the repeated "never had a losing
  day on YouTube" claims logged across videos 53, 55, 61-65, 68-69, and 78 — and it does so from the source's
  own mouth, not through inconsistency-spotting or arithmetic across separate tellings. This is the strongest
  single piece of evidence in the whole catalog that the "never had a losing day" claim, however many times
  repeated, was never literally true — the definitive resolution of this addendum chain's central question
  (how much evidentiary weight this source's self-reported results deserve): effectively none, now confirmed
  directly rather than only inferred.
- **Fibonacci retracement entries**: extensively used (videos 2, 3 show many live examples), always as an
  *additional* entry-level source layered on top of the EMA/pivot-point framework, never independently
  justified with a stated mechanism beyond "this is a level a lot of traders watch" (a self-fulfilling-
  prophecy claim, which is a real, if weak and unfalsifiable-as-stated, candidate mechanism family — RESEARCH_RULES.md
  0.6/0.7 would require a much more specific, testable operationalization before this clears the bar).

  **Addendum (video 49, new) — a quantified version of the same self-fulfilling-level family, applied to round
  numbers rather than Fibonacci ratios.** Pete states, as a specific figure rather than a vague impression:
  "92% of stocks that make it to $99... make it to $100... same thing with $999 making it to $990 to $1,000...
  the psychology behind this market" — the same round-number-magnetism claim as the already-noted "voodoo
  hats" anecdote (video 36, Dow 18,000), now with a specific (unsourced, uncorroborated) percentage attached.
  Still the same weak-mechanism family as the Fibonacci claim above (a real, plausible self-fulfilling-
  prophecy story, but stated qualitatively with no citation for where "92%" comes from) — filed here rather
  than as a new entry since it is structurally the same claim as Fibonacci levels, just for round numbers
  instead of Fibonacci ratios.
- **A second self-skepticism data point, this time toward a named competing retail methodology (video 49,
  not logged as a candidate mechanism)**: asked directly about "ICT" (Inner Circle Trader) concepts, Dave's
  response was blunt dismissal: "I know what it is... it's a bunch of baloney. People trying to sell something
  that really doesn't work... but whatever, if you do it and it's successful, God bless you." Alongside catalog
  entry 16's liquidity-sweep debunking and video 42's JPMorgan-silver-conspiracy dismissal, this is a third
  instance of the source applying real skepticism to a popular retail trading narrative rather than treating
  every plausible-sounding technique as credible — continued weak evidence for this source's general epistemic
  hygiene, not itself a mechanism claim.
- **Opening Range Breakout (ORB)**: 5-minute and 15-minute variants, described as something the hosts
  themselves were actively experimenting with mid-session ("my always thought was once we get above it to
  buy it, I might change it to that strategy rather than waiting for it to pull back... I'm learning about it
  myself") — an unusually honest admission that this specific technique is not yet a settled part of their
  own system, downgrading its evidentiary weight relative to the EMA/RSI framework they describe as
  established practice.

  **Addendum (video 51, new) — a rare, explicit instance of an informal internal backtest driving a live rule
  change.** Scotty proposes switching the ORB timeframe from 5-minute to 15-minute specifically during the
  extended-volatility regime this batch of videos documents, citing his own retrospective comparison as the
  reason: "over the last three months... suggests... the 15-minute orb right out of the gate of the open has
  some different results... people are getting fake-outs on the five minutes the last week and a half and my
  data is telling me that the 15 would have played out better." Dave adopts the change live and immediately on
  this stated basis alone ("data is key... we're on the 15 minute"). This is the first time in this catalog a
  house-system parameter change is attributed explicitly to the proposer's own informal backtest/comparison
  rather than to intuition or a scripted rule — notable both as a rare moment of quasi-empirical self-correction
  within the source, and as a concrete illustration of exactly the kind of undisciplined, un-pre-registered,
  no-out-of-sample-check parameter change RESEARCH_RULES.md 0.5/0.7 requires this project's own research to avoid (no
  stated sample size, no held-out validation, decision made and acted on the same session it was proposed) — a
  useful negative example of what not to do methodologically, even though the underlying
  regime-conditional-ORB-timeframe idea could be a legitimate research question if operationalized properly.
- **ATR-based stop/target sizing (for stocks, contrasted with fixed-point stops for ES/MES)**: directly
  relevant to RESEARCH_RULES.md 0.18's flagged ATR research question. So far, ATR is used only as a **position-
  sizing/target-setting heuristic for instruments with fewer historical trades and less-established fixed-
  point conventions than the ES** (a dollar-based stock, gold, oil), not as a claimed source of edge itself.
  No claim yet encountered that ATR itself predicts direction or improves entries — purely a volatility-
  normalization convenience. Consistent with RESEARCH_RULES.md 0.18's framing ("assumed neither useful nor useless").
  **Addendum (video 19, a realized-volatility-spike day)**: extended the same idea to a normally
  fixed-point instrument (gold) once realized volatility rose sharply — explicit real-time rule change,
  "if we're going to trade gold [today], we've got to give it a 10-point stop instead of our usual 2-point
  stop, [and size down accordingly] ... otherwise don't trade it" — i.e., **widen the stop (and cut size) or
  stand aside entirely, rather than keep a fixed-point stop, when realized range expands well beyond normal**.
  Same non-directional, volatility-normalization use of ATR-like reasoning as the stock-sizing case above, now
  applied adaptively to an instrument that normally uses a fixed-point stop — still not a claimed source of
  directional edge, still consistent with 0.18's "neither useful nor useless, researched objectively" framing.

  **Addendum (video 42, new) — a quantified, setup-dependent ATR-stop-multiple rule, from a different room
  trader (Scotty, guest-narrating) rather than Dave.** Stated as his own personal practice, not universally
  attributed to the house system: for a momentum/ORB (breakout) trade, use **half an ATR** as the stop
  distance ("I just don't need it to go a full ATR against me for me to know the Momo didn't work"); for a
  regular moving-average/pullback trade, use a **full ATR**. Dave affirms and restates it back ("so on OR
  breakouts, half ATR"). This is the first time in this catalog the ATR-to-stop multiple has been given a
  precise, setup-conditional numeric ratio rather than just "give it more room in volatile conditions" —
  worth keeping distinct from the position-sizing use above since this is specifically a stop-*placement*
  rule tied to setup type (breakout/momentum vs. mean-reversion-to-MA), which would need to be operationalized
  as two separate parameters if this technique family is ever taken into hypothesis construction (0.16).

  **Addendum (video 45, new) — a precise numeric ATR threshold for the mini/micro contract-switch decision,
  worked through with real dollar arithmetic for the first time.** Dave states the exact cutoff explicitly:
  "when gold gets above... I'll say 5 [points ATR]... we go to the micro contracts" — the clearest numeric
  statement of this threshold in the catalog so far (prior videos referenced switching "when the ATR gets
  stretched" without a specific number). Worked example given live: at a 7-point ATR, one full-size GC
  contract with a 7-point stop risks $700; the equivalent micro position (4 MGC contracts) at the same 7-point
  stop risks only $280 — the switch is explicitly a risk-normalization move, not a directional or edge claim.
  **Also new in this video**: the partial-exit/breakeven rule (already logged, catalog entry 1's addendum) is
  given its most precise numeric form yet, explicitly tied to the ATR-sizing framework rather than described
  independently: "take my first profit out at a point and a half or two, raise my stop order to break even...
  and then see if we can get the full ATR out of the second part of our trade" — i.e., the second leg's target
  is stated as exactly one ATR, not a vaguely larger amount. Both refinements are quantification of rules
  already in this catalog, not new mechanism claims, but they matter for any future Replay Validation attempt
  (RESEARCH_RULES.md 0.16) since they remove two previously-vague parameters (the switch threshold, the second-leg
  target) that would otherwise have to be guessed or arbitrarily chosen.

**Addendum (video 56, new) — the ATR-sizing rule is now a fully automated, unambiguous formula, not just a
verbal heuristic.** The house rolled out a paid "risk management" indicator (part of the March 4th course)
built directly into the charting platform: the trader inputs a single dollar max-risk-per-trade parameter,
and the tool computes, live, off the current ATR-derived stop distance, exactly how many contracts of any
given instrument (ES, MES, gold, MGC, NQ, etc.) that risk budget allows — demonstrated live with several
different risk inputs ($200, $300, $500) each producing a different, correctly-scaled contract count. This
operationalizes the position-sizing half of the ATR-sizing item above into a precise, mechanical rule for the
first time: contracts = floor(max_dollar_risk / (stop_distance_in_ticks × tick_value)), with stop distance
itself derived from the ATR. Useful specifically for RESEARCH_RULES.md 0.16's Replay Validation step, since it removes
the last ambiguity (exactly how "risk-normalize position size to the ATR" cashes out numerically) from a rule
that had previously only been demonstrated through scattered worked examples — still not a directional or
edge claim, purely risk-normalization, consistent with 0.18's "neither useful nor useless" framing for ATR.

**Addendum (video 60, new) — an explicit "no scaling in" rule, stated as a general principle for the first
time.** Asked directly "do you always have a fixed risk, or do you scale in day trading?", Dave answers: "we
never scale in day trading. And yes, we always have a fixed risk. We don't scale in. When we find the level
that makes sense for us to do on our charts, we go in with our full amount of contracts... and then we have
our stop." This closes a gap the position-sizing formula above left open: the computed contract count is
entered as a single unit at the trade's trigger level, never built up incrementally (no adding to a position
at successively worse or better prices). Consistent with, and a further precisification of, the fixed-risk
framing already logged — worth keeping distinct because "no averaging in" is itself a separate, checkable
rule (relevant to Replay Validation, 0.16) from "size the position to a fixed dollar risk."

  **Addendum (video 46, new) — a third escalation tier beyond mini/micro: stand aside from the instrument
  entirely.** With gold's ATR at 30+ points (vs. the ~5-7 points seen in earlier videos, one bar alone moving
  50-60 points, and the bid/ask spread itself widening to $1.60), Dave's response was not "switch to an even
  smaller contract" — no smaller than the micro exists — but an explicit, repeated instrument-level
  stand-aside: "do not trade gold today... whatsoever," reserving only the FFMA/far-from-moving-average setup
  as a narrow exception. This adds a third rung to the previously two-rung mini-to-micro escalation ladder:
  (1) normal ATR → minis, (2) elevated ATR → micros, (3) extreme ATR → do not trade the instrument at all
  regardless of contract size, because the position-sizing adjustment alone no longer keeps risk-per-trade in
  a reasonable range relative to the setup's own edge (if any). A concrete, quantified boundary condition
  worth keeping distinct from the routine mini/micro switch if this sizing framework is ever operationalized.
- **Explicit definition of "trend," given for the first time (video 47, new)** — a term used constantly
  throughout this catalog (catalog entry 1, the EMA trend/pullback trade) without ever being operationally
  defined until this video: "a trend... is when something is going in one direction for a long period of time
  on a five-minute chart." Paired with the already-known entry rule (pull back to the 9/15 EMA to get long in
  an established uptrend, the reverse for a downtrend). This fills a previously-open operational gap in entry
  1 — "long period of time" is still qualitative and unquantified, but this is the first time the show
  attempted to define the *precondition* (what counts as a trend) rather than only the *entry rule* (what to
  do once a trend is assumed to exist) — relevant to any future attempt to operationalize catalog entry 1 for
  Replay Validation (RESEARCH_RULES.md 0.16).
- **Scheduled-news protocol ("turn and burn")**: directly relevant to RESEARCH_RULES.md 0.18's news-avoidance
  research question. Observed pattern (video 25, CPI morning): cancel/avoid all resting orders in the minutes
  immediately before a scheduled high-impact release, explicitly do not try to predict the release's content
  or direction, then react to the post-release move once it has already started (never anticipate it) — a
  **stand-down-then-react** protocol, not a news-avoidance-for-the-rest-of-the-day protocol. This is a
  narrower, more specific claim than "avoid trading around news" — it is "avoid having resting orders
  *during* the release itself, then trade the *result*." Worth distinguishing precisely once more sessions
  are read, since RESEARCH_RULES.md 0.18 frames the open question as three-way (avoidance improves/has no effect/
  worsens results), and this source's actual practice is neither pure avoidance nor pure prediction, but a
  third thing not yet named in 0.18 — flagged for a possible amendment once corroborated across more videos.

  **Addendum (video 66, new) — an explicit, unusually strong disclaimer about the validity of technical
  signals during a live geopolitical-news spike, offered unprompted by the source itself.** During a sudden
  Trump/Iran headline-driven spike, several trades were taken and closed profitably in the seconds immediately
  around the news; Dave immediately, repeatedly tells the room not to credit skill for this: "please don't
  post any trades that you might have done during that thing that just happened that worked out in your
  favor... it was just pure luck to get in anywhere... our technicals don't mean a gosh darn thing when that
  happens," and separately, "you know how many people just blew up accounts, guys and girls? A lot. A lot."
  This is the source's own explicit admission that its technical framework's validity breaks down during
  live, unscheduled news shocks (distinct from the already-logged *scheduled*-release stand-down-then-react
  protocol above, since this event was unscheduled and reactive, not a calendar item that could be avoided in
  advance) — a genuine boundary condition on any claim this catalog's technique family might eventually be
  tested against, and a useful, source-supplied caution against overfitting a backtest to episodes that
  happen to include this kind of shock.
- **Hit-rate vs. payoff-asymmetry awareness**: an explicit, correctly-reasoned statement ("I know some
  traders with a 30% hit rate that make money... don't believe [a 90% hit rate] means you're a successful
  trader") — not a mechanism claim, but a methodologically sound point that happens to already be reflected
  in this project's own `binHR` early-screening tool (RESEARCH_RULES.md 0.1, added v15.2). No action needed; noted as
  a point of agreement between this rank-6 source and this project's own already-adopted, higher-ranked
  (López de Prado, rank 4) methodology.

  **Addendum (video 72, new) — Scotty gives the same point with actual numbers attached, plus a distinct,
  well-reasoned methodological framework for evaluating a system.** "A pretty good trader... 42 to 48% win
  rate, with a profit factor, which is gross win over gross loss, of about 1.2 is probably making pretty good
  money consistently... win rate is not enough... you come to me with a 90% win rate and you lose $1,000 on
  one trade and make $100 on the other nine, you're a 90% win rate loser." This is the first time this catalog
  has a concrete numeric benchmark (42-48% win rate, ~1.2 profit factor) attached to this already-logged
  qualitative point, rather than just "some traders with 30% win rates make money." Scotty separately gives a
  full, coherent (if informally stated) risk-management framework worth noting for its methodological
  soundness rather than as a mechanism claim: (a) ATR-derived, volatility-relative stop sizing ("my expected
  move is relative to the volatility in the market... ATR is a measure of volatility, ergo my trade is
  relative to the ATR"), with position size as the adjusted variable rather than the stop distance itself —
  consistent in spirit with, though independently derived from, this project's own $400/3%-equity stop-first
  workflow (RESEARCH_RULES.md 0.1); (b) an explicit three-state volatility classification — normal/tradeable,
  "violence" (news-driven extremes, no trade), and "nothing" (sub-3 ATR, no trade) — the same sub-3-ATR
  threshold already logged from video 67, now given an explicit stated rationale rather than just a round-
  number heuristic; (c) a "delete your losers from the trade log" diagnostic exercise to show a struggling
  trader their entries are fine and the problem is purely risk/loss management, illustrating the same
  "control the downside first" framing as the profit-factor point. None of this is a mechanism claim or a
  testable hypothesis — filed as methodological context, and as the strongest single-source corroboration yet
  of the sub-3-ATR no-trade threshold's stated rationale.

## What has NOT appeared yet in 3 full episodes + 3 spot-checks

For honest tracking against RESEARCH_RULES.md 0.18's specific flagged items: **no explicit discussion yet** of (a)
intra-candle/pre-close entry timing (the hosts' entries are all either market orders on a just-closed 1-minute
candle, or resting limit orders at pre-specified levels — nothing yet resembling "buy before the candle
closes because of what's forming"), (b) winning-trade-management rules beyond the generic "partial off,
move stop to breakeven" already covered in entries 1–2, or (c) any economic-calendar data source requiring
paywalled/registration access (the hosts use `tradingeconomics.com`, a free public site, for their daily news
check — no blocked-data-access protocol trigger yet). These may appear in later videos; recorded here as an
honest "not yet found" rather than assumed absent.

---

## Disposition

**Reading is now genuinely complete.** All 88 genuinely distinct transcripts in the nominal 93-file
`video_transcripts/` corpus have been read in full (video16 excluded as empty/unreadable; videos 40, 75, 76,
77 excluded as confirmed exact duplicates of already-read files via MD5 checksum, later content-verified by
direct reading of their source files). This completion was verified against a `Glob` directory listing of the
full 93-file set (video1–video93, no gaps or unexpected extras beyond the already-known duplicates and the
empty video16), not inferred from finishing the last file processed — a deliberate correction to this same
session's own earlier, erroneous premature-completion claim after video 90 (see the corpus-integrity note and
prior revision history above/below). Video 89 (Friday, a strong late-morning rally on a resolved Micron/AMDL
double bottom — 16 trades, 2 losses for the week), video 90 (Monday, quiet summer session, self-reported
"first losing day ever" comment not further pursued given video 84's already-definitive resolution), video 91
(promotional webinar, no new catalog content), video 92 (Friday, a detailed forensic restatement of the
closing-imbalance/short-cover mechanism tied to the prior day's session, and a threshold-artifact-flagged
restatement of the minimum-ATR no-trade rule), and video 93 (Monday, a single-stock options-earnings-play
lesson out of MNQ scope, and a quantified 9/15-EMA-gap stop-sizing refinement of catalog entry 1) were all read
in full this session, adding: Scotty's seasonally-activated pre-market "box trade" (video 87, extended in
video 90 to the London/European session specifically — RESEARCH_RULES.md 0.16's session-dynamics mechanism row); a
third real-time failure/mixed outcome for the opening-imbalance mechanism (video 89); a named,
threshold-specific operationalization of the advances-vs-declines market-breadth indicator ($ADD/$TICK, video
90); a minimum-ATR no-trade threshold restated with numbers inconsistent with video 67's original telling
(video 92, threshold-artifact-risk flag per RESEARCH_RULES.md 0.7); and a quantified tight-stop/re-entry procedure for
wide 9/15-EMA-gap trend trades (video 93). **No genuinely new, standalone candidate mechanism emerged in this
final stretch (videos 87–93)** — every addition was either a previously-unlogged execution/risk-sizing
refinement of an already-catalogued setup, or a corroboration-with-caveat of an existing claim family.

**Corpus-wide disposition.** Across the full 88-transcript read, the catalog holds roughly six-to-ten distinct
technique families (EMA trend/pullback, FFMA/RSI reversal with its first-touch-only sub-rule, momentum/
multi-touch-break, ORB, opening/closing-auction order-imbalance, and several session-dynamics/market-breadth
variants), plus extensive risk-management and psychology commentary that does not rise to mechanism status.
Per RESEARCH_RULES.md 0.15/0.20 (Discovery phase, not Validation), nothing in this catalog is a hypothesis, and no
profitability or mechanism claim is treated as established — this remains a claims inventory, not a
conclusion. **Whether this completed reading now supports moving into hypothesis construction (RESEARCH_RULES.md
0.15's Claims Extraction Pipeline's later stages) is an explicit, separate judgment for a future session** —
not to be assumed automatically just because reading itself is finished. That judgment should weigh: which
entries (if any) clear the mechanism/loser/staleness bar (0.6, 0.7) well enough to justify pre-registration;
whether any entry's natural timeframe and required data (0.16) are compatible with the owned OHLCV/MBO
corpora; and whether RESEARCH_RULES.md 0.22's reopening bar is relevant for any entry that overlaps an already-closed
Phase 5 hypothesis (e.g., the EMA-pullback and opening-imbalance families, both flagged above as overlapping
prior closed work).
