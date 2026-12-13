# Phase 5 — Hypothesis MMMMM Pre-Registration: Chicago Fed National Activity Index (CFNAI) — Growth/Earnings
Channel on MNQ

**Status: FROZEN before any result is seen (RESEARCH_RULES.md 0.20).** Trial 142 of the declared 155 (14 remaining
before this trial).

## 1. Novelty check (RESEARCH_RULES.md 0.22)

`data/external_macro/fred_cfnai.csv` is already owned (built for the FX & XAU/USD track's own Hypotheses
GBP/USD-JJ, EUR/USD-KK, USD/JPY-MM/NN — all tested against FX pairs' forward monthly *returns* via the
discount-rate/Fed-policy channel, later pooled into a Stouffer meta-analysis and confirmed robust via a
leave-one-out jackknife on the validation block, `reports/FXGOLD_CROSSPAIR_PHASE10_CFNAI_JJ_KK_MM_JACKKNIFE.md`).
**A full report search (`grep -ril cfnai reports/`) confirms CFNAI has never been tested against MNQ** — this
is a genuinely new predictor for this instrument, not a duplicate trial. It is also distinct in *mechanism*
from every predictor already tested on MNQ this session: the already-closed rates-channel family (FFF/GGG/HHH/
OOO/PPP — DGS10/DFII10/DGS2/ICSA/oil, all discount-rate-channel, all NOT SUPPORTED) tested single narrow
series; CFNAI is a broad 85-indicator composite/diffusion index of overall economic activity, and this trial
tests it via a **growth/earnings channel**, not the discount-rate channel already tried and found weak on MNQ.

## 2. Mechanism — growth/earnings channel, explicitly distinguished from the discount-rate channel

CFNAI (Chicago Fed National Activity Index, FRED series `CFNAI`, monthly, zero-centered — positive values
indicate above-trend growth, negative below-trend) is a broad summary of US economic activity. For an equity
index specifically, two channels are plausible and point in **opposite directions**, disclosed honestly here
before any result is seen:

- **Discount-rate channel** (already tested on MNQ via the closed FFF/GGG/HHH/OOO/PPP family, and via the FX
  track's own CFNAI trials): stronger activity → less Fed-cut urgency → higher real rates → a headwind for a
  growth-heavy index like the Nasdaq-100. This predicts a **negative** MNQ relationship.
- **Growth/earnings channel** (not previously tested on MNQ under any predictor): stronger broad economic
  activity → stronger forward corporate-earnings outlook → risk-on equity performance. This predicts a
  **positive** MNQ relationship, and is the standard macro-literature framing for a composite-activity-index-
  vs-equity relationship (distinct from the bond-market/FX framing where the discount-rate channel typically
  dominates and was the channel actually tested on the FX track).

**This trial tests the growth/earnings channel — predicted sign: POSITIVE.** The discount-rate channel's own
analogous claim (rates/yields → MNQ) has already been tested directly on MNQ this project (FFF/GGG/HHH/OOO/
PPP, all NOT SUPPORTED, mostly weak/null) — testing CFNAI's growth-channel framing is a genuinely distinct
claim, not a re-test of that already-closed family under a new name. If this trial fails, it does not license
retesting under the opposite (discount-rate) sign in this same round — that framing is already substantially
covered by the closed rates-channel family (RESEARCH_RULES.md 0.7).

## 3. Construction — frozen, mirroring the FX track's own already-established CFNAI convention

- Predictor: `cfnai_level[m] = CFNAI[m]` (the raw, already-standardized monthly level — not differenced,
  matching the FX track's own justification: a z-scored diffusion index's *level* already encodes
  above/below-trend growth directly, differencing it would discard rather than clarify that meaning).
- Outcome: MNQ monthly close resampled from the canonical M1 corpus (`resample(minute, "MS")`, this project's
  own already-established monthly-resample convention), `fwd_ret[m] = ln(close[m+1]) − ln(close[m])` — the
  return realized during month `m+1`, following month `m`'s own already-known CFNAI figure (released with a
  ~3-4 week lag, so using month `m`'s value to predict month `m+1`'s return is conservative and lookahead-free).
- Statistical tool: Pearson correlation (`scipy.stats.pearsonr`), one-tailed positive, α=0.05.

## 4. Sample period and split

MNQ's own corpus begins 2020-01, materially shorter than the FX track's 2008-2021 CFNAI dev window — disclosed
honestly, not worked around. Dev block: 2020-01 to 2023-12 (48 monthly observations). Validation block: 2024-01
to 2024-12 (12 monthly observations). The 2025 one-shot holdout remains untouched (already permanently spent
on an unrelated MNQ candidate this project, per this track's own standing record — not spent again here).

## 5. Decision rule

- Gate 1 (dev, n=48): Pearson r>0 AND p<0.05 → proceed to Gate 2. Otherwise NOT SUPPORTED, validation not
  touched.
- Gate 2 (validation, n=12): reported for transparency regardless of Gate 1's outcome; decisive only if Gate 1
  passes first.
- Both pass → SUPPORTED at the raw-edge level only (RESEARCH_RULES.md 0.2 — no entry/execution-layer claim implied).

**Explicitly disclosed in advance**: n=12 for the validation block is thin by this project's own standards —
any Gate 2 result, pass or fail, should be read with that power limitation in mind, exactly as this project has
already disclosed for several other MNQ monthly/low-frequency constructions (e.g. the pre-holiday effect,
Hypothesis LLLLL, this same round).

## 6. Self-test plan (before any real-data result is seen)

A synthetic boundary-case test verifying: (a) the monthly resample correctly produces one close per calendar
month from synthetic minute bars; (b) the `fwd_ret` alignment correctly uses month `m`'s CFNAI value against
month `m+1`'s realized return, not month `m`'s own contemporaneous return (no lookahead); (c) a synthetic
positively-correlated series produces a positive, significant correlation, and a synthetic uncorrelated series
does not.

## 7. Variant-budget logging

`hypothesis_id="H_MMMMM_cfnai_growth_channel_mnq"`, phase 5, `dev_2020_2023_then_validation_2024`. Trial 142
of 155.
