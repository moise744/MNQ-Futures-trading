# Phase 5 — Hypothesis HHHHH Pre-Registration: Intraday Gold-Shock → MNQ Same-Session Lead-Lag (5-minute)

**Status: pre-registered, NOT YET TESTED. Written and frozen before any result is computed.** Per RESEARCH_RULES.md
0.7/0.20, nothing below may be changed after seeing output.

---

## 1. Mechanism and motivation

Gold (XAU/USD) and MNQ (Nasdaq-100 futures) both react to fast-moving macro drivers — Fed commentary, dollar
moves, sudden risk-sentiment shifts — during a trading session. If one market's own participant base reacts
faster to a shared shock than the other's, an abnormally large, SAME-session gold move could carry genuine
short-horizon predictive information for MNQ's own immediately-following price action — a fast cross-asset
lead-lag/contagion effect, distinct from a slower, next-day macro-linkage story.

**Disclosed novelty check against this project's own already-closed gold-related MNQ hypotheses**:
- **Hypothesis CCCCC/DDDDD** (`PHASE5_HYPOTHESIS_CCCCC_RESULTS.md`) tested gold's own **realized RANGE** (a
  volatility-magnitude measure) at **daily** resolution predicting MNQ's own forward **RANGE** — SUPPORTED,
  but a magnitude-vs-magnitude relationship, not a directional lead-lag one.
- **Hypothesis H_KKK** (`gold_risk_appetite_mnq`) tested gold's own **daily RETURN** predicting MNQ's own
  **NEXT-DAY RETURN** — NOT SUPPORTED, decisively wrong-signed (gold up predicted MNQ up the next day, the
  opposite of the classic safe-haven-inverse-relationship this hypothesis had predicted).
- **This hypothesis is genuinely distinct from both**: it tests RETURN (not range) at an **intraday, 5-minute**
  resolution (not daily/next-day), specifically restricted to genuinely **abnormal** gold moves (not the
  average day), predicting MNQ's own **immediately following 5-minute window** (not the next calendar day). A
  fast, same-session lead-lag mechanism is a different causal story from a slower, next-day macro-linkage one,
  even sharing the same instrument pair.

**Predicted sign, reasoned in advance from this project's own prior evidence, not from intuition alone**:
H_KKK's own already-established (if counter-textbook) finding is that gold and MNQ move in the **same**
direction at the daily horizon in this project's own data (plausibly a shared response to dollar-weakness/
risk-on conditions, rather than a strict safe-haven inverse relationship). If a shared macro driver explains
that daily relationship, the same directional linkage plausibly operates at a faster, intraday timescale too
— **predicted sign: POSITIVE** (an abnormal gold move up predicts an MNQ move up over the next 5 minutes, and
vice versa for a move down).

## 2. Construction, frozen before any result is seen

- **Instruments**: XAU/USD (`engine.xauusd_corpus.load_range`/`resample`) and MNQ (`load_continuous_front_month`),
  both resampled to 5-minute bars, RTH only (09:30–16:00 ET), matching this project's own established
  RTH-restriction convention for this whole small-stop/intraday family.
- **No gold volume is used anywhere in this construction** (RESEARCH_RULES.md 0.3's own tightened FX & XAU/USD-track
  volume ban does not literally bind on the MNQ track, but this trial voluntarily follows the same discipline
  as a matter of consistency, since gold's own volume is not needed for this construction regardless).
- **Predictor**: gold's own 5-minute close-to-close log return, window t.
- **Abnormality threshold**: the top and bottom 10% (by absolute value) of the DEV-BLOCK's own 5-minute gold
  return distribution — a frozen, non-fitted, disclosed percentile threshold, applied unchanged to validation.
- **Outcome**: MNQ's own 5-minute close-to-close return, window **t+1** (the immediately following 5-minute
  window, genuinely sequential, no lookahead — gold's window-t return is fully known and closed before
  window t+1 begins).
- **Test**: Pearson correlation between gold's signed abnormal return (window t) and MNQ's return (window t+1),
  restricted to the qualifying (abnormal) windows only. `block_bootstrap_correlation` for significance.

## 3. Sample, gates, decision rule

- **Dev block**: 2020-01-01 through 2023-12-31. **Validation block**: 2024-01-01 through 2024-12-31, touched
  only if Gate 1 passes.
- **Gate 1 (dev)**: correlation is POSITIVE (matching the predicted sign) AND p<0.05.
- **Gate 2 (validation)**: same two conditions, tested only if Gate 1 passes.
- **Materiality**: this trial is a RAW EDGE test (RESEARCH_RULES.md 0.2's own sequencing — establish the raw
  correlation before any entry/exit construction), so no dollar/point materiality floor is pre-specified here;
  a follow-up entry/exit construction, if this raw edge is credible, would be a separate, freshly pre-
  registered hypothesis per 0.19, not decided in advance of seeing whether the raw edge itself is real.
- **Decision**: SUPPORTED only if both gates pass.

## 4. Verification plan before trusting any real-data result

Synthetic boundary-case tests before running on real data: (a) 5-minute resampling correctly aggregates a
known sequence of 1-minute bars; (b) the abnormality threshold correctly selects the top/bottom 10% of a known
synthetic return distribution; (c) the t→t+1 alignment is genuinely sequential with no lookahead (a change in
window t+1's own price does not affect which windows in t qualify as abnormal); (d) a calendar gap (e.g. a
day boundary between window t and t+1) is handled explicitly — disclosed decision: t and t+1 must be
CONSECUTIVE 5-minute RTH windows on the SAME trading day (a day-boundary case is excluded, not carried across
the overnight gap, since the mechanism being tested is explicitly a same-session lead-lag effect).
