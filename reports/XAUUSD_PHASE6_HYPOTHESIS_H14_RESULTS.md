# XAU/USD Phase 6 — Hypothesis H14 Results: Session-Reversal Effect Concentration — FALSIFIED (but mechanistically confirmatory)

**Track:** XAU/USD. **Phase:** 6 (regime/condition discovery, following up H2). **Pre-registration:** `reports/XAUUSD_PHASE6_HYPOTHESIS_H14_PREREGISTRATION.md`, frozen before this test ran.

## Result

**FALSIFIED under the frozen decision rule** (large-move half does not clear both significance and cost) — **but the underlying pattern is exactly what the mechanism predicted**, worth reporting in full rather than reduced to a bare pass/fail:

| Subset | n | mean realized return | p | mean worst-case cost | Clears cost? |
|---|---|---|---|---|---|
| **Large-move half (primary)** | 1,435 | **+0.4055** | **0.022** | 1.4444 | No |
| Small-move half (context) | 1,434 | +0.0094 | 0.922 | 1.3935 | No |

Compare to H2's own unconditional full-sample result: mean +0.2075, p=0.055. **Splitting by Asian-session move size roughly doubled the mean effect (0.21 → 0.41) and tightened the p-value (0.055 → 0.022) in the large-move half, while the small-move half collapsed to essentially nothing (mean 0.01, p=0.92).** This is precisely the pattern H14's mechanism predicted: a liquidity-driven-overshoot story should be strongest when the triggering move is largest, and negligible when it is small and routine.

## Why this is reported as a real, informative finding even though it doesn't change the deployment classification

This result **strengthens confidence that H2's underlying mechanism is genuine**, not an artifact of pooling: the effect isn't uniformly smeared across all Asian-session moves — it lives specifically where the liquidity-artifact story says it should. That is exactly the kind of internal consistency check RESEARCH_RULES.md 0.6/0.7 look for (does the effect behave the way a *real* mechanism, not a curve-fit, would behave under a theoretically-motivated split). But the honest, frozen decision rule (pre-registered before this test ran) requires the conditioned effect to clear real transaction costs to be classified as tradable, and even at roughly double the unconditional size, +0.4055 points is still well short of the 1.44-point round-trip cost. **The mechanism appears real; it is still not economically exploitable at minimum size, even in its strongest identified regime.**

## Disposition

**Closed as falsified for deployment purposes (no Category C reached).** This does **not** reopen H2 (0.22 — a new instrument-level question about H2's own mechanism, already logged as a new hypothesis per 0.19, not a reopening) and does not change H2's own Category B classification, which stands as reported. A further conditioning attempt (e.g., an even more extreme move-size threshold, or combining with H12's FOMC-proximity finding) would be a new, separately-justified variant — not pursued automatically here merely because this one came close in relative terms; per 0.7, "came closer" is not itself a justification to keep searching without a fresh, independently-motivated reason.

## Variant budget

Trial logged: `hypothesis_id="XAU_H14_session_reversal_large_move_conditioning"`, trial_id 14, phase 6. **Cumulative XAU/USD trial count: 14 of 50 declared.**

## Track status

This closes out the readily-testable Phase 5 queue and its first Phase 6 follow-up. Remaining Phase 4 candidates (ETF flow, safe-haven co-movement, miner equities, central-bank demand) all require new external data with already-flagged real limitations. Fourteen trials in: one Category B (H2), one supported-descriptive-only (H12), one mechanistically-confirmatory-but-still-not-tradable regime study (H14), eleven clean falsifications (H1, H3–H11, H13). No Category C edge found yet in this track.
