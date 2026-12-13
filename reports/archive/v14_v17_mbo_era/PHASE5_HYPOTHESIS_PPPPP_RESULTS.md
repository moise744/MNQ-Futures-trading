# Phase 5 — Hypothesis PPPPP Results: NFP Release-Day Volatility Impact on MNQ

**Result: NOT SUPPORTED — a decisive, uninformative null, essentially exact zero.** Executed exactly as
pre-registered in `reports/PHASE5_HYPOTHESIS_PPPPP_PREREGISTRATION.md`; no definition or threshold was
changed after seeing output. Full script: `scripts/phase5_hypothesis_ppppp_nfp_magnitude_mnq.py`.

## 1. What was tested

Whether NFP release days carry a larger `|2-day reaction|` (from the release day's own RTH open through the
close 2 trading days later) than ordinary (non-NFP) trading days on MNQ — mirroring the FX & XAU/USD track's
own already-tested NFP-magnitude family, and directly extending Hypothesis IIIII's own already-closed
"does a scheduled macro event carry more magnitude than an ordinary day" question to a genuinely different
event type (a monthly labor release, not a policy decision).

## 2. Result

| Gate | Group | n | mean\|reaction\| | Difference | p |
|---|---|---|---|---|---|
| **Dev (2020-2023)** | NFP days | 46 | 0.01592 | — | — |
| | Ordinary days | 986 | 0.01630 | | |
| | | | | **−0.00038** | **0.8568** |

**A decisive, essentially exact-zero null, wrong-signed.** NFP release days show, if anything, a marginally
*smaller* mean reaction than ordinary days — the difference is negligible in magnitude and far from
significance. Gate 1 failed on both the sign and significance legs; validation was correctly never touched.

## 3. Interpretation

**MNQ shows no detectable scheduled-macro-event magnitude effect for NFP, echoing — not contradicting —
Hypothesis IIIII's own comparable finding for FOMC-meeting-tier magnitude on this same instrument.** This
result most closely resembles the FX & XAU/USD track's own USD/JPY-O finding for the identical construction (a
decisive, uninformative null), rather than EUR/USD's and GBP/USD's own genuinely informative, statistically
significant wrong-signed pattern (NFP days showing a smaller reaction there). Combined, MNQ has now shown
essentially no scheduled-event magnitude sensitivity across two structurally different event types (FOMC
meeting tier, IIIII; NFP release, PPPPP) — a genuinely different picture from the FX & XAU/USD track's own
much richer, more varied results across the same two event families on currency pairs, plausibly reflecting a
real difference in how equity-index futures absorb scheduled macro information relative to FX.

## 4. Disposition and next steps

**H_PPPPP is closed** at this specification. Combined with the already-closed FOMC-tier test (IIIII), this
project's own scheduled-macro-event-magnitude line of inquiry for MNQ shows no detectable effect across two
distinct event types — a coherent, informative null pattern rather than isolated failures. A CPI-release-day
version of this same construction (mirroring the FX track's own third leg of this family) is named as a
legitimate, distinct future candidate, not pursued in this same round given the budget's now-scarce state
(RESEARCH_RULES.md 0.21).

## 5. Variant budget

1 trial logged (`H_PPPPP_nfp_magnitude_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 145/155.**
