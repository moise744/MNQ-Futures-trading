# MNQ — VIX9D/VIX Term-Structure CHANGE (Velocity, Not Level)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.40)
**Status:** Discovery-phase screen, OHLC+options (Part I §3). Budget-free (Part II §II.12) — no variant budget consumed.
**Script:** `scripts/mnq_vix9d_term_structure_change_evidence_gathering.py`

## 1. Motivation

A genuinely distinct cut of the already-tested VIX9D/VIX term-structure ratio (v20.12, NULL for the *level*): the day-over-day *change* (velocity) in the ratio, rather than its level. A rapid shift toward inversion captures an acute, fresh re-pricing of near-term risk — a qualitatively different signal from "the ratio is currently inverted," which conflates fresh shocks with already-stale, slow-moving inversion episodes.

## 2. Mechanism (unchanged framing from v20.12, applied to the change instead of the level)

A sharp increase in the ratio could predict continued weakness (a genuine, still-unfolding risk event) or a near-term rebound (an acute fear spike as overreaction) — both tested with equal seriousness.

## 3. Construction and disclosed limitation

Identical data and disclosed 2020–2023-only coverage limitation as v20.12 (same within-window dev 2020-2021/validation 2022-2023 split, narrower and lower-power than this program's usual convention). Feature = day-over-day change in the VIX9D/VIX ratio, causal (strictly-prior value).

## 4. Results

| Block | 1d (r, p) | 3d (r, p) | 5d (r, p) |
|---|---|---|---|
| Dev | −0.0626 (0.2427) | −0.0439 (0.3727) | −0.0193 (0.6160) |
| Val | +0.0571 (0.1627) | −0.0037 (0.9213) | +0.0036 (0.9033) |

## 5. Interpretation

**A clean null.** No cell approaches significance at any horizon in either block. Development leans (weakly, non-significantly) toward "rising inversion predicts continued weakness" at all three horizons; validation is essentially flat, drifting toward the opposite sign at 1d and 5d. Not a fade of a real effect — a genuinely inconsistent, near-zero relationship throughout.

**Classified NULL.** Closes out the velocity-based cut of this data source, joining the already-NULL level-based version (v20.12) — this specific options data series does not show a detectable directional relationship with MNQ's own forward return in either form tested.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
