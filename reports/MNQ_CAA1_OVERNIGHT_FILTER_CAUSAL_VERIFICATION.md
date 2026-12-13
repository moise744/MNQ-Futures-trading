# MNQ_CAA1 Overnight-Range Filter — Causal-Threshold Verification

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.228)
**Status:** Verification work on an already-diligenced Stage 2 entry filter. Not a new hypothesis, no variant budget consumed (MNQ-OHLC ledger unaffected, 3/60 used).

## 1. Motivation

Extends v22.227's own catch (the base `MNQ_CAA1` volume threshold was a whole-block quantile, look-ahead relative to any individual signal, since fixed and verified causal) to the overnight-range entry filter's own additional threshold: its LOW/HIGH tercile cutoff was likewise computed as `events["orange_ratio"].quantile(1/3)` — a single number from the entire dev or validation block's own event population at once. `orange_ratio` itself is already causal (a trailing 20-day rolling average, shifted); only the tercile cutoff applied to it was not.

## 2. Construction

`scripts/mnq_caa1_overnight_filter_causal_verification.py`. Combines the already-verified causal volume threshold (40-day trailing window, v22.227's own cleanest choice) with a genuinely causal trailing rolling quantile of the full daily `orange_ratio` series (not just the event subset), tested at three window choices (60/90/120 trading days).

## 3. Result — the filter's own edge survives fully under a causal threshold

| Orange window | Block | n | 5m p | 10m p | 15m p (registered horizon) |
|---|---|---|---|---|---|
| 60-day | Development | 227 | 0.0027 | 0.0000 | **0.0007** |
| 60-day | Validation | 245 | 0.0567 (ns) | 0.0140 | **0.0020** |
| 90-day | Development | 217 | 0.0193 | 0.0000 | **0.0000** |
| 90-day | Validation | 242 | 0.0300 | 0.0120 | **0.0007** |
| 120-day | Development | 206 | 0.0280 | 0.0000 | **0.0000** |
| 120-day | Validation | 243 | 0.0173 | 0.0093 | **0.0020** |

**All 6 cells at the registered 15-minute horizon are significant across every window choice tested, all positively signed, matching the original within-block-tercile finding's own sign with no exceptions.** The only non-significant cell in the entire grid is validation's own 5-minute horizon at the 60-day window (p=0.0567, a near-miss, still correctly signed) — the 10m/15m horizons clear significance there regardless.

## 4. Interpretation

Combined with v22.227's own verification of the base candidate's own volume threshold, **both of `MNQ_CAA1`'s own live-relevant thresholds are now confirmed causally implementable** — a genuine live decision function for the filtered candidate can be built entirely from trailing rolling windows, with no expected loss of edge relative to the research-only whole-block-quantile convention. This closes the last open causal-implementability question for this candidate before building actual live-signal code.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — verification work on an already-diligenced Stage 2 filter, not a new hypothesis test.
