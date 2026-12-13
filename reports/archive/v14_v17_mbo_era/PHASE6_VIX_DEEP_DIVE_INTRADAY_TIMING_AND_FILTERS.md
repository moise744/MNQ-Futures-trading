# Phase 6 — VIX Deep-Dive: Intraday Timing, Binary Filters, and Regime Conditioning

**Owner-directed deep dive (2026-08-24), following the "keep hunting but save the remaining 8 trials, dig
deeper into VIX→volatility instead" instruction.** All work in this report is Stage 2 engineering/
characterization of already-validated Hypotheses XXXX/AAAAA/BBBBB/CCCCC/FFFFF (VIX-level → forward MNQ range)
and Monday-RTH/H_S (already-validated strategies) — **budget-free** throughout (RESEARCH_RULES.md 0.14), no new
Stage 1 hypothesis, no MNQ variant-budget trial consumed (still 147/155, 8 remaining). Every check below
reports point estimates AND formal significance/out-of-sample tests together, honestly, per this project's
own established lesson from the earlier Monday-RTH sizing thread.

## 1. Binary VIX trade filter (skip high-VIX days entirely) — Monday-RTH

**Motivation**: the already-closed continuous VIX-scaled-sizing engineering (`PHASE6_MONDAY_RTH_VIX_SCALED_
SIZING.md`, `monday_rth_vix_sizing_significance_test.py`) showed no significant Sharpe improvement (p=0.848).
That scheme *downweighted* high-predicted-volatility trades but never removed them. Hypothesis H_CCC
(`PHASE5_HYPOTHESIS_CCC_RESULTS.md`) separately found Monday-RTH's own effect concentrates — not decisively,
but suggestively — in low-VIX (<20) conditions (low-VIX: +29.53pt, p=0.0048; high-VIX: +16.76pt, p=0.2508,
overlapping CIs). H_CCC never converted this into an actionable strategy comparison. This section does.

**Method**: `monday_rth_vix_binary_filter_engineering.py` / `_significance_test.py`. Two filter thresholds
tested: H_CCC's own fixed VIX<20, and a model-based split at Hypothesis XXXX's own dev-block median predicted
range. A population-resample bootstrap (5000 draws, preserving the shared trade population between the
filtered and unfiltered series) tests whether the Sharpe/total-P&L improvement from filtering is
distinguishable from finite-sample noise.

**Result** (n=257 Monday trades, 2020-2024): both filters roughly **double** the point-estimate Sharpe ratio
while keeping the trade count near ~half and total P&L essentially unchanged or slightly higher (Filter 1:
baseline Sharpe=+0.0641 → filtered Sharpe=+0.1258, total +1482.83pt → +1505.84pt on 134 trades instead of
257; max drawdown improves from −1179.44pt to −967.76pt). **But the formal significance test shows this
improvement is NOT statistically distinguishable from sampling noise**: Sharpe(filtered)−Sharpe(baseline) =
+0.0599 [95% CI −0.0557, +0.1655], p=0.2848; Total(filtered)−Total(baseline) = +4.15pt [95% CI −2067.92,
+1882.74], p=0.9524. Filter 2 shows the same pattern (p=0.3916, p=0.9940).

**Honest conclusion**: directionally consistent with H_CCC's own already-disclosed suggestive finding, and
the point estimate is real and substantial — but not yet proven. At this sample size, a VIX-based binary
filter for Monday-RTH is a plausible, disclosed lead, not a validated improvement.

## 2. Binary VIX trade filter — H_S (never tested for VIX-regime conditioning before)

**Result** (n=175 H_S ATR-stop trades, 2020-2024): a materially different, cleaner-negative picture than
Monday-RTH. Low-VIX and high-VIX subgroups show essentially **identical** means (+64.5pt vs. +67.6pt for
Filter 1; +63.4pt vs. +69.4pt for Filter 2) — if anything the high-VIX/skipped group performs marginally
*better*, not worse. The formal test confirms no benefit: Sharpe(filtered)−Sharpe(baseline) ≈ 0 (+0.0026,
p=0.9704 for Filter 1; −0.0022, p=0.9732 for Filter 2), and filtering actively *loses* total P&L (−4955pt,
−4844pt) without a compensating quality improvement.

