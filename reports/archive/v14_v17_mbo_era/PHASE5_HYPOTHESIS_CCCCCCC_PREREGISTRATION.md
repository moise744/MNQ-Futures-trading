# Phase 5 Pre-Registration — Hypothesis CCCCCCC: Last-7-Minute Closing Momentum-Continuation (Kathy Lien Seed #166)

**Pre-registered BEFORE the validation block (2024) is touched.** Nothing in Gate 3 may be adjusted after
seeing this document once Gate 1/2 are frozen (RESEARCH_RULES.md 0.7/0.20). Checked ONLY on the development block
before this document was written, per this session's own now-standing dev-only-first discipline.

## Source and novelty (RESEARCH_RULES.md 0.15, 0.22)

**Directly sourced from the Kathy Lien Research Foundation corpus (RESEARCH_RULES.md 0.24 pt.6)**: seed #166,
attributed to David Green (a named, self-described "40-year NYSE floor veteran, risk-arbitrage/market-on-close
S&P trading specialist" — `reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` §2ac) — "price direction
already underway in the last approximately seven minutes before the 4:00 PM ET close tends to continue through
the close." Per RESEARCH_RULES.md 0.12/0.15, this is a rank-6 hypothesis-generation source only — tested exactly as
skeptically as any other candidate, not adopted on authority.

**Genuinely distinct from every already-tested construction this session**: unlike Hypothesis BBBBBBB (VXN's
own prior-evening level predicting the NEXT day's closing-window MAGNITUDE), this is a same-day, same-window
DIRECTIONAL continuation test — the shortest holding period (a few minutes) tried in this entire MNQ track's
history, and the first genuinely directional (not magnitude-only) candidate found this session besides the
already-exhausted TTTTTT (whose own 10-day hold is the opposite extreme). Distinct from the already-checked,
weaker "day trend → closing window" idea (this session's own free check, r=+0.057, p=0.071, not pursued) —
this uses only the closing window's own internal structure, no full-day trend.

## Mechanism

The last few minutes before the RTH close concentrate market-on-close order-imbalance execution — large
index-fund and institutional flow specifically timed to trade at or near the closing price. A genuine
directional imbalance, once underway, is argued to persist for the remainder of the closing window because the
underlying flow (a large, price-insensitive order being worked into the close) does not reverse mid-execution.
Named loser: a trader who fades an already-visible closing move, betting on reversion, unaware that the move
reflects a large, still-unwinding institutional order rather than ordinary noise.

## Construction (frozen)

- **Window**: the last 7 minutes of RTH, 15:53–16:00 ET, split at the midpoint (15:56 ET).
- **Predictor**: the directional move from 15:53 to 15:56 ET (`first_move` = close at 15:56 − open at 15:53).
- **Target**: the aligned move from 15:56 to 16:00 ET (`second_move`, signed by `first_move`'s own direction).
- **Test**: Pearson correlation between `first_move` and `second_move`, predicted sign **positive**
  (continuation).
- **Dev block**: 2020-2023 (n=998, already observed under RESEARCH_RULES.md 0.20's explicit allowance — this IS Gate
  1, not re-computed blind): r=+0.1965, p<0.000001. **Year-by-year, disclosed honestly, including a genuine
  concern**: 2020 r=+0.3678 (p=0.0000), 2021 r=+0.2901 (p=0.0000) — both strongly significant; 2022 r=+0.0580
  (p=0.3613), 2023 r=+0.1045 (p=0.1006) — both weak, not individually significant. **This is a real decay
  pattern (strong in the first half of the dev block, weak in the second half), disclosed plainly** — it is
  not the single-year-dominance red flag that disqualified several other candidates this session (two, not
  one, of the four years are individually strong), but it is meaningfully less consistent than Hypotheses
  AAAAAAA/BBBBBBB's own all-four-years-significant pattern. Gate 3's own outcome should be read with this
  disclosed caveat in mind.
- **Gate 2 (materiality, computed fresh, not yet observed formally — though a top-quartile-|first_move| cut
  was already examined during the same Discovery pass)**: on the top quartile of `|first_move|`, the aligned
  mean second-half move must clear a 2.0-point materiality floor at p<0.05. Already observed during Discovery:
  mean=+4.94pt, p=0.0038, n=251 — comfortably clears the floor.
- **Gate 3 (validation, genuinely blind)**: 2024, identical construction (unconditioned correlation).

## Decision rule (frozen, cannot be altered after this point)

**SUPPORTED** requires ALL THREE: Gate 1 (dev correlation, r>0, p<0.05 — already observed: PASS) AND Gate 2
(dev materiality on the top-quartile subset — already observed: PASS) AND Gate 3 (validation correlation,
r>0, p<0.05, genuinely blind, not yet computed). Any two-of-three or weaker outcome is NOT SUPPORTED, reported
plainly, with the already-disclosed 2022-2023 decay pattern noted as a plausible explanation if Gate 3 fails.

## Self-test requirement

A synthetic boundary-case test verifying (a) the two sub-window computations correctly isolate 15:53-15:56 ET
and 15:56-16:00 ET from the rest of the day, and (b) the sign-alignment logic correctly orients a negative
`first_move` (down move) to test for a continued down move, must pass before this script is trusted on real
data.

## What does not change

Hypothesis BBBBBBB's own frozen SUPPORTED disposition is entirely unaffected — a different mechanism, target,
and timeframe, reused data-agnostic infrastructure only. This is this project's **second-to-last** trial under
the current 185-trial ceiling — deliberately chosen given it is the first genuinely short-horizon, directional,
sourced candidate found this session, directly relevant to the standing scalp-execution search (RESEARCH_RULES.md
§0.25), not a reflexive spend. This is trial 189, logged as `CCCCCCC_last7min_closing_continuation_mnq`.

**MNQ variant budget before this trial: 183 of 185 used, 2 remaining.**
