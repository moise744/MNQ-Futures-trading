# Evidence-Gathering: Meta-Labeling a SECOND Primary Signal (Pre-Market Box Breakout) — Does Not Generalize, Informatively

**Not a pre-registered hypothesis test. No variant-budget cost.** Direct follow-up to ml5's own encouraging
meta-labeling result, testing whether the ARCHITECTURE generalizes beyond one specific signal, or was itself a
one-off. Primary signal, reused verbatim (RESEARCH_RULES.md 0.11): the already-disclosed, not-escalated pre-market box
breakout near-miss (`premarket_box_breakout_evidence_gathering.py`) — a structurally different construction
from ml5's own EMA-pullback trigger (a level-breakout, not a moving-average pullback). Identical meta-feature
set (`gex`, `vxn`, `vol_20d`, direction, day-of-week) and CV methodology as ml5, for a clean, controlled
comparison.

## Result

`scripts/ml6_metalabeling_premarket_box_evidence_gathering.py`. 1,269 primary-signal trades with valid
meta-features, win rate 52.0% (a much less imbalanced population than JJJJJJJ's own 24%). **The meta-
classifier shows essentially no real discrimination**: OOS accuracy 50.6% — actually SLIGHTLY BELOW the 51.9%
always-predict-win base rate. F1=0.5251 looks superficially reasonable but is expected purely from the near-
balanced class split, not evidence of genuine signal.

| Population | n | mean pts | p | win rate |
|---|---|---|---|---|
| Raw (unfiltered) primary signal | 1,032 | +1.7609 | 0.2653 | 51.9% |
| Filtered (meta-classifier predicts WIN) | 538 (52.1%) | +2.8518 | 0.2172 | 52.4% |

The filter retains essentially half the population (consistent with a classifier showing no real
discrimination) and the modest point-estimate improvement (+1.76pt → +2.85pt) is not accompanied by any
meaningful p-value improvement (0.265 → 0.217, both far from significance) — this is consistent with noise
from an essentially random near-50/50 split, not genuine signal extraction.

## Interpretation — an honest, informative negative, not a repeat of ml5

**Meta-labeling's own success on the EMA-pullback signal (ml5) does NOT generalize to this second, structurally
different primary signal.** The most plausible explanation, disclosed rather than hidden: **sample size**. This
primary signal fires roughly once per trading day (~257/year) versus JJJJJJJ's own much higher frequency
(~1,470/year, roughly 6x more) — with only 1,269 total trades to learn from (vs. JJJJJJJ's 7,222), the
classifier plausibly has too few examples to learn a genuine, generalizable win/loss pattern, especially given
this primary signal's own raw edge was already weaker and noisier to begin with (p=0.27 raw, vs. JJJJJJJ's own
p=0.069). Meta-labeling is not a universal fix — it appears to need a reasonably large, frequent primary
signal population to work with, a genuinely useful boundary condition to have found and disclosed rather than
assumed.

## Disposition

Closed. **MNQ variant budget unaffected: 191 of 205 used, 14 remaining.**
