# Phase 5 — Hypothesis GGGGG Pre-Registration: VIX-Conditioned Opening-Range Breakout (MNQ)

**Status: pre-registered, NOT YET TESTED. This document is written and frozen before any result is computed.**
Per RESEARCH_RULES.md 0.7/0.20, nothing below may be changed after seeing output.

---

## 1. Mechanism and motivation

This project's own Hypothesis XXXX (`reports/PHASE5_HYPOTHESIS_XXXX_RESULTS.md`) established a robust, repeatedly-
confirmed finding: VIX's own level genuinely predicts MNQ's forward intraday RTH range, stable across dev,
validation, and every year 2020-2024 individually (`PHASE10_HYPOTHESIS_XXXX_YEAR_BREAKDOWN.md`). Three
Stage-2 attempts to translate this into a risk-parameter overlay on the project's own two existing directional
strategies (Monday-RTH sizing, H_S sizing, H_S stop-width) all found no significant benefit — a real,
disclosed null, but not evidence the underlying volatility forecast is useless, only that overlaying it onto
an *existing, already-frozen directional signal's* risk parameters did not help.

**This hypothesis tests a structurally different translation**: using the VIX forecast as an **entry filter**
that identifies which trading days the market is expected to have an unusually large range, then trading a
**breakout construction specifically designed to capture that expected range** — a new signal/entry layer
built around the validated edge, not an overlay on an already-closed directional signal.

**Why an opening-range breakout, and why this doesn't merely re-run the already-closed Hypothesis C**: this
project already tested an *unconditional* 30-minute opening-range breakout (`PHASE5_HYPOTHESIS_C_RESULTS.md`)
and found a clean, unambiguous null (no horizon close to significant, sign alternating across horizons) —
explicitly attributed, before this trial, to a plausible staleness-gate explanation: an early-range break
carries no informational edge on an *ordinary* day, precisely because this is one of the most well-known
intraday techniques that exists and gets arbitraged away. **The mechanism tested here is different in kind,
not merely in parameter values**: the claim is not "opening-range breakouts work," it is "an opening-range
breakout may carry more informational content specifically on days an independent, already-validated
predictor says the market is more volatile than usual" — i.e., the range is less likely to be "used up" in
chop and more likely to reflect a genuine, sustained directional move, on the subset of days singled out by
the VIX filter. This is a genuine interaction/conditioning hypothesis, not a repetition of C's own
unconditional test. Disclosed differences from C, explicitly, not merely asserted: (1) explicitly VIX-
conditioned, C was unconditional; (2) a 15-minute reference range, not C's own 30-minute one; (3) an
immediate-entry, ATR-stopped trade construction matching this project's own established small-stop/1-minute
family (WWW/XXX), not C's own fixed-horizon markout measurement; (4) a mechanism-motivated 30-minute time
exit (not a markout horizon).

## 2. Construction, frozen before any result is seen

**Step 1 — VIX filter (day-level, computed using only pre-RTH-open information)**: reuse Hypothesis XXXX's
own exact, unmodified, already-fitted dev-block regression — no re-fitting, per RESEARCH_RULES.md 0.7:
```
vix_z = (vix_close - 22.836188605108052) / 8.463388502702527      # XXXX's own frozen dev-block mean/std
predicted_range = 225.12745579567766 + 48.62378765959594 * vix_z  # XXXX's own frozen dev-block intercept/coef
```
using the most recent VIX close available strictly before that trading day's own RTH open (matching XXXX's
own "day t VIX predicts day t+1 range" causal timing exactly). A day **qualifies** if
`predicted_range > 216.64646957398065` — XXXX's own dev-block **median** predicted_range, frozen from
dev-block data only, applied unchanged to both dev and validation blocks.

**Step 2 — reference range (on qualifying days only)**: the high and low of the first 15 RTH minutes
(09:30–09:44 ET inclusive, i.e. the first 15 one-minute bars of the session).

**Step 3 — signal**: starting from the 09:45 ET bar onward, the first 1-minute bar whose own **close** breaks
above the reference range's high (long) or below its low (short). At most one signal per qualifying day (the
first breakout, if any occur before the session's own 15:30 ET cutoff, leaving at least 30 minutes for the
trade to develop before the 16:00 ET close).

**Step 4 — entry**: at the **next** bar's own open (matching this project's own established WWW/XXX
convention — the signal is confirmed at bar i's own close, entry is bar i+1's own open, no lookahead).

**Step 5 — stop**: 1.5×ATR(20) (identical convention to XXX, causal, computed on 1-minute RTH bar ranges).

**Step 6 — exit**: whichever comes first — the stop, OR a fixed 30-minute time exit (mechanism-motivated: a
volatility-driven breakout plausibly needs materially more time to develop than a quick mean-reversion snap-
back; 30 minutes is chosen as a reasonable, disclosed, non-fitted reference point, matching Hypothesis C's own
already-used 30-minute horizon rather than inventing a new number), OR the RTH session's own 16:00 ET close.

**Step 7 — direction**: whichever direction breaks first — no assumed bias.

## 3. Sample, gates, decision rule

- **Dev block**: 2020-01-01 through 2023-12-31 (matching this project's own standard MNQ split).
- **Validation block**: 2024-01-01 through 2024-12-31, touched only if Gate 1 passes.
- **Materiality floor**: 0.5pt gross mean per trade (this family's own established convention, WWW/XXX/SSS).
- **Gate 1 (dev)**: mean trade return > MATERIALITY_FLOOR (0.5pt) AND `block_bootstrap_mean`'s own p<0.05.
- **Gate 2 (validation)**: same two conditions, tested only if Gate 1 passes.
- **Decision**: SUPPORTED only if both gates pass. Any other outcome is NOT SUPPORTED, reported honestly with
  the exact numbers, including a near-miss disclosed as such if applicable.

## 4. Verification plan before trusting any real-data result

Synthetic boundary-case tests before running on real data: (a) the VIX filter correctly classifies a
high-VIX-z day as qualifying and a low-VIX-z day as not; (b) the 15-minute reference range is computed
correctly from exactly the first 15 bars, not 14 or 16; (c) a breakout that occurs exactly at 09:45 fires
correctly; (d) the stop and 30-minute time-exit logic correctly picks whichever comes first, matching XXX's
own already-verified convention; (e) a day with no breakout before 15:30 ET produces no trade.

## 5. What this is and is not

This is a genuinely new signal/entry-layer test of an already-validated EDGE (RESEARCH_RULES.md 0.2's own sequencing
already satisfied — the raw VIX→range edge is independently established), not a re-specification of any
already-closed hypothesis (C, SSS-GGGG, or the VIX-engineering overlays). If NOT SUPPORTED, this closes this
specific construction; it does not by itself close the broader question of whether the VIX forecast can be
translated into *any* standalone tradable structure, and does not reopen or affect Hypothesis C's own frozen
disposition (RESEARCH_RULES.md 0.7/0.22).
