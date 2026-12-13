# MNQ Swing-Structure Break — Retest-and-Hold ("Break, Retest, Continue") — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.336+)
**Status:** Track B, a genuinely fresh BASE mechanism (not a conditioning cut), pivoting away from the now-exhausted conditioning-variable levers (reference-level activity-regime, 0/4; Roll-spread illiquidity, 2/5 partial). Budget-free Discovery-phase, no variant budget consumed. **MARGINAL — a real, decisive development-block effect (favoring REVERSAL, not the classic continuation account) that fades to non-significance in validation while staying correctly signed.**

## 1. Motivation

Tests the classic discretionary "break, retest, continue" pattern — never before tested as its own two-stage construction in this program. Genuinely distinct from every prior swing-point screen: the raw break (v19.6/19.8, MARGINAL after year-downgrade) tests the break's own immediate forward return; the reclaim screen (v19.10, MARGINAL) tests what happens when price fully crosses back through the broken level (a failure of the break). This screen tests the third, genuinely distinct outcome: price pulls back to retest the broken level and **holds** (does not cross back through it) — the textbook "successful retest" setup traders use as a higher-confidence continuation entry.

**CONTINUATION account:** a level that gets pulled back to and defended confirms genuine two-sided participation validating the break, a higher-confidence continuation signal than the raw break alone. **EXHAUSTION/REVERSAL account:** the retest itself reflects waning momentum (the break's own energy already spent pushing back to retest so soon), and a level merely "holding" on its own is not yet evidence the break will resume. Both tested equally.

## 2. Construction

`scripts/mnq_swing_break_retest_hold_evidence_gathering.py`. Reuses the frozen K=3 fractal swing-structure-break event population verbatim (v19.6). Within a causal 10-bar window after a break, a retest-hold event fires the first bar whose own low (up-break) or high (down-break) comes within a small tolerance of the broken level without that bar's own close crossing back through it — a genuinely causal, real-time-observable condition. Forward return measured from the retest-hold bar's own close, signed onto CONTINUATION (matching the original break) and REVERSAL (against it).

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=9,440) | **SIG all 3, NEGATIVE** (5m p=0.0013, 10m p=0.0000, 15m p=0.0020) — contradicts | mirror image, **SIG all 3, POSITIVE** — confirms |
| Validation (n=8,979) | ns at all 3 (5m p=0.17, 10m p=0.72, 15m p=0.60), same (negative) sign as dev | mirror image, ns at all 3, same (positive) sign as dev |

Development decisively favors the REVERSAL/exhaustion account, not the classic continuation ("break, retest, continue") account. Validation shows no significance anywhere but stays correctly signed (same direction as development) at every horizon — a fade, not a sign flip.

## 4. Classification

**MARGINAL for the REVERSAL/exhaustion account.** A real, well-powered, decisively significant development-block effect (n=9,440) that fades to non-significance in validation while remaining directionally consistent — the program's own well-established "real dev effect, fades in validation" shape. The classic "break, retest, continue" continuation account is actively contradicted in development, not merely unconfirmed — a genuinely informative negative result for one of the most widely-taught discretionary trading patterns.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
