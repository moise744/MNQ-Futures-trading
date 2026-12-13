# MNQ Momentum Ignition (Directional Streak + Range Expansion) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.338+)
**Status:** Track B, a third fresh BASE mechanism this session, a Phase F-style controlled combination of two already-individually-tested components. Budget-free Discovery-phase, no variant budget consumed. **NULL.**

## 1. Motivation

Combines two already-individually-tested components per Part I §25's own Phase F guidance (controlled combinations of already-independently-interesting components, never combined before each has earned its own place): a 3-bar same-direction streak (v19.2, MARGINAL) and monotonic range expansion (v22.266, NULL, direction-agnostic). Neither prior screen required the other's own condition — this is a genuinely new combination.

**CONTINUATION account:** a directionally-aligned run that is also accelerating in range reflects genuine, still-building momentum, favoring continuation. **EXHAUSTION account:** an accelerating 3-bar burst is a climactic, unsustainable pace, favoring reversal. Both tested equally.

## 2. Construction

`scripts/mnq_momentum_ignition_evidence_gathering.py`. RTH-only, pure OHLC. Fires the first time a run reaches exactly 3 consecutive same-direction closes with strictly increasing bar range, at that 3rd bar's own close — fully causal, no forward confirmation (per the discipline learned at v22.100).

## 3. Result

| Block | CONTINUATION | EXHAUSTION |
|---|---|---|
| Dev (n=9,729) | ns at all 3, leans exhaustion (5m p=0.07 near-miss, 10m p=0.11) | mirror image |
| Validation (n=9,496) | ns at all 3, leans continuation at 10m/15m (opposite dev's own lean) | mirror image |

No cell approaches significance in either block. Development leans weakly toward exhaustion (two near-misses); validation leans the opposite way at the two longer horizons — a genuine sign inconsistency, not a fading real effect.

## 4. Classification

**NULL.** Neither the continuation nor exhaustion account is supported; the two blocks disagree in direction at 10m/15m.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