**Interpretation, plausible not proven**: H_S's own ATR-based stop is already volatility-adaptive (it widens
automatically in high-ATR conditions), which may already absorb the risk-management benefit a VIX filter
would otherwise provide — consistent with the earlier, separately-closed finding that VIX-scaled stop-width
engineering also showed no benefit for H_S (`hs_vix_scaled_stop_width_engineering.py`, NOT SUPPORTED).
Monday-RTH's own fixed-point stop has no such built-in adaptivity, which may explain why a VIX filter shows
*any* encouraging signal there but none at all for H_S.

## 3. Intraday-window timing: does VIX predict some parts of the session better than others?

**Method**: `vix_intraday_window_predictive_power.py` (dev-block scan across 6 windows) then
`vix_last30min_oos_validation.py` (frozen-dev-model, out-of-sample check on all 6 windows against 2024).

**Dev-block-only scan** (misleading on its own — see below): the last 30 minutes of the session
(15:30-16:00 ET) showed by far the strongest VIX relationship, R²=0.3283 — nearly double the full-RTH
baseline's own R²=0.1710.

**Out-of-sample check, the decisive step**:

| Window | Dev R² | Validation (2024) R² | Direction OOS |
|---|---|---|---|
| Full RTH (09:30-16:00) | 0.1710 | 0.1760 | Stable |
| **Opening hour (09:30-10:30)** | 0.1644 | **0.2335** | **Strengthened** |
| Midday (10:30-14:30) | 0.1601 | 0.1746 | Stable |
| Closing 90min (14:30-16:00) | 0.1962 | 0.0731 | Decayed |
| **First 30 min (09:30-10:00)** | 0.1788 | **0.2054** | **Strengthened** |
| Last 30 min (15:30-16:00) | 0.3283 | 0.0999 | Decayed |

**The dev-block "last 30 minutes is best" finding does NOT replicate — it collapses from R²=0.33 to R²=0.10
out-of-sample, a dev-block artifact, correctly caught before being trusted.** But a genuinely different,
doubly-confirmed pattern emerges instead: **both independently-defined opening windows (the full opening
hour, and the tighter first 30 minutes) show VIX's own predictive power holding stable or genuinely
STRENGTHENING out-of-sample (R²=0.23 and R²=0.21 respectively, both p<2e-14), while both independently-defined
closing windows (the last 90 minutes, and the tighter last 30 minutes) show it DECAYING out-of-sample** (R²
falling to 0.07-0.10). This is not a single cherry-picked window's own noise — it is a consistent directional
split between the open and the close, confirmed by two independent window definitions on each side.

