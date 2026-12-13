# XAU/USD Phase 5 — Hypothesis H53 Pre-Registration: Equity VIX Level Predicts Gold's Own Forward Realized Range

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** A third leg of the
volatility-forecasting thread begun by H50 (GVZ) and H51 (gold's own range), testing whether broad equity-
market volatility carries additional cross-asset forward-predictive content for gold's own magnitude —
directly mirroring the MNQ track's own eventual 3-way extension (Hypothesis QQQQQQ, VIX+overnight-range+
overnight-volume), reached independently here rather than assumed to transfer.

## 1. Novelty check (RESEARCH_RULES.md 0.22) — explicitly distinguishing this from H16

**H16 (already closed, FALSIFIED) tested a fundamentally different claim**: contemporaneous (same-day) VIX
*change* vs. gold's own *return direction* — a same-day co-movement/safe-haven test. **H53 tests three things
differently at once**: (a) VIX *level*, not day-over-day change; (b) predicting *forward* (day t+1), not
contemporaneous; (c) predicting *magnitude* (realized range), not *direction* (return sign). These are not
minor rewordings of H16 — they are the identical set of distinctions that already separate H50 (magnitude,
lagged, level) from a hypothetical direction/contemporaneous VIX test. Searched all of H1-H52's own results
files for "VIX forward range," "VIX magnitude," or "VIX realized range" — no match beyond H50's own unrelated
mention. Genuinely new.

## 2. Mechanism (RESEARCH_RULES.md 0.6)

Broad equity-market volatility (VIX) reflects aggregate macro/risk-sentiment stress that plausibly spills over
into cross-asset volatility generally, including gold — a well-documented phenomenon in the academic
volatility-spillover literature, distinct from (and not contingent on) any specific *directional* safe-haven
relationship (already tested and falsified for direction, H16). A genuinely stressed macro environment could
elevate BOTH assets' own realized volatility simultaneously without gold moving in any particular direction
relative to equities — exactly the kind of relationship H16's own contemporaneous, direction-only test could
not have detected even if it existed. **Named loser**: a trader assuming gold's own volatility is driven
purely by gold-specific (or GVZ-priced) factors, ignoring that a genuine broad risk-off/volatility regime
(signaled by VIX) can independently elevate gold's own realized range too.

## 3. Construction — mirrors H50 exactly, VIX substituted for GVZ

- **Predictor**: VIX's own daily close on day *t* (already-owned data, `data/external_macro/fred_vixcls.csv`,
  used previously for H16 — RESEARCH_RULES.md 0.11 data reuse, never a reuse of H16's own falsified directional
  *result*, RESEARCH_RULES.md 0.12).
- **Target**: gold's own realized range (high − low) on day *t+1*, identical construction to H50/H51/H52.
- **Test**: `block_bootstrap_correlation`. **Predicted sign: positive.**
- **Sample**: VIXCLS covers back to 1990, so no data-availability restriction is needed beyond this track's
  own already-established dev-block boundary — dev = 2003-05-05 → 2018-12-31 in full.

## 4. Decision rule (frozen, two-gate)

- **Gate 1 (dev, 2003-05-05 → 2018-12-31)**: correlation must be positive AND p < 0.05.
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind)**: correlation must be positive AND p < 0.05.
- Holdout untouched.

## 5. If SUPPORTED, the natural (not-yet-performed) next step

A 3-way joint model (GVZ + gold's own range + VIX), directly testing whether VIX adds genuinely incremental
information once the two already-confirmed predictors (H52's own joint model) are present — mirroring the MNQ
track's own QQQQQQ design exactly, a separately pre-registered future hypothesis, not performed in this trial.

## 6. Self-test plan

A synthetic panel with a known exact VIX_t → range_(t+1) relationship, verifying the lag is correctly applied
and the correlation recovers the exact synthetic value — identical structure to H50's own already-verified
self-test.
