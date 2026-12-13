# Phase 5 Results — Hypothesis KKKKKK (opening gap continuation, realistic entry)

**Disposition: NOT SUPPORTED — and decisively WRONG-SIGNED on the development block, not a null.** Once the
entry is repriced to the actual, realistically achievable RTH open (rather than the theoretical level H_FFFFFF
assumed), the "gap continuation" story does not merely weaken — it reverses.

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev mean) | mean, p, n | −6.5152pt, p=0.0065, n=412 | mean>0, p<0.05 | **FAIL — wrong-signed AND significant** |
| 2 (dev materiality) | mean | −6.5152pt | ≥2.0pt | **FAIL** |
| 3 (validation 2024, blind) | mean, p, n | +4.4401pt, p=0.4097, n=96 | mean>0, p<0.05 | **FAIL** — correctly signed but far from significant |

**Overall: NOT SUPPORTED**, per the frozen three-gate rule.

## Interpretation

Contrary to the mechanism's own stated prediction (a gap through yesterday's own RTH high/low continues, once
RTH price discovery resumes), the development block shows a **significant reversal (fade) effect instead**:
gaps beyond yesterday's own level tend to partially retrace over the following 10 minutes when measured from a
realistically achievable entry, not extend. Both direction subgroups lean the same way in dev — gap-up days
(long, n=247) show mean −5.62pt (p=0.036, individually significant); gap-down days (short, n=165) show mean
−7.85pt (p=0.078, a genuine near-miss) — neither subgroup shows any hint of the predicted continuation.
Validation reverses again, landing weakly on the *correctly-signed* (continuation) side (mean +4.44pt) but far
from significant (p=0.41), and its own subgroup breakdown is similarly inconsistent (gap-down shorts +10.80pt,
p=0.31; gap-up longs +0.95pt, p=0.87).

This directly resolves the question `PHASE10_FFFFFF_REPLAY_VALIDATION_AND_OVERNIGHT_GAP_CORRECTION.md` (§6)
left open: **the strong, clean overnight-gap signal found there (mean=+72.33pt, p=0.0000, 79.6% win rate) does
not survive repricing to a realistic entry — it was substantially, if not entirely, an artifact of measuring
the move from the (already-passed) theoretical level rather than from where a trade could actually be
entered.** Once priced from the real open, whatever is left is, if anything, a mild fade tendency in the
larger (dev) sample, not a continuation edge, and it does not replicate in the same direction in validation.

This also sits alongside, without contradicting, the already-closed Hypothesis NN (any non-zero overnight gap,
60-minute horizon, reversion predicted): NN found a well-powered, directionally-consistent-but-not-significant
lean toward reversion (p=0.38) across a broader, less-restrictive gap population. KKKKKK's own dev-block
result — a *significant* reversion effect specifically for the subset of gaps that cross yesterday's own RTH
high/low, at a shorter 10-minute horizon — is a genuinely different, more specific finding, not a duplicate,
but it is itself inconsistent across the dev/validation split and does not independently establish a tradable
reversion edge either.

## What this closes and what it does not

Closes the specific, freshly-pre-registered claim (continuation, realistic entry, this level-and-horizon
construction) as NOT SUPPORTED — and, together with the FFFFFF correction it followed from, closes the
question of whether H_FFFFFF's own overnight-gap subset represents a realistically capturable edge: **it does
not.** Per RESEARCH_RULES.md 0.7, the dev-block reversion finding is disclosed honestly here and NOT flipped into a new
same-session "gap reversion" hypothesis — a materially different, dev/validation-consistent reversion
construction would need its own fresh, independently pre-registered test, not proposed here.

## MNQ variant budget

Logged as trial `H_KKKKKK_opening_gap_continuation_mnq` in `reports/variant_budget_log.jsonl`. **MNQ variant
budget: 166 of 175 used, 9 remaining.**
