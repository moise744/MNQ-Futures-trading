# Evidence-Gathering: Pre-Market Box Breakout — A Genuine, Consistent Near-Miss, Not Escalated

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `reports/PHASE1_VIDEO_
TRANSCRIPTS_NOTES.md`'s catalog-entries-18+ section (video 87, Scotty): *"consolidate into the open, box the
pre-market candle, and exploit the volume of the first opening candle... it's the box trade we trade in the
summer."*

## Novelty and construction

Confirmed genuinely distinct via full `reports/`/`scripts/` search: no prior construction boxes the PRE-market
consolidation and trades a breakout of THAT box's own boundaries — the already-tested, already-closed standard
ORB (`torb_evidence_gathering.py`, `regime_conditioned_orb_evidence_gathering.py`, both null) boxes the
POST-open range instead. H_VVVVV (the closest related prior work) used overnight RANGE *size* as a binary
regime filter on a separately-defined opening-window continuation signal — a materially different question
from trading a breakout of the box's own literal levels.

Operationalization (the source is anecdotal, no exact window stated — a disclosed, non-cherry-picked choice):
the pre-market "candle" boxed is the final 30 minutes before the 09:30 ET cash open (09:00-09:30 ET), mirroring
the already-established 30-minute ORB convention but applied to the window immediately BEFORE the open. Entry:
the first RTH bar whose close breaks outside the box's high/low. Neutral bar-derived stop + symmetric 1:1
target, RTH-close time exit — this session's established convention.

## Result

`scripts/premarket_box_breakout_evidence_gathering.py`, self-tested. Dev block 2020-2023: n=1,027 genuinely
sequential trades (≈1 per trading day), mean=**+1.67pt**, p=0.2712 — not significant, but **correctly signed
positive in ALL 4 dev years individually** (2020-2023, none individually significant, all positive) and both
sub-directions (box-breaks-up +2.37pt/52.6% win rate; box-breaks-down +0.87pt/51.4%). Win rate (52.0%) sits
modestly above the 1:1 R:R breakeven point (50%), consistent with the mildly favorable point estimate.

## Interpretation

A genuine near-miss, not a clean null and not a wrong-signed rejection — the 4-of-4-years-correctly-signed
consistency is a materially more encouraging pattern than most of this session's other candidates (which have
mostly shown either decisive rejections or a mixed year-by-year picture).

**A free follow-up magnitude-conditioning check, honestly disclosed rather than stopped at its own most
flattering cut**: a median split by box width (the pre-market consolidation's own high-minus-low) showed
narrow boxes stronger than wide ones (narrow: n=516, mean=+2.03pt, p=0.117; wide: n=511, mean=+1.30pt,
p=0.637) — superficially consistent with the source's own "consolidate into the open" framing (a genuinely
tight box, not merely any pre-market range). **But a finer tercile split did NOT replicate this cleanly**:
bottom tercile (tightest boxes) n=352, mean=+0.76pt, p=0.577 — *weaker*, not stronger, than the mid tercile
(n=332, mean=+2.74pt, p=0.205) — a non-monotonic pattern inconsistent with a genuine, robust dose-response
relationship. The bottom tercile's own year breakdown also shows a wrong-signed year (2021: mean=−0.77pt) and
a rapidly shrinking per-year sample (2022: n=23) once split three ways. **This magnitude-conditioning
refinement is disclosed as inconclusive, not adopted** — the median-split result is more likely a specific-
threshold artifact than a real, monotonic relationship, exactly the kind of pattern this project's own
threshold-artifact-risk bias check (RESEARCH_RULES.md 0.7) exists to catch before it is mistaken for a genuine
refinement.

Not chased further this round: the current MNQ variant budget (15 of 205 remaining) is scarce enough that this
project's own established discipline (RESEARCH_RULES.md 0.21, and this session's own repeated practice) is to disclose
an encouraging-but-not-yet-significant free screen rather than immediately escalate it, especially once its
own most promising apparent refinement has itself failed a robustness check. A future session could reasonably
spend one of the remaining trials on the base (unconditioned) construction directly, or investigate a
different, more mechanistically-motivated conditioning variable (e.g., the pre-market session's own volume, or
whether the box breaks in the SAME direction as the broader overnight trend) rather than box width alone.

## Disposition

Not escalated. **MNQ variant budget unaffected: 190 of 205 used, 15 remaining.**