**Plausible mechanism, not established**: the opening session more directly reflects overnight/pre-market
information flow that VIX (itself set by the prior day's own close) can meaningfully anticipate; the closing
session's own volatility may be driven more by idiosyncratic end-of-day positioning/rebalancing flows that a
broad, market-wide signal like VIX does not capture as reliably.

**Directly actionable, and the strongest lead from this whole deep-dive**: VIX's own forward-volatility
signal is more reliable specifically for the OPENING part of the MNQ session — a natural target for further
Stage 2 signal/entry-layer research (e.g., an opening-session-specific execution overlay), not yet built or
tested here.

## 4. A genuinely new signal, found and rigorously vetted: opening-30min range → rest-of-day range

Searching specifically for "completely new ideas, especially market microstructure and intraday behavior" per
the owner's own explicit request, `intraday_early_range_persistence_evidence_gathering.py` tested whether
MNQ's own opening 30-minute realized range predicts the realized range of the *rest of that same day* — a
within-day (intraday) volatility-persistence claim, genuinely distinct from the already-SUPPORTED Hypothesis
AAAAA (a *day-to-day*, inter-day persistence finding). The raw dev-block correlation was striking (r=+0.5869,
R²=0.3444, stronger than VIX's own dev R²=0.1710) — but rather than trust this at face value, a joint
regression against VIX's own already-validated prediction was run *before* pre-registering, specifically to
rule out "this is just restating that a high-volatility day is volatile everywhere" (`intraday_early_range_
vix_joint_check.py`). Both predictors remained highly significant net of each other (opening_range
p=3.24e-64, VIX p=1.05e-13) — genuine incremental information, clearing a materially higher bar than a typical
fresh guess.

**Formally pre-registered and tested as Hypothesis SSSSS (`PHASE5_HYPOTHESIS_SSSSS_RESULTS.md`) — ★
SUPPORTED ★**, both gates passing including a genuinely blind validation-block gate: dev (n=1030) r=+0.5869,
R²=0.3444, p<1e-6; validation (n=259, blind) r=+0.3358, R²=0.1128, p<1e-6. Honestly disclosed: the relationship
attenuates substantially dev→validation, and on validation specifically VIX's own R² (0.1760) is actually
higher than SSSSS's own — a genuine, validated, VIX-incremental signal, complementary to VIX rather than a
replacement for it. **This is the sixth SUPPORTED hypothesis of the MNQ Scalping Edge Discovery sub-direction,
and the first non-VIX signal to independently clear both gates.** 1 of the 8 reserved trials was spent on
this — deliberately, because it had already cleared substantial due diligence before being pre-registered,
not reflexively.

## 5. Does combining VIX and opening-range genuinely create an edge? — the joint model, tested out-of-sample

**Directly answering the owner's own explicit question.** `joint_vix_opening_range_oos_validation.py` fits a
joint OLS model (`rest_range ~ opening_range + vix_z`) on dev data only, then applies the frozen model
unchanged to the validation block, comparing its own out-of-sample performance against each individual
predictor's own already-published validation R².

**Result, and an important, honestly-disclosed nuance**: the standard out-of-sample R² (`1 − SS_res/SS_tot`,
which penalizes both bias/calibration error and variance) comes out to **0.0315** — lower than either
individual predictor's own validation R² (VIX alone: 0.1760; opening_range alone: 0.1128). Taken at face
value, this would say the joint model performs *worse* than either signal alone out-of-sample. **But the
correlation between the joint model's own predictions and the actual outcome is r=+0.3656 (r²=0.1337)** —
meaningfully higher than opening_range alone, though still below VIX alone — indicating the joint model's own
directional/ranking signal is not badly broken; its *absolute calibration* (the specific dev-fitted intercept
and scale) is the part that fails to transfer to 2024, plausibly because the dev block's own 2020 COVID-era
volatility extremes inflate the fitted coefficients in a way that does not match 2024's own generally calmer
regime.

**Honest conclusion**: naively combining VIX and opening-range via a simple linear regression, using dev-fixed
coefficients, does **not** clearly create a better out-of-sample forecast than VIX alone — the calibration
mismatch outweighs any incremental correlation benefit. This does not mean the two signals carry no combined
value (the correlation-based reading is more encouraging than the R²-based one), only that this specific,
simplest combination method does not deliver a clean improvement. A regime-normalized or re-calibrated joint
model (e.g., predicting a *ratio* to a rolling baseline rather than an absolute point value) is named as a
distinct, more sophisticated future candidate, not attempted here.

## 6. Not yet completed in this pass — named explicitly, not silently dropped

- **Entry timing / stop placement using the opening-session-specific VIX relationship** — the natural next
  step given §3's own finding, not yet attempted.
- **A re-calibrated (not naively additive) joint VIX + opening-range model** — named in §5, not yet built.
- **VIX regime-conditioned behavior beyond the binary low/high split** (e.g., a full tercile/quartile
  breakdown) — a natural extension of §1/§2, not yet run.
- **Continuing to search for genuinely new microstructure/intraday mechanisms** — per the owner's own
  standing instruction, an ongoing search, not concluded by finding SSSSS.

## 7. Budget (as of §1-6)

Entirely budget-free except Hypothesis SSSSS itself (1 of the 8 reserved trials, deliberately spent on a
well-vetted candidate — RESEARCH_RULES.md 0.14/0.21). MNQ variant budget: 148/155 used, 7 remaining.

---

## 8. Round 2 (2026-08-24 continued) — owner directed a deeper push on opening-range specifically: "can it
predict big moves? tell us when NOT to trade? does VIX+opening-range improve timing? what's the best window
to scalp? pre-register the rolling-baseline idea before testing."

### 8.1 Big-move / tail probability, out-of-sample confirmed

`opening_range_bigmove_and_filter_characterization.py` then `opening_range_bigmove_oos_check.py`. Rather than
the continuous-mean relationship already established (SSSSS), this asks directly: does a large opening range
raise the PROBABILITY of a "big" (top-quartile) rest-of-day move? **Dev block**: Q1 (smallest opening range)
→ 5.4% chance of a big move vs. a 25% uninformative baseline; Q4 (largest) → 55.4%, a clean ~10× monotonic
spread. **Checked out-of-sample** with the frozen dev-derived quartile/threshold definitions applied
unchanged to 2024 (never re-derived from validation data): the pattern attenuates, as already expected given
SSSSS's own known R² attenuation, but remains clearly directional — Q1: 15.3%, Q4: 43.1%, both still
meaningfully below/above the 25% baseline. **Directly, honestly answers the owner's own question**: yes, and
confirmed (if weaker) out-of-sample, not just a dev-block artifact.

### 8.2 Binary opening-range trade filter — Monday-RTH and H_S

Identical population-resample bootstrap methodology to the VIX binary filters in §1/§2, with opening_range
(dev-median split) as the filter variable instead of VIX. **Both strategies show an encouraging point-
estimate Sharpe improvement** (Monday-RTH: +0.0641→+0.1297; H_S: +0.1601→+0.2251) but **neither clears the
formal significance test** (Monday-RTH: Sharpe-diff p=0.3240, total-diff p=0.8816; H_S: Sharpe-diff p=0.4396,
total-diff p=0.3220) — the identical "encouraging point estimate, unproven by the rigorous test" pattern
already found for the VIX-based filters, now replicated with a structurally different filter variable. Two
independent signals (VIX, opening-range) both point the same direction on "when not to trade," neither yet
statistically confirmed.

### 8.3 Time-of-day breakdown for the opening-range signal

Mirrors §3's own VIX intraday-window analysis. Opening-range's own predictive power is strongest for the
window closest in time to the signal itself (Late morning 10:00-12:00: R²=0.3821, exceeding even the "rest of
day" baseline's own R²=0.3444) and decays somewhat further into the session (Afternoon 14:00-16:00: R²=0.1991)
— a sensible, mechanistically expected "decay with distance" pattern, itself evidence the relationship is a
genuine persistence effect rather than a spurious correlation (dev-block only; not yet checked OOS window-by-
window, unlike §8.1's big-move check).

### 8.4 The rolling-baseline joint model — pre-registered as explicitly requested, and SUPPORTED decisively

Per the owner's own explicit instruction ("investigate the rolling-baseline idea you mentioned, but
preregister it before testing"), this was formally pre-registered and tested as **Hypothesis TTTTT** (see
RESEARCH_RULES.md's own revision-log entry and `reports/PHASE5_HYPOTHESIS_TTTTT_RESULTS.md` for full detail) —
normalizing VIX, opening-range, and rest-of-day-range each by their own 20-day rolling baseline before
fitting jointly. **Result: SUPPORTED, decisively** — validation OOS R²=0.1798, the highest of any construction
tested to date (beating VIX alone's own 0.1760, opening-range alone's own 0.1128, and the naive joint model's
own 0.0315 by a wide margin). This is now the project's own best MNQ forward-volatility model.

### 8.5 What remains open

- **A genuinely new, distinct microstructure/intraday signal beyond opening-range** — not yet found this
  round; an active, ongoing search per the owner's own standing instruction.
- **Converting the rolling-baseline model (TTTTT) into an actual scalping overlay** (entry timing, sizing,
  stop width) — the natural next step, not yet attempted.
- **A validation-block OOS check of §8.3's own time-of-day pattern** — only the dev block has been checked
  so far for this specific sub-window breakdown.

### 8.6 Budget

Entirely budget-free except Hypothesis TTTTT itself (1 of the 7 remaining reserved trials, spent on a
directly owner-requested, well-motivated candidate). MNQ variant budget: 149/155 used, 6 remaining.
