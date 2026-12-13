# Phase 5 — Hypothesis SS Pre-Registration: Real (TIPS) Yield Changes vs. MNQ Forward Returns

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_ss_real_yield.py` is run.

## 1. Novelty check (applying the lesson from this session's own XAU/USD H37 correction)

Full-text `Grep` across `reports/` for "real yield", "DFII10", "TIPS" returns hits **only** in XAU/USD-track
files (H5/H6, which tested nominal 10yr yield and real-yield sensitivity for *gold*, not MNQ — per RESEARCH_RULES.md
0.12, an XAU/USD test carries no evidentiary weight for MNQ and is not a prior MNQ trial). The MNQ track's own
already-tested "Treasury yield curve slope (10yr−3mo)" candidate (`EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS_2026-08-07.md`
Template A, `scripts/yield_curve_evidence_gathering.py`) used **nominal** yields (^TNX/^IRX) and tested the
curve's **slope** as a recession-probability/regime signal with an explicitly multi-month expected lag —
genuinely different from what this hypothesis tests (see §2). No prior MNQ trial has tested **real** (inflation-
adjusted, TIPS-derived) yield levels or changes against MNQ.

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6), and why this is NOT a re-test of the yield-curve candidate

The already-tested yield-curve-slope candidate is a **recession-signal** mechanism (an inverted curve predicts
future economic weakness, with a lag "measured in months," per that candidate's own documentation). This
hypothesis is a **discount-rate** mechanism, mechanistically distinct and expected to act on a much shorter
horizon: the real (inflation-adjusted) 10-year Treasury yield is the standard proxy for the risk-free real
discount rate applied to long-duration cash flows. Nasdaq-100 (MNQ's underlying index) is heavily weighted
toward long-duration growth/technology names whose valuations are disproportionately sensitive to the discount
rate — a mechanism extensively and publicly documented during 2022's real-yield-driven tech selloff. Named
loser: participants holding growth-tech exposure who do not immediately reprice for a shift in the real discount
rate, arbitraged by rates-aware macro participants who trade the equity-valuation implication faster.

**Critically, this mechanism implies a SHORT lag (days), not a multi-month one** — unlike the yield-curve
candidate's own recession-probability framing. This justifies testing short horizons (1d, 5d) as the *primary*
claim here, not merely as a "sanity check that should show nothing" the way the yield-curve candidate treated
them.

## 3. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 to 2023-12-31 (development block), resampled to
  daily close. Real yield: FRED `DFII10` (already downloaded, `data/external_macro/fred_dfii10.csv`, covers
  2003–2026 — no new data acquisition).
- **`real_yield_change[t]`** = `DFII10[t] − DFII10[t-1]` (daily change in the 10yr real yield, in percentage
  points).
- **`fwd_ret[t, h]`** = `MNQ_close[t+h] − MNQ_close[t]`, for h ∈ {1, 5, 20} trading days.
- **Predicted sign: NEGATIVE** — rising real yields (discount rate up) predict lower forward MNQ returns.

## 4. Statistical test

- `block_bootstrap_correlation(real_yield_change, fwd_ret)` at each horizon, block_size=max(h,1), n_bootstrap=5000,
  seed=0 — identical structure to the yield-curve candidate's own established MNQ methodology.
- **Primary horizon: 1-day** (the discount-rate mechanism's own natural, short-lag horizon). 5-day and 20-day
  reported as secondary/context, not gating.
- **Decision rule, fixed**: SUPPORTED iff primary (1-day) `p < 0.05` AND correlation is negative (matching the
  predicted sign). Otherwise NOT SUPPORTED. If a Gate-1 pass occurs, a Gate-2 cost-net check (implied trading
  rule vs. MNQ's own established point-cost assumptions) follows before any Category B/C classification, per
  this track's own standard practice.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Macro/discount-rate mechanism, natural timeframe of days (0.16's "macroeconomic forces" row, though this
specific sub-mechanism — a valuation discount-rate effect rather than a policy-regime signal — plausibly acts
faster than the table's general days-to-months macro range, justified explicitly in §2 above, not assumed).

## 6. Variant budget

MNQ trial 73 of the 75-trial budget (6 remaining before this trial; 5 after). Logged via `log_trial()`
regardless of outcome.
