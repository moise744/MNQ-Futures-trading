# MNQ — Activity-Clustering-Ratio Magnitude Screen (Book-Grounded ACTIVE Direction #2)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.0)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 0/60 used throughout).
**Scripts:** `scripts/mnq_activity_clustering_ratio_magnitude_evidence_gathering.py` (parent screen), `scripts/mnq_activity_clustering_ratio_replication_by_year.py` (year-by-year replication check).
**Question:** A (magnitude) only — per RESEARCH_RULES.md §6/§16, this screen makes **no directional claim** and should never be read as one.

## 1. Motivation and book grounding

Directly implements RESEARCH_RULES.md §25's book-grounded ACTIVE direction #2, distilled from `books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_DIRECTIONS.md` (Bouchaud/Bonart/Donier/Gould, *Trades, Quotes and Prices*, 2018, Ch. 9). The book's own clustering ratio `r(τ) = Var[N(t+τ)−N(t)] / E[N(t+τ)−N(t)]` (a Fano-factor-style dispersion index) measures whether market-event arrivals are bursty (r>1, self-exciting/near-critical) or Poisson-like (r=1). The book's own empirical finding: real markets sit close to a critical, self-exciting regime, and this "burstiness" is a genuine, distinct property from simple activity *level*.

We have no message-level event-arrival data (MBO remains deprioritized per §3/v21.2). This screen uses **1-minute traded volume** as the OHLC-native proxy for "event count" — the book itself treats trade count and volume as interchangeable activity proxies (Ch. 2 §2.2.4). The resulting `Var(volume)/Mean(volume)` over a trailing window is the discrete-time Fano factor, computed entirely from data genuinely available at OHLC+volume tier.

