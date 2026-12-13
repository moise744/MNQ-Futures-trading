# Evidence-Gathering: VIX Term-Structure Slope (VIX9D − VIX) — Promising-Looking Result Did Not Survive a Bet-Independence Check

**Not a pre-registered hypothesis test.** A genuinely new candidate (confirmed distinct from the already-tested
VIX level and the already-excluded VIX-futures-roll-yield candidates) — and the most encouraging-looking result
of this hunting round before a bet-independence correction, learned directly from this session's own earlier
Hypothesis R mistake, closed it.

## 1. The claim and construction

VIX9D (near-term implied vol) minus VIX (medium-term) reflects near-vs-medium-term fear differential — a
different informational state than VIX's own level. Data: VIX9D (Yahoo Finance, boundary-verified: peaks above
VIX's own 82.69 COVID-crash high, consistent with near-term vol spiking hardest in acute stress) + already-owned
VIX and MNQ data.

## 2. The naive (per-day) result — encouraging on its face

**Premise confirmed cleanly**: contemporaneous correlation with MNQ's same-day return, r=−0.171, p=0.0004,
matching expectation. **Forward correlation strengthens monotonically with horizon** (1d r=+0.018 → 5d +0.033 →
20d +0.121 → 60d +0.197, p=0.076 at 60d) — not the sandwich/inconsistent pattern that closed DXY and others.
**Extreme-subset mean comparison at 60d strengthened further as the threshold tightened**: top 10% (n=101)
mean +989.77 vs. baseline +389.53, p=0.0096; top 5% (n=51) mean +1,355.39, p=0.0000; top 1% (n=11) mean
+2,408.25, p=0.0000. **Year-by-year (20d): three of four years individually significant in the same
direction** (2020 p=0.016, 2021 p<0.0001, 2022 p=0.0006; 2023 flat, not reversed). This combination —
monotonic horizon strengthening, extreme-subset strengthening, multi-year consistency — is a materially
better-looking profile than any other candidate tested this session besides Hypothesis S itself.

## 3. Why none of that could be trusted without checking independence first

Per this session's own standing discipline (learned directly from Hypothesis R's initial "SUPPORTED" result,
later corrected), the "n=101" extreme-subset figure was checked for bet independence before being believed.
**94% of consecutive extreme-slope days have gaps ≤60 calendar days** — meaning their 60-day forward-return
windows overlap massively. Inspecting the actual dates confirms this directly: 32 consecutive days in
Jan–Apr 2020 (the COVID crash) alone account for nearly a third of the entire "n=101" sample. This is not 101
independent observations — it is a handful of genuine volatility *events* (COVID crash, Nov 2020, Jan 2022,
Apr–Jun 2022, Sep 2022, Jan 2023), each contributing many overlapping daily rows.

**Corrected via the same non-overlapping bet-clustering method used for H_S** (greedy selection, ≥60 trading
days apart, matching the horizon): **9 genuinely independent events**, not 101:

| Date | Slope | 60d forward return |
|---|---|---|
| 2020-01-27 | 3.07 | −415.50 |
| 2020-10-26 | 3.45 | +1,801.50 |
| 2021-01-27 | 4.43 | +940.25 |
| 2021-05-12 | 1.96 | +2,066.50 |
| 2021-09-20 | 1.99 | +867.25 |
| 2022-01-21 | 2.01 | −320.50 |
| 2022-04-25 | 1.93 | −997.75 |
| 2022-09-19 | 2.02 | −240.00 |
| 2023-01-03 | 2.18 | +2,017.50 |

**5 positive, 4 negative, huge variance.** Mean = +635.47 pts, but **p=0.084 — not significant, and the
confidence interval [−76.75, +1,323.45] includes zero.** The apparently strengthening, multi-year-consistent
pattern in the naive analysis was substantially an artifact of a small number of real events being counted as
if they were dozens of independent observations.

## 4. Disposition

**Closed at the Discovery stage — the encouraging naive result does not survive proper bet-independence
correction.** This is the second time this session a genuinely promising-looking result was caught and
corrected before being reported as a finding (after the CS-spread lookahead bug), and the third overall
counting Hypothesis R itself — exactly the discipline that makes this project's positive results trustworthy
when they do hold up. No variant-budget cost. New reusable data asset preserved (`data/vix9d/`,
`scripts/build_vix9d_dataset.py`) for any future, independently-motivated candidate.
