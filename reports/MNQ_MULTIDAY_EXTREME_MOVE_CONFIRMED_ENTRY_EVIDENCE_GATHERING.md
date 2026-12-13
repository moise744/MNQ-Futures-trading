# MNQ Multi-Day Extreme-Move Reversal: Confirmation-Based Entry — Makes It Worse, Not Better

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.131)
**Status:** Follow-up Stage 2-style entry refinement on the v22.128-129 candidate (real statistical existence, but MAE/MFE essentially at parity with immediate entry — no viable stop size). `scripts/mnq_multiday_extreme_move_confirmed_entry_evidence_gathering.py`.

## 1. Construction

Per Part II §II.2's own EDGE/MECHANISM vs. SIGNAL/ENTRY separation: the underlying mechanism is not re-tested here, only WHEN to act on it. Instead of entering immediately on the extreme move's own day, wait for the first subsequent day (within 5 trading days) whose own close-to-close return opposes the extreme move's own direction (a visible sign the reversal has begun) before entering.

## 2. Result — confirmation makes it worse, not better

| Block | n confirmed | Mean MAE | Mean MFE | MFE/MAE | Mean net P&L | Win rate | Max MAE |
|---|---|---|---|---|---|---|---|
| Dev | 143 (99.3%) | 326.5pt | 336.7pt | 1.031 | +41.6pt (p=0.238) | 51.0% | 893.0pt |
| Validation | 152 (97.4%) | 436.6pt | 395.9pt | **0.907** | **−5.7pt** (p=0.897) | 48.7% | 2,930.2pt |

Waiting for confirmation found a qualifying day in nearly every case (97-99%), but the result is WORSE across the board: development's own mean net P&L falls from +79.9pt (immediate entry, v22.129) to +41.6pt, and validation flips from a modestly positive (though non-significant) +35.8pt to outright NEGATIVE −5.7pt, with the MFE/MAE ratio now BELOW parity (0.907) in validation — the confirmation delay misses the best part of the reversal move without meaningfully reducing the worst-case adverse excursion (max MAE actually got larger in both blocks, 893pt and 2,930pt).

## 3. Interpretation and classification

**The confirmation-entry refinement is REJECTED** — it does not rescue the candidate, it actively hurts it, consistent with this program's own repeated finding elsewhere (e.g. `MNQ_CAA1`'s own stop-based delay tests) that waiting for a mean-reversion setup to "prove itself" tends to sacrifice the best entry price without proportionally reducing risk, since much of a genuine reversal in this kind of setup unfolds quickly. This closes off entry-timing refinement as a lever for making the multi-day extreme-move reversal practically tradable — neither immediate entry (MAE≈MFE, v22.129) nor confirmed entry (worse on both magnitude and risk) works. The underlying statistical-existence finding (MARGINAL) is unaffected; this is Stage 2 execution engineering, not a re-test of the mechanism.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