Per the discipline already applied to GEX/VXN (§19) before either series was used as a directional input, this classifier is tested here **as a magnitude-only materiality question in its own right**, before any pairing with a directional candidate (book-grounded direction #3, not yet run).

## 2. Construction

- RTH only (09:30–16:00 America/New_York), MNQ continuous front-month, roll-adjusted.
- `vol_level_t` = trailing 30-bar mean of 1-minute volume, causal (shifted by 1 — the current bar never contributes to its own baseline).
- `clustering_ratio_t` = trailing 30-bar `Var(volume)/Mean(volume)`, same causal shift.
- Forward target: realized volatility = std of 1-minute log returns over the next `h` bars, `h ∈ {5, 10, 15}`.
- Two pre-registered tests per horizon, both stated in the script's own docstring before running:
  1. **PRIMARY, unconditioned**: block-bootstrap correlation between `clustering_ratio_t` and forward realized volatility.
  2. **LEVEL-CONTROLLED robustness check**: both `clustering_ratio_t` and the forward-volatility target are demeaned within terciles of `vol_level_t` (computed on the same restricted sample) before correlating — removing the conditional mean attributable to volume/volatility *level* alone, to test whether *burstiness specifically* (not merely "traded a lot recently," a well-established GARCH-type effect) carries independent magnitude information.
- Split-sample discipline (§10): dev 2020-2022, validation 2023-2025.

## 3. Results — parent screen (two-block)

| Block | Horizon | (1) Primary r | (1) p | (2) Level-controlled r | (2) p |
|---|---|---|---|---|---|
| Dev | 5m | +0.1615 | 0.0000 | +0.0613 | 0.0000 |
| Dev | 10m | +0.1594 | 0.0000 | +0.0548 | 0.0000 |
| Dev | 15m | +0.1461 | 0.0000 | +0.0410 | 0.0000 |
| Val | 5m | +0.1425 | 0.0000 | +0.0367 | 0.0000 |
| Val | 10m | +0.1371 | 0.0000 | +0.0269 | 0.0000 |
| Val | 15m | +0.1240 | 0.0000 | +0.0143 | 0.0547 (not significant, CI touches 0) |

n≈298,000 (dev) and n≈297,000 (validation) per horizon. `clustering_ratio` distribution shifted materially between blocks (dev mean 311, validation mean 516) — MNQ's own traded volume and its variability have plausibly grown over 2020–2025, a genuine, disclosed reason the year-by-year check below was run rather than treating the two-block pass as sufficient on its own.

**Both blocks agree in sign and clear significance at every horizon for test (1).** Test (2) clears significance in both blocks at 5m and 10m; at 15m, development is significant but validation is not (p=0.0547, right at the boundary, CI=[−0.0004, +0.0282]) — an honestly-disclosed soft spot, not smoothed over.

## 4. Year-by-year replication (10-minute horizon, primary test only)

Run specifically because the two-block pass alone has not been sufficient evidence on this project before (`feedback_check_split_sample_before_trusting_pooled_result.md`) — deliberately scoped narrow (one horizon, one test) to avoid adding a fresh multiple-testing burden.

| Year | n | r | p |
|---|---|---|---|
| 2020 | 99,115 | +0.1264 | 0.0000 |
| 2021 | 99,626 | +0.2093 | 0.0000 |
| 2022 | 99,445 | +0.1887 | 0.0000 |
| 2023 | 98,888 | +0.1836 | 0.0000 |
| 2024 | 99,504 | +0.1387 | 0.0000 |
| 2025 | 98,712 | +0.1136 | 0.0000 |

**6 of 6 years individually significant, same sign throughout, no year an outlier driving the pooled result.** This is *not* the recurring "pooled significance traces to one unusual year" shape this program has documented repeatedly (Monday effect, turn-of-month, swing-structure, the v20.9 placebo diagnostic) — every single year clears significance independently, with point estimates in a fairly narrow band (0.11–0.21).

## 5. Interpretation

This is among the cleanest, most broadly-robust magnitude findings this program has produced across 40+ Discovery-phase screens: it survives a genuine two-gate split, and (unlike most prior findings that survived a two-gate split) it also survives a finer six-way per-year split without a single dissenting cell for the primary test. The level-controlled robustness check — the genuinely novel part of this screen, isolating burstiness from mere activity level — holds cleanly at 5m and 10m in both blocks and only softens (not reverses) at the 15m horizon in validation.

**Classified PROMISING/EXPLORATORY for the magnitude claim specifically** — not SUPPORTED, since this remains Discovery-phase work (Part II §II.12): no formal Gate-1/Gate-2 pre-registration has consumed variant budget, and — critically — **this is Question A (magnitude) only**. It says nothing about direction, and per §6's own magnitude/direction discipline (already enforced repeatedly on GEX/VXN), it must never be restated as directional evidence merely because it is statistically strong.

**A disclosed interpretive caveat, not resolved here**: the level-controlled test uses a coarse tercile demean, not a continuous regression residual. It is possible some volume/volatility-level effect still leaks through a 3-bin control, so the "beyond level" component, while real and significant in most cells, should be read as a lower-bound demonstration that clustering carries *some* independent information, not a precise decomposition. A finer (continuous-regression) control is a reasonable, independently-motivated future refinement — not pursued now, to avoid the post-hoc-tweaking pattern §12 warns against.

## 6. Next step

This screen's own purpose was to establish materiality *before* pairing with a directional candidate (§19's own discipline, already applied to GEX/VXN). Having now cleared that bar unusually cleanly, the natural next step is book-grounded ACTIVE direction #3 (§25): the mean-reversion-vs-trend-acceleration regime split, using this classifier to test whether an already-characterized fade mechanism (v21.6's overnight-level sweep) concentrates its own edge in "ordinary/resilient" (low clustering-ratio) regime readings, while a same-direction continuation mechanism concentrates its own edge in "elevated/near-critical" (high clustering-ratio) readings — the book's own named "market-maker panic vs. tit-for-tat resilience" open question, and the most theoretically load-bearing of the four book-grounded directions.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
