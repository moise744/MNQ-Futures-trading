# MNQ Phase 5 — Hypothesis MMM: AAII Weekly Individual-Investor Sentiment (Bull-Bear Spread) as a Contrarian Signal

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

The American Association of Individual Investors (AAII) has published a weekly survey of individual-investor
sentiment (% Bullish / % Neutral / % Bearish on the stock market over the next 6 months) every week since 1987
— a genuinely new data source for this project (checked via full-repo grep: no prior report references AAII,
NAAIM, or CBOE put/call ratio; the latter was attempted this session and found blocked, see §5). **Classic
contrarian-sentiment mechanism**: extreme individual-investor bullishness reflects late-cycle, extrapolative
("recent performance chasing") crowd behavior — a well-documented behavioral-finance bias — which tends to
precede weaker-than-average forward returns as the marginal buyer is exhausted; extreme bearishness reflects
capitulation/despair, tending to precede stronger-than-average forward returns as selling pressure exhausts.
**Named loser**: individual retail investors captured by this specific survey, systematically late to trends
via extrapolative expectations — a demonstrated psychological bias in a specifically measured population, not
an assumed one.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "AAII sentiment as a contrarian ('dumb money') indicator" is
an extremely well-known, widely-publicized heuristic in retail trading media — tested here with full rigor, not
assumed to work merely because the narrative is popular. Treated with elevated suspicion accordingly.

## 2. Data and construction, fixed in advance

- **Signal**: AAII weekly `Bull-Bear Spread` (% Bullish − % Bearish), `data/aaii_sentiment/sentiment_raw.xls`,
  fetched fresh this session (freely accessible, no paywall — confirmed HTTP 200 direct download from
  aaii.com; CBOE's total put/call ratio was attempted first and found blocked, HTTP 403 on two independent
  request attempts, disclosed per RESEARCH_RULES.md 0.18 rather than silently substituted without comment). Survey
  "Reported Date" is Thursday for the large majority of rows (1,688/2,036 historical rows); AAII's own
  documented methodology runs the survey window Thursday-to-Wednesday with results published the same
  Thursday morning, before that day's market open.
- **No-lookahead construction**: signal on Thursday of week T is used to predict MNQ's return over the
  **following full trading week** (entry at the Monday-of-week-T+1 open, exit at that same week's Friday
  close) — a full weekend-plus-several-day buffer beyond the Thursday publication, eliminating any residual
  ambiguity about intra-day release timing. This is deliberately conservative, not the tightest possible
  construction.
- **Extreme-subset threshold**: top-quartile of `|bull_bear_spread|` on the **dev block only** (2020-2023),
  frozen before validation is touched — matching this project's own established convention (III's VIX-spike
  top-decile, LLL's oil top-quartile).
- **Direction**: `-sign(bull_bear_spread)` on qualifying (extreme) weeks — contrarian, matching this
  candidate's own stated mechanism (extreme bullish spread → short/reduced-long bias; extreme bearish spread →
  long bias).
- **Bet construction**: naturally sequential and non-overlapping by construction — each week's entry (Monday)
  and exit (that week's Friday) never overlaps with the next qualifying week's own entry (the following
  Monday, at the earliest), so this candidate is structurally immune to the pooled-vs-sequential P&L bug found
  and corrected earlier this session (`reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_SEQUENTIAL_BACKTEST_CORRECTION.md`)
  — verified by construction, not assumed, per that correction's own general lesson.
- **Split**: dev block 2020-2023, validation block 2024, identical convention to every prior trial this
  session. **The 2025 one-shot holdout is already permanently spent** (on the Monday-RTH effect, 2026-08-14)
  and is not touched here in any way — not even as a fold boundary reference.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(bull_bear_spread, forward 1-week MNQ return) on the
qualifying (extreme) subset — must be NEGATIVE and p<0.05.

**Gate 2 (dev block)**: mean edge on the same (naturally sequential) qualifying trades, reported against the
2.0pt materiality floor.

**Gate 3 (validation block, 2024)**: same construction (frozen threshold), tested fresh on 2024 — must be
NEGATIVE and p<0.05.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 6 remaining. MNQ track: 89/95 before this trial, 90/95 after.

## 5. Data-access disclosure (RESEARCH_RULES.md 0.18)

Before settling on AAII, the CBOE total put/call ratio (`totalpc.csv`, a genuinely different options-flow-based
sentiment measure) was attempted as the first candidate for this trial. Two independent fetch attempts (direct,
and with a browser User-Agent header) both returned HTTP 403 Access Denied from CBOE's own CDN — consistent
with, and now a second independent confirmation of, this project's prior VIX-futures-term-structure blocker
(`reports/VIX_FUTURES_TERM_STRUCTURE_DATA_BLOCKER.md`). Not pursued further (no account/paid-access workaround
attempted, per 0.18's own instruction not to silently route around a genuine block) — disclosed here rather
than silently substituted without comment. AAII was then checked and found freely accessible, and is a
genuinely distinct mechanism (survey-based individual-investor sentiment, not options-flow), not a same-idea
substitute chosen merely because it was reachable.
