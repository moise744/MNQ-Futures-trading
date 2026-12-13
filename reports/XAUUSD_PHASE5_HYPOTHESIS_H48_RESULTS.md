# XAU/USD Track — Phase 5 — Hypothesis H48 Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED (FALSIFIED, wrong-signed, not significant).
**Trial:** the XAU/USD track's 49th genuine hypothesis test, per the disclosed correction below.

---

## 1. Disclosed construction bug, caught and fixed before the result was ever trusted or reported

The first execution of `scripts/xauusd_phase5_h48_intraday_bollinger_reversion.py` (logged
2026-08-23T09:09:53Z as `XAU_H48_intraday_bollinger_reversion`, trial_id 49 in
`reports/xauusd_variant_budget_log.jsonl`) reported **349,686** valid band-touch events — but the
script's own printed upper-touch (61,787) and lower-touch (61,841) counts summed to only 123,628,
a large, unexplained discrepancy noticed immediately rather than accepted at face value.

**Root cause, found via a standalone diagnostic on a 2003-2005 subsample** (this project's own
standing "verify new analytical code via a known boundary case before trusting it" discipline):
the Bollinger-band construction computes `upper = roll_mean + 2*roll_std` and
`lower = roll_mean - 2*roll_std` from a 20-bar rolling window. During flat/illiquid stretches
(common in the thin early-2003-era 5-minute XAU/USD corpus, and elsewhere) `roll_std` can be
exactly zero, which collapses `upper == lower == roll_mean`. When that happens, a bar whose close
equals that flat value spuriously satisfies **both** `close >= upper` and `close <= lower`
simultaneously, and both `upper_dev` and `lower_dev` evaluate to exactly zero — a meaningless,
non-genuine "touch" with a signed deviation of 0. Direct inspection of the 2003-2005 subsample
confirmed this exactly: of 53,455 nominally "valid" events, **37,403 had `signed_deviation`
exactly equal to 0** — a value that should be essentially impossible for a genuine floating-point
band distance, and consistent with tens of thousands of degenerate zero-variance windows
contaminating the signal with pure noise.

**Fix**: require `roll_std > 0` for a touch to be considered valid — added as an explicit
`valid_window` mask before the touch conditions are evaluated. This is a pure implementation
correction to an already-frozen construction (the band window, band width, bar interval, forward
horizon, predicted sign, and sample period are all completely unchanged from the pre-registration)
— not a re-specification of the hypothesis itself (RESEARCH_RULES.md 0.7/0.20). The corrected touch counts
now match exactly: 61,787 + 61,841 = 123,628, confirming the fix removed exactly the spurious
zero-deviation contamination and nothing else.

**Precedent for this handling**: this mirrors, in kind, this project's own MNQ-track JJJ
pooled-P&L correction and H10's day-of-week UTC-midnight bug — both real construction errors
caught and fixed before (JJJ: after, but disclosed and corrected) the result was trusted, with the
underlying hypothesis's own frozen construction unchanged. **Budget accounting**: the original
buggy run (trial_id 49, `XAU_H48_intraday_bollinger_reversion`) remains permanently in the
append-only ledger, explicitly disclosed here as an erroneous, superseded run — it is **excluded**
from the track's own real hypothesis count, exactly as this project's own MNQ-track precedent
excluded "3 confirmed-accidental duplicate re-logs" from its cumulative trial count. The corrected
re-run (trial_id 50, `XAU_H48_intraday_bollinger_reversion_CORRECTED`) is the trial actually
counted as this track's 49th genuine hypothesis — preserving the pre-registration's own stated "1
trial remaining after this one," not consuming an extra slot for fixing an implementation bug in
an already-pre-registered, not-yet-trusted test.

## 2. Mechanism and pre-registered construction (unchanged from pre-registration)

Intraday (5-minute) Bollinger-Band mean-reversion, motivated by Boris Schlossberg's own repeated
Kathy Lien Research Foundation claim that gold's dominant regime at scalping timeframes is
mean-reversion, not trend. 20-period rolling mean/std on 5-minute bars, 2×std bands, signal = band
touch (now correctly requiring genuine nonzero rolling variance), predictor = signed deviation from
the touched band, target = forward 10-bar (50-minute) log return, `block_bootstrap_correlation`
(block_size=20), predicted sign negative (reversion). Sample: development block only (2003-05-05 to
2018-12-31) — see `reports/XAUUSD_PHASE5_HYPOTHESIS_H48_PREREGISTRATION.md` for the full frozen
pre-registration, unmodified by this correction.

## 3. Corrected result

**Gate 1 (primary, statistical)**: n=123,628 valid band-touch events (61,787 upper + 61,841 lower —
now exactly matching, confirming the bug fix). `r = +0.0127`, CI = [-0.0055, +0.0312], **p = 0.1696**.

- **Not significant** (p >= 0.05) — fails Gate 1 outright.
- **Wrong-signed**: the correlation is positive, not negative — an upper-band extension predicts a
  further positive (not reversionary) forward return, and a lower-band extension predicts a further
  negative (not reversionary) forward return. The predicted direction (mean-reversion) is not
  supported even directionally, let alone significantly.

Gate 2 (cost-net check) is not reached — Gate 1 failed outright.

**DSR check** (mandatory per standing requirement): H48 Sharpe = +0.03308, naive PSR (vs SR=0) =
0.0000, expected max SR under null (N=50 trials) = +0.75016, **DSR = 0.0000** — the result carries
no evidentiary weight once benchmarked against the full trial history, consistent with its own
already-clear p-value.

## 4. Decision

**FALSIFIED — NOT SUPPORTED.** Per the frozen pre-registration's own decision rule, this closes
Hypothesis H48 as a clean, decisive null (not merely underpowered): a genuinely large sample
(123,628 events after the correction) shows no detectable short-horizon (50-minute) mean-reversion
relationship around 5-minute, 20-period, 2-standard-deviation Bollinger Band touches on XAU/USD —
if anything, a very weak, non-significant lean toward continuation rather than reversion.

**Interpretation, offered honestly, not chased further this round (RESEARCH_RULES.md 0.7)**: this
specifically falsifies the *literal, mechanical* Bollinger-Band-touch construction at this exact
bar interval, band width, and forward horizon — it does not by itself falsify Boris Schlossberg's
broader claim that gold's short-horizon regime is predominantly mean-reverting, which may still
hold under a different technical construction (a different indicator, a tighter or wider band, a
different forward horizon, or a construction that isolates genuine short-term price extensions more
precisely than a simple rolling-std band, which — as this very bug demonstrated — is vulnerable to
degenerate low-liquidity windows even after correction for the zero-variance edge case). A distinct,
freshly-constructed short-horizon reversion hypothesis (e.g., a percentage-extension-from-a-moving-
average construction, closer to the "Scalper" system's own already-logged Kathy Lien seed #more
specific mechanism) remains a legitimate, separate future candidate — not tested here, and not a
reopening of this closed hypothesis if pursued (RESEARCH_RULES.md 0.19, 0.22).

**XAU/USD variant budget: 49 of 50 genuine hypotheses used (1 buggy/superseded run disclosed and
excluded from this count, per the precedent above), 1 remaining.**
