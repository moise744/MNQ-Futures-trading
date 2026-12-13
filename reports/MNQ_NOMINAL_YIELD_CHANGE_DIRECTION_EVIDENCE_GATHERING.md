# MNQ — Nominal Yield (DGS10) Change → Forward Direction (Comparison to Real Yield)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.88)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_nominal_yield_change_direction_evidence_gathering.py`

## 1. Motivation

A natural, independently-motivated comparison to the just-tested real-yield screen (`MNQ_REAL_YIELD_CHANGE_DIRECTION`, v22.87, MARGINAL — a genuine, sign-consistent near-miss). Not a rescue: does the NOMINAL 10-year yield (FRED DGS10) show the same relationship, a weaker one, or none at all? Nominal yield change conflates real-rate changes with inflation-expectation changes, which have different theoretical implications for growth-stock discount rates — if the effect is specifically a real-rate phenomenon, DGS10 should show a weaker or absent relationship; if it instead reflects "any yield move," nominal and real should look similar. Both outcomes stated as informative before this result was seen.

## 2. Construction

Identical to the DFII10 screen, only the input series changes. Standard dev 2020-2022 / validation 2023-2025 split.

## 3. Results

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Dev | 1d | 710 | −0.000220 | 0.6453 (confirms) |
| Dev | 3d | 710 | +0.000178 | 0.8660 (**contradicts**) |
| Dev | 5d | 710 | +0.000393 | 0.7547 (**contradicts**) |
| Val | 1d | 733 | −0.000360 | 0.3493 (confirms) |
| Val | 3d | 731 | −0.000996 | 0.1553 (confirms) |
| Val | 5d | 729 | −0.001187 | 0.1700 (confirms) |

## 4. Interpretation

**A materially weaker, less consistent pattern than the real yield.** No cell is significant. Development's own 3d and 5d cells flip sign to CONTRADICT the discount-rate account — 3 of 6 cells sign-flipped, versus zero sign flips across all 6 cells for the real-yield (DFII10) version. Validation stays confirms-signed at all 3 horizons but with weaker magnitude than DFII10's own validation cells.

**This sharpens, rather than undermines, the interpretation of the real-yield near-miss (v22.87)**: the relationship — to the extent it exists at all — appears more specifically tied to the REAL-rate/discount-rate channel than to "any 10-year yield move" generically, consistent with the pre-registered discount-rate mechanism's own theoretical basis (nominal yield changes driven by inflation expectations, rather than real rates, have a less direct/more ambiguous relationship to growth-stock valuations).

**Classified NULL for the nominal-yield version specifically** — does not alter the real-yield screen's own MARGINAL classification, which stands unchanged.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
