# Evidence-Gathering: Do Unconventional (Non-Round) Intraday Windows Reveal Structure That Round Numbers Don't?

**Owner-directed candidate**, testing a specific idea: since everyone watches round-number charts/windows
(5/15/30/60-minute), maybe genuinely odd window lengths (2, 7, 13, 22, 37, 47, 67, 90, 113, 150 minutes) are
less crowded/arbitraged and might show structure the standard timeframes don't. Tested directly and honestly,
against a **conventional control group** (1, 5, 10, 15, 20, 30, 45, 60 minutes) run identically, rather than
assumed. **Not a pre-registered hypothesis test** — a systematic parameter sweep, with the multiple-testing
risk stated up front: 18 window lengths × 2 mechanisms = 36 tests total. A naive Bonferroni bar for this many
tries is p < 0.0028; every result below is reported in full, none cherry-picked.

## 1. Two mechanisms swept

**Mechanism 1 — Opening Range Breakout** (reusing today's TORB construction): resistance/support = high/low
of the first N minutes; a later crossing triggers a same-direction trade, closed at session end.

**Mechanism 2 — First-N-minutes-predicts-last-N-minutes momentum** (reusing today's Gao/Han/Li/Zhou-style
construction): does the first N minutes' return (from prior close) correlate with the last N minutes' return
(into the close)?

Both run across the exact same 18 window lengths: `[1, 2, 5, 7, 10, 13, 15, 20, 22, 30, 37, 45, 47, 60, 67,
90, 113, 150]` minutes, on MNQ 2020-2023, cash session (09:30-16:00 ET).

## 2. Results

**Mechanism 1 (ORB breakout)**: **clean, decisive null at every single window length**, conventional and
unconventional alike — p ranges from 0.24 to 0.99, no exceptions, no near-misses. The "unconventional windows
are less crowded" theory gets no support at all from this mechanism.

**Mechanism 2 (first/last-N-minute momentum)**: mostly null for small-to-mid windows (1-47 min, p ranging
0.37-0.92, one borderline at 1min p=0.08). Three windows crossed p<0.05: **60min (p=0.027), 113min (p=0.015),
150min (p=0.017)** — notably 2 of these 3 hits are in the "unconventional" bucket, which on its face looks
like it could support the owner's theory. **It doesn't survive the follow-up.**

**Regime breakdown for all four large windows (60/90/113/150min)**:

| Window | 2020 | 2021 | 2022 | 2023 |
|---|---|---|---|---|
| 60min | +0.193 (p=0.002) | **−0.149 (p=0.017)** | +0.118 (p=0.059) | +0.174 (p=0.005) |
| 90min | +0.120 (p=0.055) | **−0.199 (p=0.001)** | +0.170 (p=0.006) | +0.066 (p=0.292) |
| 113min | +0.139 (p=0.029) | **−0.156 (p=0.013)** | +0.178 (p=0.005) | +0.092 (p=0.147) |
| 150min | +0.179 (p=0.005) | **−0.082 (p=0.196)** | +0.165 (p=0.009) | +0.030 (p=0.635) |

**2021 flips negative — significant or near-significant — at every single one of these four windows, while
2020/2022/2023 lean positive.** This is the exact sign-instability signature that has closed several other
candidates this session (the OpEx-day-of-week confound, the 52-week-high artifact): a genuine, stable
mechanism should hold its sign across most years, not flip in exactly one.

**A construct-validity problem, independent of the statistics**: at window=150, "first 150min" + "last
150min" already covers **77% of the entire 390-minute session**. At that point the test is barely different
from asking "does the day trend or mean-revert," not testing a genuine early-information-leads-late-session
mechanism — the years where it shows up positive (2020, 2022, partially 2023) are this project's own
already-identified most-trending years, and 2021 (the outlier) is a comparatively choppier, more range-bound
year per prior regime breakdowns in this session's other candidates.

## 3. Interpretation — does the "unconventional beats conventional" theory hold?

**No.** Across 36 total tests, only 3 crossed conventional significance (none cleared the Bonferroni bar for
this many tries), all three are large windows near/above 60 minutes (not scattered across the unconventional
set as a "crowding" theory would predict — 2, 7, 13, 22, 37, and 47 minutes are all clean nulls), and the
one pattern that did emerge (larger windows trending toward significance) is explained by ordinary same-day
trend/reversion and fails a basic year-stability check. There is no evidence in this data that non-round
window lengths reveal hidden structure that round ones don't — both groups behave the same way: null, with
occasional, unstable, non-generalizing hits that don't survive scrutiny.

## 4. Disposition

**Closed. The unconventional-timeframe theory is not supported for either mechanism tested.** This is a
useful, honest answer to a well-motivated question — worth having tested directly rather than left as an open
hunch — and the negative result generalizes across two structurally different mechanisms (breakout continuation
and first/last-window momentum), which strengthens the conclusion beyond what either mechanism alone would
show. No variant-budget cost (Discovery-phase sweep, no decision rule applied).
