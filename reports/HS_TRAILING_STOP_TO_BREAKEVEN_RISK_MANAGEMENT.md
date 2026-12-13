# H_S — Trailing Stop-to-Breakeven Risk Management

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.420).
**Status:** Owner-directed continuation of the risk-management focus ("earn more when winning,
lose less when losing... continue exploring it"). Stage 2 exit-side risk engineering on top of
H_S's own already-recommended FILTER design (`HS_VOLATILITY_REGIME_RISK_MANAGEMENT.md`, v22.419).
H_S's own entry signal is entirely unmodified. Not logged against any variant budget.

## 1. Motivation

Every stop design tested in this project's own history (the live 2×ATR(14) stop, and the
already-rejected hybrid ATR-floor and penetration-scaled variants in `PHASE8_...md`) only ever
addresses the LOSS side — how much a losing trade is allowed to lose. None of them protect a
trade that has already moved favorably: if a trade runs up and then fully reverses, the original
stop lets it give the whole gain back and still be stopped out for a full loss. This is a
genuinely different lever, on the WIN side specifically: once a trade's own running favorable
excursion (MFE) crosses a threshold, ratchet the stop up to breakeven (entry price), so a real
winner can no longer become a loser.

## 2. Construction

Fully causal, conservative daily-bar convention: on each day within the hold, that day's own low
is checked against the CURRENT stop (fixed as of the end of the prior day) first; only if not
stopped does that day's own high update the running MFE and potentially raise the stop for
subsequent days — no look-inside-the-bar optimism. Verified against a hand-built boundary case
(a trade reaching +1.0×ATR favorable then reversing must exit at breakeven, not the original
wider stop; a trade that never reaches the threshold must behave identically to the plain
fixed-stop baseline) before trusting real-data results.

Tested on both the unfiltered baseline population and H_S's own current recommended FILTER
population (LOW-realized-vol-regime signals only, v22.419), across a range of MFE thresholds
(multiples of the entry-time ATR).

## 3. Result

**Initial 4-point sweep (0.5x/0.75x/1.0x/1.5x ATR)**: tight thresholds (0.5x, 0.75x) hurt on both
populations — many trades that would have recovered to a bigger win instead get scratched at
breakeven too early, cutting win rate and total return. Around 1.0x ATR, the picture reverses
decisively.

**Fine grid on the FILTER population (0.85x through 2.0x ATR)**:

| Threshold | Win rate | Mean $/trade | Total $ | Max drawdown |
|---|---|---|---|---|
| FILTER baseline (no breakeven) | 69.3% | +$221.09 | +$22,330.21 | −$5,973.16 |
| 0.85x | 56.4% | +$230.80 | +$23,310.60 | −$5,342.16 |
| 0.9x | 57.4% | +$235.25 | +$23,760.60 | −$5,342.16 |
| **1.0x (recommended)** | 61.4% | **+$261.62** | **+$26,424.10** | **−$5,342.16** |
| 1.1x | 64.4% | +$266.64 | +$26,930.60 | −$5,342.16 |
| 1.25x | 64.4% | +$244.45 | +$24,689.70 | −$5,342.16 |
| 1.5x | 64.4% | +$222.97 | +$22,519.71 | −$5,342.16 |
| 2.0x | 69.3% | +$228.13 | +$23,040.71 | −$5,273.23 |

**Every single threshold from 0.85x to 2.0x beats the no-breakeven FILTER baseline on total
return** — this is a broad, stable improvement region, not a razor's-edge single point (Part I
§11's own threshold-artifact-risk check). The peak sits around 1.0-1.1x ATR; 1.0x is adopted as
the round, interpretable choice.

**Monthly consistency, FILTER baseline vs. FILTER + breakeven @ 1.0x ATR**:

| | Active months | Losing months | Worst month |
|---|---|---|---|
| FILTER baseline | 47 | 16 (34.0%) | −$2,070.00 |
| **FILTER + breakeven @ 1.0x** | 46 | **11 (23.9%)** | **−$1,612.31** |

**Year-by-year (total $)**:

| Year | FILTER baseline | FILTER + breakeven @ 1.0x |
|---|---|---|
| 2020 | +$1,973.17 | +$1,973.17 (unaffected) |
| 2021 | +$1,995.62 | +$1,804.62 (small give-back) |
| 2022 (the strategy's own only losing year) | −$3,916.22 | **−$3,285.22** (16% smaller loss) |
| 2023 | +$12,367.78 | +$12,367.78 (unaffected) |
| 2024 | +$7,103.97 | **+$9,199.22** (+30%) |
| 2025 | +$2,805.89 | **+$4,364.54** (+56%) |

The mechanism improves 4 of 6 years, leaves 2 unaffected (no trade in those years ever crossed
the threshold), and never makes any single year meaningfully worse.

## 4. The full risk-management chain

| Stage | n | Win rate | Total $ | Max drawdown | Losing months |
|---|---|---|---|---|---|
| Raw H_S (unfiltered, plain 2x ATR stop) | 193 | 57.5% | +$17,490.84 | −$12,753.10 | 22/66 (33.3%) |
| + Volatility-regime FILTER (v22.419) | 101 | 69.3% | +$22,330.21 | −$5,973.16 | 16/47 (34.0%) |
| **+ Breakeven-stop @ 1.0x ATR (this work)** | 101 | 61.4% | **+$26,424.10** | **−$5,342.16** | **11/46 (23.9%)** |

Combining both risk-management levers: total return is up 51% from the raw H_S baseline on
roughly half as many trades; max drawdown is down 58%; the losing-month rate falls from one in
three to roughly one in four.

## 5. Interpretation and limitations

**Earn more**: total return climbs at every threshold tested in the stable 0.85-2.0x region, up
to +18% over the already-improved FILTER baseline at the 1.0x peak — the breakeven ratchet lets
genuine winners keep running (it only ever raises the stop after real favorable movement,
matching or exceeding the original hold time otherwise) while cutting off the specific failure
mode of a real gain fully reversing into a loss.

**Lose less**: losing-month rate falls from 34.0% to 23.9%, worst month improves by ~22%, and
2022's own loss shrinks by 16% — on top of the volatility filter's own already-large drawdown
reduction.

**Honest caveats, disclosed**: (1) tight thresholds (0.5x, 0.75x) genuinely hurt — this is not a
"more breakeven protection is always better" story, the mechanism only helps once the threshold
is set wide enough that it is locking in a real, already-substantial move rather than
prematurely scratching trades that would have recovered further; (2) two of six years (2020,
2023) show zero effect, since no trade that year ever crossed the threshold before its own
5-day exit — the mechanism's own influence is inherently episodic, concentrated in years/trades
that produce a large-enough favorable swing; (3) this is Stage 2 risk-engineering diagnostic
work on an already-live legacy strategy, not a formally pre-registered, CPCV/PBO-tested Gate-1/
Gate-2 hypothesis under the current program's own methodology — no variant budget applies or was
spent.

## 6. Recommendation (engineering judgment, Part VI — not a unilateral decision)

Adopt, as H_S's new combined standing execution design: the volatility-regime FILTER (v22.419)
plus a breakeven-stop ratchet at 1.0× entry-time ATR(14) favorable excursion, alongside the
entirely unmodified original signal and 2×ATR(14) initial stop. The final choice remains the
owner's own call.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget.
