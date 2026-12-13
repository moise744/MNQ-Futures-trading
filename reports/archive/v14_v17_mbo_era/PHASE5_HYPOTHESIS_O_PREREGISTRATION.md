# Phase 5 — Hypothesis O: Mechanism Development + Pre-Registration
## Fresh-Crossing RSI(80/20) Reversal, Excluding Concurrent Shocks ("FFMA" candidate)

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.**
Source: `PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` catalog entry 2 ("Far-from-moving-average" reversal trade), the
single most mechanically precise and falsifiable claim surfaced across the full 88-transcript
`video_transcripts/` corpus (reading completed this session, `PHASE1_VIDEO_TRANSCRIPTS_READING_PROGRESS.md`).
Per RESEARCH_RULES.md 0.15/0.20, this document is the explicit Discovery→Validation transition for that one catalog
entry — every other entry remains Discovery-phase material, not advanced here.

## 0. Why this candidate, and why now (the required Discovery→Validation judgment, RESEARCH_RULES.md 0.20)

The completed catalog holds roughly six-to-ten technique families. Most either (a) lack any named,
structurally-forced loser (RESEARCH_RULES.md 0.6) beyond generic chart-pattern language — the EMA trend/pullback,
momentum/multi-touch-break, and ORB families all have this weakness stated explicitly in the catalog itself —
or (b) are a narrative restatement of an already-closed candidate with no new operationalization (the
opening/closing-auction imbalance family directly restates this project's own already-closed closing-auction
work, and its own real-time track record turned mixed/negative in three of its last four tellings, videos
80/81/89). Catalog entry 2 (FFMA) is the exception: it has a **precise, repeatedly-stated, multi-conditioned
mechanical rule** — RSI(14, 5-minute) crossing 80/20, entered on the first reversal candle, **with two
independently-stated conditioning variables layered on top by the source across multiple separate sessions**
(first-touch-only, videos 1–3; suspend during an unexplained news shock, videos 38/41) — precise enough to
operationalize into a testable signal without inventing structure the source didn't provide.

**This does not mean the mechanism was well-named by the source** — catalog entry 2 flags explicitly that the
source's own "it got too far too fast" framing is pattern-language, not a named loser. Section 1 below
develops an independent mechanism, the same discipline already used for Hypotheses E and L when their own
source material gave no mechanism (`PHASE5_HYPOTHESIS_E_PREREGISTRATION.md` §0, `PHASE5_HYPOTHESIS_L_
PREREGISTRATION.md` §1) — RESEARCH_RULES.md 0.6 requires a stated mechanism before a candidate proceeds, not that the
source itself supplied one.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser) and relationship to closed Hypothesis G

This mechanism is in the same broad family as the already-closed and falsified Hypothesis G (transient
liquidity-provision price impact, `PHASE5_HYPOTHESIS_G_PREREGISTRATION.md`) — stated plainly, not obscured.
G's signal was an **undifferentiated** 1-minute CUSUM statistical shock (any large, fast move, symmetric,
2 std of 1-minute log returns), tested as a raw reversal bet with no further conditioning. G was falsified.

The source material's own repeated, independently-stated conditioning rules (across videos 1–3, 32/33, and
38/41 — separate sessions, consistent wording each time, the weak "stable-not-post-hoc" signal this project's
own reading-progress notes already flag for recurring, consistently-worded rules) amount to a specific,
falsifiable claim about **why G's undifferentiated signal might have failed**: G's CUSUM trigger cannot
distinguish (a) a genuine, sharp, transient liquidity-demand event — the kind that plausibly does mean-revert,
because a temporary order-flow imbalance is being compensated by liquidity providers who then unwind a
favorable inventory position — from (b) a slower-building, already-extended move (more consistent with
sustained, informationally-grounded directional pressure, which should **not** be expected to revert), or
(c) a shock coincident with an identifiable news/headline event (which the source explicitly treats as a
different causal category — "our technicals aren't going to mean anything until we find out what the hell is
going on," video 38 — algorithmically-read information content, not a liquidity-impact overshoot, and
therefore not expected to revert on the same mechanical basis).

**Named loser (RESEARCH_RULES.md §0.6)**: participants who extend a fast, fresh directional move in the moments right
after it first appears — momentum-chasing market orders that push price further in the triggering direction
— are the natural counterparty absorbing the liquidity-provider-favorable reversion once the initiating burst
of urgent, liquidity-demanding order flow subsides. This is the same underlying loser category as Hypothesis
G's mechanism; the claim being tested here is narrower: that **conditioning the trigger to isolate genuinely
fresh, non-news-coincident extremes** (first-touch, fired at the instant of crossing, not after the extreme
has already persisted; excluding bars coincident with an independently-detected statistical shock) selects
for the transient-impact subset of moves and screens out the persistent/informational subset that G's
undifferentiated trigger could not distinguish.

