# MNQ: Fully Causal In-Progress Streak Shape — a Fresh, Independently-Designed Hypothesis

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.118)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used). **Explicitly NOT a continuation or fix of `MNQ_SMBR1`** — a genuinely new hypothesis built from first principles, per the owner's own standing instruction that any causally-executable variant of that idea requires fresh Discovery-phase validation, never a retroactive patch.

## 1. Motivation and design

`MNQ_SMBR1`'s own registered construction was found not causally executable (RESEARCH_RULES.md v22.100) because it defined its event at a streak's own RETROSPECTIVE final bar — a bar only identifiable as "final" by observing the NEXT bar fail to continue the streak, a genuine look-ahead. This screen asks a related but structurally different question, causal by construction from the start: does an ALREADY-IN-PROGRESS streak, whose own body-size shape is monotonic SO FAR (using only bars already observed), predict a fade?

`scripts/mnq_causal_inprogress_streak_shape_evidence_gathering.py`. **Causality, verified by construction**: the event fires at the FIRST bar where (a) a same-direction streak of length ≥3 exists ending at that bar, AND (b) every bar's own body size within the streak-so-far is monotonically non-decreasing ("accelerating-so-far") or non-increasing ("decelerating-so-far") up to and including the current bar. Nothing about whether the streak continues, extends, or breaks after this bar is ever used — a live trader observing bars one at a time would identify this exact same event at this exact same moment.

**Mechanism, named loser**: identical rationale to the original (non-causal) idea — an accelerating streak reflects a still-building momentum surge (favoring continuation, fade the losing side); a decelerating streak reflects waning conviction a fade can exploit (favoring reversal, late chasers the losing side). Both tested equally.

## 2. Result

| Shape | Dev 5m | Dev 10m | Dev 15m | Val 5m | Val 10m | Val 15m |
|---|---|---|---|---|---|---|
| Accelerating | not sig. | not sig. | not sig. | not sig. | not sig. | not sig. |
| Decelerating | not sig. | not sig. | not sig. | not sig. | not sig. | not sig. |

A clean null across every cell (n≈6,300-7,000 per cell, well-powered) — every point estimate is essentially zero (|mean| ≤ 0.000042).

## 3. Interpretation and classification

**NULL.** This is a valuable confirmatory finding, not merely a disappointing extra test: it independently corroborates, via a completely different (fully causal, first-principles) construction, what the two retrospective reformulations already found in v22.100 — the entire measured effect in `MNQ_SMBR1`'s own retrospective statistics was concentrated specifically in the knowledge of a streak's own eventual end, not in any observable, real-time property of an in-progress streak. **This closes off the entire "streak + body-shape" family of ideas as a viable live-executable edge on MNQ, in any causally sound form tested so far.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
