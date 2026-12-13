# Phase 5 — Hypothesis I: Mechanism Development + Pre-Registration
## Rejection-Tail-Bar Majority Continuation (candidate — Entry #36, "Big Tail Bars")

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.**
`PHASE1_ENTRYEXIT_NOTES.md` Entry #36: "counts 'rejection tail' bars (long lower wick + higher high = bull
tail; long upper wick + lower low = bear tail) over a lookback window, entering in the majority direction
once a count threshold is exceeded... a distinctive price-action/wick-based mechanism not seen elsewhere in
the corpus." No mechanism was given in the source beyond the mechanical description; developed independently
below, per §0.6.

## 0. Why this candidate now

After eight hypotheses (A–H) spanning breakout/momentum patterns, shock/volatility events, and scheduled
calendar effects, all falsified, this candidate was chosen deliberately over two alternatives: the
entropy-momentum candidates (#50/#51), which remain blocked on a genuinely unresolved encoding-scheme
question and would require new, more failure-prone infrastructure; and day-of-week seasonality, which
Entry #9's own bar (a specific, stated, scheduled reason) is hard to clear given two calendar effects have
already been tested here without a distinctly new mechanism to offer. This candidate needs no new
infrastructure — only OHLC arithmetic already used elsewhere in this project — and is a genuinely different
signal category (a repeated price-action rejection pattern) from every technical idea tested so far.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

A "rejection tail" bar — a long wick on one side with little continuation of price beyond it — reflects a
failed attempt by one side of the market to extend price past a level, met by successful, sufficient
opposing demand/supply to reverse price back within the bar. A single such bar is weak evidence; **several
such bars accumulating in the same direction within a short window** indicates a level being *repeatedly and
consistently* defended, not a one-off. **Named loser**: participants who keep aggressively probing beyond
that level (momentum-chasing, or simply badly-timed, buyers/sellers) and are repeatedly rejected intrabar —
their persistence in testing a level that keeps failing to break is itself informative: it suggests they are
under-informed about the level's real strength relative to the defending side. Once this pattern is
established, the *defending* side's demonstrated conviction is the more credible signal, and price should
continue moving in the defenders' favor as the repeatedly-rejected side eventually capitulates — a
bull-tail majority (repeated rejection of lower prices) predicts continuation upward; a bear-tail majority
predicts continuation downward. This matches the entry's own "majority direction" signal convention.

**Staleness note**: candlestick rejection patterns (hammers, shooting stars, pin bars) are a well-known
category in discretionary technical trading, though the specific "count of tail bars over a window, majority
rule" operationalization is less standardized/published than, say, a plain breakout — a middle ground on the
staleness spectrum relative to this project's other tested ideas, noted honestly rather than claimed as
either fully novel or fully crowded.

## 2. Signal definition (fixed, not tuned)

- **Data**: daily bars, front-month continuous, roll-adjusted, 2020–2023 development block only.
- **Tail-bar definitions** (standard candlestick-rejection convention, not fitted): for each day, range =
  high−low, upper_wick = high−max(open,close), lower_wick = min(open,close)−low. A day is a **bull-tail bar**
  if lower_wick ≥ 0.5×range AND lower_wick > upper_wick. A day is a **bear-tail bar** if upper_wick ≥
  0.5×range AND upper_wick > lower_wick. (The 0.5 threshold — the wick alone spans at least half the bar's
  full range — is a common, round convention for a "long wick," not selected by testing alternatives.)
- **Lookback window**: N=10 trading days (a round, short window consistent with "several bars," distinct
  from — not copied from — this project's other lookback choices, e.g. A's N=20 for an extremes-lookback,
  a different kind of window).
- **Signal**: LONG if the count of bull-tail bars in the trailing 10 days ≥ 3 **and** exceeds the bear-tail
  count in the same window; SHORT if the symmetric condition holds for bear-tail bars. (The ≥3-of-10
  threshold is a reasonable, round "clear majority, not just one occurrence" choice, not tuned to this
  data.)
- **Horizons**: 1, 5, 10, 20 trading days — the same set used in Hypotheses A, B, D, E, for comparability
  across this project's daily-bar tests.

## 3. Baseline this must beat

Unconditional mean forward return at each horizon across every day in the 2020–2023 window — the same
convention as Hypotheses B, E, F, G, H.

## 4. Significance testing

`block_bootstrap_mean`, block size = 10 trading days — the same convention as Hypotheses A, B, D for this
horizon range (signals can cluster within the same multi-day price structure). Two-sided test, α = 0.05.

## 5. Decision rule, fixed in advance

**H_I (rejection-tail majority continuation) is supported if:**
1. Statistically significant (α=0.05) at **2 or more of the 4** horizons, in the signal direction.
2. Exceeds the unconditional baseline at those horizons.
3. **Economic materiality**: excess over baseline ≥ **2.0 MNQ points** — the same floor used throughout
   every Phase 5 hypothesis in this project.

If not met, **H_I is falsified at this specification** — closed, not queued for a different wick threshold,
count threshold, or lookback window after seeing results.

## 6. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 11/45 once run.
