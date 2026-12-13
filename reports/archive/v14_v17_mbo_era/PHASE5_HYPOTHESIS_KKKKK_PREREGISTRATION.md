# Phase 5 — Hypothesis KKKKK Pre-Registration: VIX-Conditioned VWAP-Extension Reversion (MNQ)

**Status: pre-registered, NOT YET TESTED. Written and frozen before any result is computed.** Per RESEARCH_RULES.md
0.7/0.20, nothing below may be changed after seeing output.

---

## 1. Mechanism and motivation

This project's own MNQ small-stop/1-minute family has repeatedly found that short-term momentum on 1-minute
bars tends to **reverse**, not continue (Hypotheses VVV, YYY, CCCC all found decisive reversal patterns,
though each was itself individually falsified relative to its own pre-registered CONTINUATION prediction —
RESEARCH_RULES.md 0.7 explicitly prohibits building a new hypothesis merely by flipping any one of their signs).
Separately, this project's single validated raw edge this session (Hypothesis XXXX) establishes that VIX
genuinely predicts MNQ's own forward range. **This hypothesis is a fresh, independently-motivated test**, not
a sign-flip of VVV/YYY/CCCC: it tests whether price extending significantly away from the session's own VWAP
— a genuine, exchange-recognized "fair value" reference (distinct from a purely statistical Bollinger band,
already extensively tested to exhaustion in this family, WWW/XXX/LLLL/KKKK/MMMM/NNNN) — is more likely to
revert specifically on VIX-flagged high-volatility days, when there is more session time/room remaining for a
genuine reversion to complete.

**Disclosed novelty check**: Hypothesis TTT already tested VWAP, but a structurally different claim — a
decisive VWAP **cross** predicting **continuation** away from VWAP (NOT SUPPORTED). This hypothesis tests the
opposite construction entirely: an **extension** away from VWAP predicting **reversion** back toward it, with
an added VIX-conditioning layer TTT never had. Genuinely distinct in both mechanism and construction, not a
repeat.

## 2. Construction, frozen before any result is seen

- **VIX filter**: identical to Hypothesis GGGGG's own frozen filter (reusing Hypothesis XXXX's own unmodified
  regression) — a day qualifies if `predicted_range > 216.64646957398065` (XXXX's own dev-block median).
- **VWAP**: computed causally from each RTH session's own open, cumulative volume-weighted average price,
  updated bar by bar.
- **Extension threshold**: `|close - VWAP| > 2.0 * ATR(20)` (matching this family's own established 2-sigma-
  equivalent convention already used for the Bollinger-band trigger, applied here to VWAP-distance instead).
- **Search window**: starts once both VWAP is meaningfully established and ATR(20) is available — bar 20
  onward (matching the already-learned lesson from Hypothesis GGGGG's own caught-and-fixed bug).
- **Signal**: the first bar (from bar 20 onward, on a qualifying day) whose close exceeds the extension
  threshold. Direction: FADE the extension (short if price is above VWAP+threshold, long if below
  VWAP−threshold).
- **Entry**: at the next bar's own open (matching the WWW/XXX family's own established convention).
- **Stop**: 1.5×ATR(20) (identical convention to WWW/XXX/LLLL).
- **Exit**: stop, or a 10-minute time exit, whichever comes first (matching WWW/XXX's own established
  convention for a reversion-style bet, shorter than GGGGG's own 30-minute breakout-oriented hold).
- **At most one trade per qualifying day** (the first extension event, if any).

## 3. Sample, gates, decision rule

- **Dev block**: 2020-01-01 through 2023-12-31. **Validation block**: 2024-01-01 through 2024-12-31, touched
  only if Gate 1 passes.
- **Materiality floor**: 0.5pt gross mean per trade (this family's own established convention).
- **Gate 1 (dev)**: mean trade return > 0.5pt AND `block_bootstrap_mean` p<0.05.
- **Gate 2 (validation)**: same two conditions, tested only if Gate 1 passes.
- **Decision**: SUPPORTED only if both gates pass.

## 4. Verification plan before trusting any real-data result

Synthetic boundary-case tests before running on real data: (a) VWAP is computed correctly on a known synthetic
volume/price sequence; (b) the extension threshold correctly triggers only when the 2×ATR(20) distance is
genuinely exceeded; (c) the fade direction is correct (short on an upside extension, long on a downside one);
(d) the stop/time-exit logic matches the already-verified WWW/XXX convention exactly; (e) a non-qualifying
(low predicted-range) day produces no trade regardless of how far price extends from VWAP.