**Per RESEARCH_RULES.md 0.22, this is registered as a new hypothesis (mechanism refinement), not a reopening of G.**
G remains closed at its own specification; nothing about G's own result is revisited or its data reused
selectively. This is a materially different, conjunctive signal construction (RSI-based, resampled to 5
minutes, with two source-derived conditioning rules and a news-exclusion filter), independently motivated by
the video corpus's own repeated testimony, not a parameter tweak on G.

**Staleness gate, stated honestly in advance (§0.7)**: RSI(80/20) overbought/oversold mean reversion is one
of the most famous, most heavily-published retail technical indicators in existence — a high staleness prior
applies to the raw indicator, at least as strong as the concern already logged for Hypothesis E's fade
candidate. The specific conjunctive construction tested here (fresh-crossing-only + no-concurrent-shock, on a
5-minute-derived RSI) is considerably narrower and less publicly discussed than "trade RSI 80/20," which is
precisely the reasoning for testing this specific construction rather than the raw indicator — but this
narrowness is not itself evidence of an edge, and is stated as a hope for reduced staleness, not a claim of
it.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Proposed mechanism: transient liquidity-provision/order-flow impact, disambiguated from persistent/
informational moves. Per §0.16's own illustrative table, "market microstructure (queue formation, order-book
dynamics)" and "liquidity provision/consumption" mechanisms have a natural timeframe of milliseconds to
minutes. The signal is constructed at 5-minute resolution (RSI) with markout measured at 5–60-minute forward
horizons — squarely inside this range, and identical in kind to Hypothesis G's own already-accepted
timeframe/data pairing. **Required data**: 1-minute OHLCV, already owned, already audited
(`PHASE2_OHLCV_CORPUS_AUDIT.md`) — no new data source needed. The mechanism does not call for sub-minute MBO
granularity: the claim is about which multi-minute moves mean-revert, not about queue-position or
order-by-order dynamics.

## 3. Signal definition — fixed before any result is computed

**Data**: `engine.corpus.load_continuous_front_month`, 1-minute front-month continuous, roll-adjusted,
2020–2023 development block only (2024 untouched for out-of-sample use later; 2025 remains the one-shot
holdout). Identical loading path to every prior Phase 5 intraday hypothesis (C, G, L) — RESEARCH_RULES.md 0.10, one
feature library.

