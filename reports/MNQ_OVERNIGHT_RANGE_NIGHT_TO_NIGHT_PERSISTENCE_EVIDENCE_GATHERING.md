# MNQ Overnight Range — Night-to-Night Persistence

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.382)
**Track:** Track B, autonomous continuation (fresh magnitude classifier, direct range analogue of v22.381's own swing-density persistence finding)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched.

## 1. Motivation

A genuinely fresh Question A (magnitude) construction, completing the natural pair with v22.381's own overnight swing-point-density night-to-night persistence finding: does an overnight session's own PRICE RANGE predict the following overnight session's own range, the way overnight "choppiness" already does? Distinct from every prior overnight-range construction (v22.185, range → SAME-night's forward RTH volatility; v22.166/167, 30-minute intraday range persistence; v22.379, daily RTH-to-RTH range persistence) — none of these test overnight-to-overnight range persistence directly.

## 2. Construction

Reuses v22.185's own `build_daily_overnight_range()` verbatim (overnight window = prior RTH close 16:00 ET through today's RTH open 09:30 ET, RTH-only entries/exits per Part I §2, overnight session used only to define the signal per Part I §19). Overnight range terciled within each block; forward target = the immediately following overnight session's own range. Question A (magnitude) ONLY. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a genuine two-gate pass

| Block | n LOW-range nights | n HIGH-range nights | LOW mean next-night range | HIGH mean next-night range | diff | p |
|---|---|---|---|---|---|---|
| Dev | 260 | 258 | 118.50pt | 245.83pt | +127.33 | **0.0000** |
| Val | 257 | 258 | 145.94pt | 256.21pt | +110.27 | **0.0000** |

Both blocks decisively significant, same sign (persistence), consistent relative magnitude (~2.1x and ~1.8x).

**Year-by-year replication — 6 of 6 years individually significant, zero dissent:**

| Year | diff | p |
|---|---|---|
| 2020 | +144.73pt | **0.0000** |
| 2021 | +86.43pt | **0.0000** |
| 2022 | +64.94pt | **0.0013** |
| 2023 | +28.17pt | **0.0013** |
| 2024 | +48.75pt | **0.0340** |
| 2025 | +141.12pt | **0.0000** |

Every year positively signed and individually significant.

**Redundancy check against the overnight swing-density persistence classifier (v22.381)**: full-sample correlation between overnight range and overnight swing density, n=1,547: r=0.3154, r²=0.0995 — modest overlap, matching v22.372's own already-disclosed same-night-prediction redundancy figure (r²=0.0997) almost exactly. Range and swing-density persistence are genuinely distinct, largely independent classifiers of the same broader overnight "coiled spring" account.

## 4. Classification

**PROMISING/EXPLORATORY for the magnitude claim, decisively.** A genuine, well-corroborated two-gate pass with full 6/6-year replication, no dissent — matching this program's own cleanest-possible replication shape. Explicitly Question A ONLY, no directional claim. Completes the natural pair with v22.381: both overnight "how choppy" (swing density) and overnight "how wide" (range) persist night-to-night, largely independently of each other.

## 5. Interpretation

A wide overnight session tends to be followed by another wide one, and a narrow one by another narrow one — consistent with a genuinely persistent volatility regime operating at the overnight-session timescale specifically, distinct from (though modestly correlated with) the persistence of fractal turning-point complexity. Joins the program's own established magnitude-classifier family (now 8+ independent members: activity-clustering-ratio, VPIN, 30-min range-persistence, overnight-volume, overnight-range→RTH-vol, Roll-spread, Corwin-Schultz, overnight-swing-density, and this).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
