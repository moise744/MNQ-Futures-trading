# MNQ Initial-Balance False Breakout — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.222)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A failed-breakout test at the Initial Balance (IB) boundary — genuinely distinct from both the already-tested Initial-Balance-bias screen (v22.52, NULL, which used only which side of the IB midpoint price sat on, never a breakout/failure event) and the already-tested opening-range breakout screen (v19.11, NULL, which used the first break of the opening range without checking whether it subsequently failed).

**Mechanism, named loser, both tested equally**: FAILED-BREAKOUT-REVERSAL (a break of the IB that fails to hold and closes back inside within a short window signals a trapped participant, driving a reversal for the rest of the session) vs. CONTINUATION (even a temporarily-failed break reflects genuine, still-building pressure that eventually resumes in the breakout's own original direction).

## 2. Construction

`scripts/mnq_initial_balance_false_breakout_evidence_gathering.py`. RTH-only, pure OHLC. IB = first 60 RTH minutes' own high/low. A breakout event = the first subsequent bar closing beyond the IB; failure = within 15 minutes, a bar closes back inside the IB range. Forward target = the remainder of the session's own return (failure bar's own close to 16:00 ET), signed onto the negative of the original breakout's own direction (the reversal account's own predicted direction).

## 3. Result

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 501 | −0.000081 | 0.7900 | Continuation (ns, contradicts) |
| Validation (2023-2025) | 532 | −0.000271 | 0.3380 | Continuation (ns, contradicts) |

Both blocks lean continuation (contradicting the failed-breakout-reversal prediction), no sign flip, neither approaches significance.

## 4. Classification

**NULL.** Does not clear this program's own bar for MARGINAL (no significant cell in either block).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