**Step 1 — 5-minute RSI**: resample the 1-minute close series to 5-minute bars via
`engine.features.rsi.resample_5min_causal` (bar timestamp = interval open per the resolved Phase 2 audit;
each 5-minute bar's close is re-indexed to the timestamp at which it first becomes causally knowable — i.e.
5 minutes after the bar's own open, the instant the next 1-minute bar opens). Compute `engine.features.rsi.
rsi(bars, period=14)` — Wilder's RSI, period=14 (5-minute bars), matching the source's own stated 14-period
default (catalog entry 2: "RSI(14, default period not stated explicitly but implied standard)").

**Step 2 — fresh-crossing extreme detection (operationalizes BOTH "first touch only" and "fired promptly, not
after already sitting past the threshold" from the source's own two separate conditioning rules — a single
signal-firing rule captures both, since firing exactly at the crossing bar is definitionally zero
time-at-extremity)**: a signal fires at 5-minute bar *t* if RSI(*t*) ≥ 80 and RSI(*t-1*) < 80 (short side —
overbought), or RSI(*t*) ≤ 20 and RSI(*t-1*) > 20 (long side — oversold). This is the same "fresh-crossing"
construction already used for Hypothesis L's VWAP-deviation signal (`PHASE5_HYPOTHESIS_L_PREREGISTRATION.md`
§3), reused here for direct methodological consistency (RESEARCH_RULES.md 0.11), not invented fresh for this
hypothesis. No re-firing occurs while RSI remains beyond 80/20 — the excursion must first return inside the
band before a later crossing counts as a new signal.

**Step 3 — news-shock exclusion (operationalizes the source's third conditioning rule, videos 38/41)**:
compute `engine.features.structural_breaks.cusum_filter_with_direction` on 1-minute log returns using the
**identical threshold convention already used for Hypothesis G** (2 standard deviations of the 2020–2023
window's own 1-minute log returns, recomputed from this window alone — no new threshold choice, reused
exactly). A fresh-crossing signal at 5-minute bar *t* (causally timestamped, per Step 1, at the 1-minute mark
where it becomes knowable) is **dropped** if any CUSUM shock event fired within the same 5-minute window that
produced the signal or the immediately preceding 5-minute window (i.e., within the 10 minutes leading up to
the signal becoming known) — a coarse but honest operationalization of "don't trust the technicals until we
know what's going on," using already-built infrastructure rather than inventing a new detector.

**Step 4 — entry / reference price**: the close of the first 1-minute bar at or after the signal's causal
timestamp (Step 1). This is an **approximation** of the source's literal rule ("switch to a 1-minute chart,
enter on the first reversal-colored 1-minute candle") — disclosed explicitly per RESEARCH_RULES.md §0.4: 1-minute
OHLCV cannot see intrabar candle color at finer resolution than the bar itself, so the exact "first
reversal-colored candle" moment is not recoverable; using the first 1-minute close at the signal's own causal
timestamp is the closest honest approximation available from owned data, and is the same class of
approximation already disclosed for every other intraday Phase 5 hypothesis's entry-timing assumption.

**Side**: reversal — short when the fresh crossing is overbought (RSI ≥ 80), long when oversold (RSI ≤ 20).

## 4. Horizons and markout

5, 15, 30, and 60 minutes forward (1-minute bar offsets), via `engine.features.bar_markout.
compute_bar_markouts` — identical horizon set to Hypotheses G and L, for direct comparability. This is a
markout test (does forward price move in the signal's favor at all), **not** a simulation of the source's own
stop/target/partial-exit trade construction (2-point stop, 2–5-point target in two tranches) — that
exact-fill, exact-stop simulation is Phase 7 (execution-method research) territory, not yet reached; this test
answers the narrower, prior question Phase 5 needs answered first, identically to how G and L were scoped.

## 5. Baseline and significance testing

Identical convention to Hypotheses G and L, for direct comparability across this project's intraday tests:
unconditional mean forward return at each horizon across the full 2020–2023 continuous series (controls for
MNQ's overall drift). `block_bootstrap_mean`, block size = 30 (1-minute bars, matching G/L's convention),
5,000 bootstrap resamples, seed = 0, two-sided test, α = 0.05.

## 6. Decision rule, fixed in advance

**H_O (fresh-crossing RSI reversal, excluding concurrent shocks) is supported if:**
1. Statistically significant (α=0.05) at **2 or more of the 4** horizons, in the reversal-favorable direction.
2. Exceeds the unconditional baseline drift at those horizons.
3. **Economic materiality**: excess over baseline ≥ **2.0 MNQ points** — the same floor used throughout every
   Phase 5 hypothesis to date, kept constant regardless of horizon or sample size.

If not met, **H_O is falsified at this specification** — closed, not queued for a different RSI period,
threshold, exclusion window, or horizon set after seeing results. **Primary reporting horizon for the variant
budget log's `return_series` field, fixed in advance per the log's own post-2026-08-02 convention: 30m**
(matching G and L's own choice, for consistency).

## 7. Honest limitations, stated in advance

- **Budget context**: this is the 37th of 45 declared variant-budget trials, with 8 remaining after this one.
  A meaningful fraction of the declared budget has now gone to short-horizon intraday reversal/momentum
  constructions (B, C, G, L, and now O) without a supported result. Per RESEARCH_RULES.md §0.21, this pattern is a
  legitimate reason for **lower future priority** on further variations of this same broad family absent
  materially new evidence — stated here in advance, not deferred to a post-hoc rationalization if this trial
  also fails.
- **Approximated entry timing** (§3, Step 4) and **coarse news-exclusion window** (§3, Step 3) are both
  disclosed approximations, not exact reproductions of the source's discretionary process — a null result
  here does not definitively rule out the source's exact discretionary execution edge (if any), only this
  specific, honest operationalization of it.
- **Multiple conditioning layers compressed into one trial**: per RESEARCH_RULES.md §0.19, each of the three
  conditioning rules (fresh-crossing, news-exclusion) is a conceptual variant in its own right. They are
  tested together, as one conjunctive signal, in a single logged trial — consistent with how Hypothesis L
  combined its own fresh-crossing rule with a volatility-normalized threshold in one trial — rather than as
  separate trials for each condition, to conserve the shrinking variant budget. This means a negative result
  here does not distinguish which conditioning layer (if any) was responsible; that decomposition is not
  planned unless a positive result on the combined signal first justifies the additional trials it would cost.

## 8. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 37/45 once run.
