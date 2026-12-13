# MNQ — Phase 5 — Hypothesis DDDDD Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the twenty-second hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 132 of 135 used before this trial, 3 remaining — 2 remaining after this one.

---

## 1. Mechanism and motivation

**A joint (multivariate) regression combining Hypothesis XXXX's own validated predictor (VIX level) and
Hypothesis CCCCC's own validated predictor (XAU/USD's own realized range) — testing whether gold's own
realized volatility carries independent forward-MNQ-volatility information beyond what VIX already captures.
A genuinely new, additive research question, matching the precedent already established this session for
Hypothesis BBBBB (VIX + MNQ's own trailing range) — not a re-test of either already-closed individual
hypothesis.**

**Mechanism**: VIX and gold's own realized range are two structurally different measurements — VIX is a
forward-looking, options-market-implied expectation specific to US equity volatility; gold's own realized
range is a backward-looking, already-realized outcome in a structurally different (OTC, near-24-hour,
safe-haven-driven) market. If gold's own predictive power for MNQ's forward range operates purely through a
channel already captured by VIX (e.g., both simply reflect the same underlying "how much macro stress is in
the system today" signal), gold's own coefficient should weaken or vanish once VIX is included. If gold
instead reflects genuinely distinct information (e.g., dollar-strength or safe-haven-flow dynamics not fully
priced into US equity options), its own coefficient should remain significant net of VIX.

**Data**: identical to XXXX and CCCCC — VIX (`data/external_macro/fred_vixcls.csv`) and XAU/USD's own realized
range (`engine/xauusd_corpus.py`), both already owned (RESEARCH_RULES.md 0.11).

## 2. Construction, fixed in advance

- **Anchor**: MNQ's own trading-day calendar (each row is one MNQ trading day *D*, whose own RTH range is the
  outcome — the reverse indexing direction from XXXX/CCCCC's own forward-looking panels, chosen here so both
  predictors can be aligned to the identical target day cleanly).
- **Predictors** (both z-scored on the dev block's own mean/std, frozen, applied unchanged to validation):
  - `vix_close_z`: the last available VIX close strictly before day *D*.
  - `gold_range_z`: XAU/USD's own realized range on the calendar day immediately preceding day *D* (the last
    available gold calendar day strictly before *D*).
- **Outcome**: MNQ's own RTH range on day *D* itself.
- **Model**: joint OLS, `rth_range ~ const + vix_close_z + gold_range_z`, fit separately on the dev block and
  validation block.
- **Sample/split**: development block (2020-01-01 through 2023-12-31), validation block (2024) only if both
  dev gates pass.

## 3. Decision rule

**Primary claim under test: does gold's own realized range carry independent information net of VIX?**

**Gate 1 (dev)**: `gold_range_z`'s own coefficient, in the joint model, must be **positive** and
**statistically significant at p<0.05**. `vix_close_z`'s own coefficient is reported alongside for
transparency (matching this session's established honest joint-model convention) but is not itself gated — it
was already independently validated in Hypothesis XXXX.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on 2024
alone. Gold's own coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates** — meaning gold adds genuine, independent, out-of-sample-replicated
information beyond VIX.

## 4. Honest scope statement

**Raw EDGE-layer test only (RESEARCH_RULES.md 0.2), not a trading signal, even if SUPPORTED.** All four possible
honest outcomes are named in advance, per this session's own established joint-model interpretive convention:
(a) gold significant, VIX not — gold carries the real information, VIX was a proxy (implausible given VIX's
own much larger standalone effect, but reported honestly regardless of prior expectation); (b) VIX significant,
gold not — gold's own standalone effect was substantially explained by its correlation with VIX; (c) both
significant — gold provides genuinely incremental information beyond VIX, worth a combined future model; (d)
neither significant — unlikely given both individually passed their own standalone gates, but reported as-is
if it occurs. Given gold's own standalone effect (Hypothesis CCCCC) is already known to be materially weaker
than VIX's own (R² 0.028/0.018 vs. 0.167/0.176), outcome (b) is the most likely a priori — stated honestly in
advance, not as a prediction that determines the gate, which remains fixed regardless.

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The two predictors, the outcome, the joint model, and the
two-gate decision rule (on gold's own coefficient specifically) are all frozen as of this document.
