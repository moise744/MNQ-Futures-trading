# MNQ — Monthly Options Expiration (OPEX) Days: Pinning or Unwind?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.60)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_opex_day_evidence_gathering.py`

## 1. Motivation

A genuinely fresh, well-documented real phenomenon never tested in this program: monthly equity/index options expiration (OPEX) — the third Friday of each month, when standard monthly options expire. Distinct from every calendar candidate already tested (FOMC, CPI, NFP, turn-of-month, day-of-week) — this is specifically about options-driven dealer hedging flow. OPEX dates computed directly from the calendar, no external data needed.

## 2. Mechanism and named loser (Part II §II.6)

**Pinning account** (a magnitude prediction, Question A): as large options positions approach expiration, dealers unwinding offsetting hedges tend to concentrate price near strikes with the most open interest, *dampening* volatility — predicting *smaller* net movement on OPEX days. **Unwind/volatility account** (a directional prediction, Question B, tested specifically on the last 30 minutes): the unwinding of large hedges concentrated into a short window near the close can itself create a directional burst as dealer flow stops offsetting. Both tested with equal seriousness; quarterly "quadruple witching" days (March/June/September/December) tested as a more extreme, disclosed subset.

## 3. Construction

Standard dev 2020-2022 / validation 2023-2025 split. Two measures per group: (1) |full-day RTH return|, a descriptive magnitude comparison against non-OPEX days (Question A, not formally significance-tested here — a direct difference test was not run, only the raw means are compared); (2) last-30-minute (15:30–16:00 ET) signed return, formally tested via block-bootstrap (Question B).

## 4. Results

| Block | Group | n | \|full-day ret\| (mean) | Last-30m ret (p) |
|---|---|---|---|---|
| Dev | Monthly OPEX | 35 | 0.008848 | −0.000352 (0.456) |
| Dev | Non-OPEX | 740 | 0.008199 | −0.000039 (0.676) |
| Val | Monthly OPEX | 35 | 0.007113 | −0.000056 (0.858) |
| Val | Non-OPEX | 738 | 0.006551 | +0.000062 (0.485) |

Quarterly witching days (n=12 total, ~4–6 per block) were too few for a meaningful independent test — a genuine, disclosed power limitation, not a null result in its own right.

## 5. Interpretation

**The unwind/directional hypothesis is a clean null.** The last-30-minute return shows no significant effect on OPEX days in either block, and the sign is inconsistent (reversal-leaning in development, weakly positive but non-significant in validation).

**The pinning hypothesis is not supported either, and the raw comparison (descriptive only) points the opposite way.** OPEX days show *slightly larger*, not smaller, average absolute full-day movement than non-OPEX days in both blocks (0.008848 vs. 0.008199 in development; 0.007113 vs. 0.006551 in validation) — the opposite direction from the pinning account's own prediction. This is disclosed as a descriptive observation only, since no formal difference-of-means significance test was run for this comparison; it should not be read as a confirmed "OPEX increases volatility" finding, only as evidence against the pinning account's own specific directional prediction.

**Classified NULL** for the directional (last-30-minute unwind) hypothesis, the one formally tested here. The pinning account's own magnitude prediction is not supported by the raw comparison either, though that comparison was not formally tested for significance. Quarterly witching days remain a genuine, disclosed open question given insufficient sample size — not concluded here in either direction.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
