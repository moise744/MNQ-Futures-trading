# Phase 5 — Hypothesis NNNNNNN Pre-Registration: XXX's Own Fast-Approach Bollinger Signal (ATR Stop), at a 19-Minute Hold

**Status: PRE-REGISTERED, BEFORE THE VALIDATION-BLOCK RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_nnnnnnn_xxx_19min_hold.py` is run past Gate 2. The dev-block result was already
examined during a Discovery-phase full grid sweep (`scripts/xxx_holdperiod_sweep_evidence_gathering.py`) —
explicitly permitted under RESEARCH_RULES.md 0.20 — but the 2024 validation block has NOT been touched at this
specific hold length and remains genuinely blind.

## Background — continuing the owner-directed KKKKKKK-family execution-timeframe investigation

Directly per the owner's own explicit instruction to stay focused on the Bollinger speed-of-approach near-miss
family (not broad hunting) and keep searching within the sub-30-minute range for something powerful. Already
established this session that KKKKKKK's own frozen speed filter, applied UNCHANGED to XXX (WWW's own sibling
with a wider, ATR-scaled stop) at the ORIGINAL 10-minute hold, does not cleanly transfer
(`XXX_SPEED_OF_APPROACH_EVIDENCE_GATHERING.md`, fast subset p=0.09). This trial asks a genuinely different
question: does XXX's own wider stop simply need a DIFFERENT hold period — not assumed to be 10 minutes, the
value tuned for WWW's own much tighter stop — for the fast-approach filter's own information content to
resolve.

## Full disclosure of the search process (RESEARCH_RULES.md 0.7's own transparency requirement)

A full, granular 1-to-30-minute grid sweep was run on XXX's own fast-approach construction (identical band/
speed-filter logic to KKKKKKK, but XXX's own 1.5×ATR(20) stop instead of the touch-bar-extreme stop), dev
block, n=4,702 (identical detected touches at every hold length). **Every result is disclosed**:

- **1 minute**: mean=−0.3512pt, p=0.0074 — decisively significant but WRONG-signed (disclosed, not chased).
- **2-8 minutes**: weak, not significant (p ranging 0.18-0.87).
- **9-17 minutes**: correctly signed, several near-misses, none independently significant at p<0.05.
- **18-23 minutes**: a genuine, coherent 6-point CLUSTER, not an isolated spike — 18m (p=0.0363), 19m
  (p=0.0319), 20m (p=0.0548), 21m (p=0.0653), 22m (p=0.0339), 23m (p=0.0406) — all six clear the 0.5pt
  materiality floor, four of six independently significant at p<0.05.
- **24-29 minutes**: weaker, not significant.
- **30 minutes**: p=0.0648, clears materiality, not independently significant.

**The global minimum within this cluster is 19 minutes** (mean=+0.9719pt, p=0.0319) — the specific value
pre-registered here, chosen for being the single best point within a genuine multi-point cluster, not an
isolated spike (the same threshold-artifact-avoidance logic already applied to Hypothesis MMMMMMM's own
9-minute choice for WWW).

## A disclosed, honest concern: genuine year-instability

Checked directly, not glossed over: at the 19-minute hold, year-by-year dev-block results are **2020: mean=
−0.45pt, p=0.63 (wrong-signed, not significant); 2021: mean=+2.31pt, p=0.0093 (correctly signed, significant);
2022: mean=+2.09pt, p=0.0238 (correctly signed, significant); 2023: mean=−0.53pt, p=0.47 (wrong-signed, not
significant)** — a genuine 2-of-4 split, materially weaker than WWW's own 3-of-4-correctly-signed pattern for
the original fast-approach filter. Neither "wrong" year is itself significant, so this is not the same severity
as a decisive within-block sign reversal (e.g. NFCI's own already-rejected raw-level construction, which showed
a significant WRONG-signed year) — but it is real, disclosed, and weighs against this candidate's own eventual
robustness regardless of how the formal dev-block gates below resolve.

## Construction

XXX's own frozen band/ATR-stop logic, KKKKKKK's own frozen speed filter (≥22.0pt), hold period changed to
**19 minutes**. RTH-only, genuinely sequential.

## Decision Rule (frozen, three gates)

- **Gate 1** (dev block): mean > 0, p < 0.05. Already known from Discovery: PASS (naive t-test p=0.0319; formal
  test below uses `block_bootstrap_mean`, which may differ slightly).
- **Gate 2** (dev materiality floor, 0.5pt): to be confirmed by the formal test.
- **Gate 3** (validation block, 2024, genuinely blind): **NOT yet computed.**

**Overall decision**: SUPPORTED only if all three gates pass. If any gate fails, NOT SUPPORTED — the 18-23
minute cluster has now been identified and its own single best point tested; no further point within this
already-examined cluster is pursued in response to this result (RESEARCH_RULES.md 0.7).

## Novelty (RESEARCH_RULES.md 0.19/0.22)

A genuinely new hypothesis variant (XXX's own construction at a specifically-selected hold period, distinct
from both XXX's own original 10-minute closed disposition and KKKKKKK's/MMMMMMM's own WWW-based constructions).
