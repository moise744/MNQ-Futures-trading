# Evidence-Gathering: ICT "Judas Swing" (Fade-the-Open) — Clean Null Across Three Window Widths

**Not a pre-registered hypothesis test.** Part of the owner-requested ICT deep-dive. Verified via primary-source
web research before operationalizing (RESEARCH_RULES.md §0.15).

## 1. The claim, and why this specific candidate

The initial price move at the start of a major session (the NY cash-equity open, 09:30 ET — the most
mechanistically relevant session for an equity-index product like MNQ) is a deceptive false move ("Judas
Swing") that traps breakout traders before reversing into the session's true directional move.

**This is the specific, previously-flagged-but-never-executed candidate #147** ("short-horizon reversal,
surfaced during Hypothesis B"), noted as still open in `PHASE5_HYPOTHESIS_C_RESULTS.md` §4.
`PHASE5_HYPOTHESIS_C_PREREGISTRATION.md` tested the **opposite** claim (09:30-10:00 ET opening-range
**breakout continuation**, falsified) using the same session-open convention — this is not a re-litigation of
C (RESEARCH_RULES.md §0.22), but the genuinely different reversal mechanism C's own closing note flagged as still
lacking a developed mechanism. The ICT Judas Swing framing supplies exactly that.

**Mechanism** (source material gives "manipulation to trap breakout traders" as pattern language; an
independent structural version developed per §0.6): the cash open concentrates order flow from participants
who could not act overnight (Hypothesis C's own stated premise, reused here). If the first wave of that flow
is dominated by fast, reactive participants (breakout algorithms, stop-triggered orders) rather than the
larger, slower institutional flow the open is genuinely concentrating, the initial direction may not represent
the dominant informed flow — which only shows up as slower participants' orders keep arriving, potentially in
the opposite direction. **Named loser**: traders who chase the first few minutes' direction before the larger,
slower flow has fully arrived.

**Mechanism-timeframe check (§0.16)**: session dynamics, minutes to hours — 1-minute OHLCV, full 2020-2023
development block, no MBO needed. Same 09:30 ET convention as Hypothesis C for direct consistency (§0.11).

**Staleness gate (§0.7)**: "fade the open" is a well-known retail concept; high prior. No independent academic
validation found in web research.

## 2. Method

For each of 1,031 usable trading days (2020-2023), computed the initial move (open to open+W, for W ∈
{5, 15, 30} minutes — three widths tested together as a stated-in-advance robustness set, not chosen after
seeing results) and the later move (open+W to a fixed open+180-minute horizon, consistent across all three W).
Tested (a) Pearson correlation between initial and later move, (b) the raw reversal rate (later move opposite
sign to initial move), and (c) the mean P&L of the literal Judas-Swing-implied trading rule — fade the initial
move's direction, entered at open+W, held to the fixed later horizon.

## 3. Results

| Initial window | Correlation r | p | Reversal rate | Fade-rule mean P&L | p |
|---|---|---|---|---|---|
| 5m | -0.052 | 0.092 | 50.2% | +2.39pts | 0.460 |
| 15m | -0.019 | 0.543 | 48.3% | -0.17pts | 0.934 |
| 30m | +0.014 | 0.651 | 46.5% | -3.17pts | 0.268 |

**No window shows a statistically significant effect in either direction.** The 5-minute window's correlation
is the closest to significance (p=0.092) but does not clear the 0.05 threshold, and its own trading-rule P&L
(+2.39pts, p=0.460) is not itself significant — the two checks disagree on which is "the" effect size for that
window, a sign of noise rather than a real signal. Reversal rates sit within 1-4 points of a 50% coin flip at
every window, and the sign of the correlation itself flips between the 15m/30m windows and isn't stable.

## 4. Interpretation

Across three independently reasonable operationalizations of "the initial move," MNQ's 09:30 ET open shows no
detectable tendency to reverse (Judas Swing) or continue over the following three hours, beyond noise. Combined
with Hypothesis C's own clean null on the opposite (continuation) claim, this project has now tested both
directional hypotheses about the cash-open's initial move on this data and found nothing in either direction —
consistent with (not contradicting) the staleness-gate expectation stated before either test ran: the cash
open is one of the most closely watched, heavily arbitraged moments in the entire trading day.

## 5. Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. Clean, well-powered
(n≈1029-1031 trading days) null across all three tested windows — not carried forward to pre-registration.
Candidate #147 is now closed at the Discovery stage, same disposition as Hypothesis C's own candidate.
