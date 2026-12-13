# MNQ Overnight Swing-Point Density — Night-to-Night Persistence

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.381)
**Track:** Track B, autonomous continuation (fresh magnitude classifier, built on v22.372's own overnight swing-density measure)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched.

## 1. Motivation

A genuinely fresh Question A (magnitude) construction, built directly on the overnight K=3 fractal swing-point-density classifier just validated this segment (v22.372, PROMISING/EXPLORATORY, decisive two-gate pass, 5/6-year replication for same-night → forward RTH range): does the overnight session's own "choppiness" (swing-point density) persist night-to-night, the way realized range already does (v22.166/379)? Distinct from v22.372 itself (density → SAME night's forward RTH range) — this tests density → the NEXT overnight session's own density, a persistence-of-fractal-complexity question never asked before in this program.

## 2. Construction

Reuses v22.372's own `build_daily()` swing-density computation verbatim (K=3 fractal confirmation window, RTH-only entries/exits per Part I §2's hard no-overnight-exposure requirement, overnight session used only to define the signal per Part I §19). Swing density terciled within each block; forward target = the immediately FOLLOWING overnight session's own swing density. Question A (magnitude) ONLY, no directional claim. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a genuine two-gate pass

| Block | n LOW-density nights | n HIGH-density nights | LOW mean next-night density | HIGH mean next-night density | diff | p |
|---|---|---|---|---|---|---|
| Dev | 265 | 244 | 0.161984 | 0.173092 | +0.011108 | **0.0000** |
| Val | 277 | 242 | 0.161596 | 0.173359 | +0.011764 | **0.0000** |

Both blocks decisively significant, same sign (persistence), remarkably consistent magnitude (~6.9% relative difference in both blocks).

**Year-by-year replication — 6 of 6 years individually significant, zero dissent:**

| Year | n LOW | n HIGH | diff | p |
|---|---|---|---|---|
| 2020 | 87 | 86 | +0.011508 | **0.0000** |
| 2021 | 94 | 83 | +0.010295 | **0.0000** |
| 2022 | 86 | 82 | +0.007952 | **0.0000** |
| 2023 | 91 | 81 | +0.004257 | **0.0333** |
| 2024 | 98 | 85 | +0.013816 | **0.0000** |
| 2025 | 86 | 80 | +0.005344 | **0.0073** |

Every year positively signed and individually significant — matching this program's own cleanest-possible replication shape (the same "6/6 years, every one significant" pattern already produced by the activity-clustering-ratio classifier, v22.1, and the daily range-persistence classifier, v22.185/199).

## 4. Classification

**PROMISING/EXPLORATORY for the magnitude claim, decisively.** A genuine, well-corroborated two-gate pass with full year-by-year replication — this program's own newest independent confirmation that a "coiled spring"/persistence account applies not only to realized range and volume (v22.166/167/185/186/379) but also to fractal-complexity (swing-turning-point density) itself, at the overnight-to-overnight timescale. Explicitly Question A ONLY.

## 5. Interpretation

A choppy, two-sided overnight session tends to be followed by another choppy overnight session, and a clean, directional one by another clean one — consistent with a genuinely persistent regime-of-complexity (not merely a persistent regime-of-magnitude) in MNQ's own overnight trading. Joins the program's own established magnitude-classifier family as an incremental confirmation of the same underlying volatility/complexity-clustering account, via a structurally distinct fractal-turning-point measure rather than a raw range or volume statistic.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
