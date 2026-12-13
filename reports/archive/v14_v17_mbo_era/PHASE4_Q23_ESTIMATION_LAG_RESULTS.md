# Phase 4 — Q23/Q43 (Estimation Lag / Signature-Plot Floor) — Results

Pre-registration: `reports/PHASE4_Q23_ESTIMATION_LAG_PREREGISTRATION.md`, written and committed before any
number below was computed. New tool: `engine.features.significance.block_bootstrap_correlation` (paired-
block bootstrap, preserving lead-lag pairing). Run via `scripts/test_q23_estimation_lag.py`, reusing
`ContinuationRatioEstimator` (η) and `KyleLambdaEstimator` (λ) unchanged, fast window = 100 trades, slow
window = 1000 trades, checkpoints every 50 trades once both are warm. Same four 2020 days used throughout
this cycle, first 300,000 events each (discovery/falsification only, RESEARCH_RULES.md 0.20).

## Two separate findings, both load-bearing, pulling in opposite directions

### Finding 1 — the statistical lead-lag correlation is real, clean, and does not decay

**Every single tested combination — 4 days × 2 estimators × 4 horizons (0s/2s/10s/30s) = 32 of 32 — is
significant, and the correlation barely moves as the horizon grows from contemporaneous to 30 seconds
ahead:**

| Day | η corr: 0s → 30s | λ corr: 0s → 30s |
|---|---|---|
| 2020-01-02 | 0.316 → 0.307 → 0.294 → 0.296 | 0.385 → 0.419 → 0.418 → 0.416 |
| 2020-03-13 | 0.451 → 0.459 → 0.456 → 0.449 | 0.654 → 0.675 → 0.673 → 0.676 |
| 2020-06-15 | 0.336 → 0.301 → 0.279 → 0.318 | 0.484 → 0.514 → 0.532 → 0.534 |
| 2020-03-20 | 0.382 → 0.374 → 0.365 → 0.373 | 0.280 → 0.310 → 0.316 → 0.255 |

**This is not the shape the source document's fear predicts.** If a fast reading were "just noise until it
catches up" (the concern in RESEARCH_RULES.md's source material, §7: *"estimation lag may be fatal... if the regime
flips faster than we can measure it, the entire conditional structure is untradeable"*), the correlation
would decay sharply toward zero as the horizon grows. Instead it is essentially flat, and in several cases
(Kyle's λ on 2020-01-02, 2020-06-15) it is slightly *higher* at 30s than contemporaneously. **A 100-trade
fast reading carries real information about where a 1000-trade slow reading will be, up to 30 seconds
later, on every day tested, for both estimators.** This meets the pre-registered confirmation bar
comfortably — not on the minimum "2 of 4 days" required, but on all 4.

### Finding 2 — but the "fast" window is often not fast at all in wall-clock terms

| Day | Median wall-clock time for the 100-trade fast window |
|---|---|
| 2020-01-02 | **278.2 seconds (≈4.6 minutes)** |
| 2020-03-13 | 31.4 seconds |
| 2020-06-15 | 15.6 seconds |
| 2020-03-20 | 20.0 seconds |

**This is the practical constraint the correlation analysis alone cannot see, and it is severe.** Even on
the *busiest* day tested (2020-06-15), the median time just to accumulate the "fast" window's 100 trades
(15.6s) already exceeds two of the four tested lead-time horizons (2s, 10s). On the quietest day tested
(2020-01-02), it takes **nearly five minutes** to accumulate 100 trades — by the time a "fast" reading is
even available, it describes a regime state that is already minutes old, regardless of how well that
reading might correlate with the future once obtained. **The 15x range across just four days (15.6s to
278.2s) means "how fast is the fast estimator" is itself a highly regime-/liquidity-dependent quantity, not
a fixed property of the 100-trade window choice.**

## Interpretation — a genuinely nuanced answer to a question flagged as "possibly decisive"

**Both halves of this result are real, and neither should be dropped in favor of the other.** The source
document's specific fear — that a fast estimator's information *decays away* before it can be used — is
**not supported**; the statistical relationship is stable out to 30 seconds. But a different, equally
disqualifying practical problem is confirmed instead: **the wall-clock cost of even a "fast" 100-trade
window is itself highly variable and, on quiet days, far too slow to serve as a real-time regime trigger**
in any sense idea #12 could use it (idea #12's own operationalization requires detecting a regime flip with
enough lead time to enter a trade *before* the window that made the detection possible has already
consumed several minutes).

**This resolves idea #12's blocking condition with an actual answer, not a shrug**: idea #12 is not blocked
because regime information vanishes quickly — it is blocked because, on this corpus, reliably estimating
that information at all can itself take anywhere from 15 seconds to several minutes depending on the day's
activity level, and no version of "wait for 100 trades" is uniformly fast enough to be called real-time.
**A smaller fast window (e.g. 20-50 trades) is the natural next question this raises — does the
correlation-doesn't-decay finding still hold at a window small enough to be reliably fast even on quiet
days — but that is explicitly a new, separately pre-registered trial (tuning the window size now would be
exactly the "tune after seeing a result" move the pre-registration ruled out), not run here.**

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- Does not itself validate or unblock idea #12, idea #13, or any regime-conditioned use of #14/H22 — it
  establishes a measured *property* of two estimators at one specific window-size choice, which any future
  regime-conditioned strategy must now account for explicitly (report the window size used and its typical
  wall-clock cost, day by day) rather than assume away.
- Does not test whether the *absolute threshold* fade/follow classifications either estimator already uses
  (η<0.5/>0.5, session 15's work) are themselves reliable — only whether a fast/slow pair of the same
  estimator relate to each other over time.
- The 100/1000-trade window choice and the 2s/10s/30s horizons are one pre-registered convention: a smaller
  fast window is the obvious, motivated follow-up, not attempted here.

## Classification

**Q23/Q43: ANSWERED, with a genuinely two-sided result.** Statistical lead-time value: **CONFIRMED**
cleanly on all 4 days, both estimators — the source document's specific "information decays away" fear is
not supported. Practical wall-clock speed: **a real, now-quantified constraint** — 15x day-to-day variation,
with the slowest day requiring nearly 5 minutes for even the "fast" window, meaning idea #12's blocking
condition is confirmed as genuine on this corpus at this window size, for a different, more mundane reason
than originally feared (raw estimation *speed*, not information *decay*).

## Variant-budget bookkeeping

Foundational methodology work per the source document's own stated priority order (§10: *"test those two
first"*) — **no slot consumed. Cumulative trial count remains 11 of 18.**
