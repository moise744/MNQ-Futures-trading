# The "Reference-Level Activity-Regime" Entry Filter — A Standing Pattern

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.209)
**Status:** Methodological synthesis, consolidating v22.206-209. Not a new hypothesis. No variant budget consumed.

## 1. What was found

Two independent Stage 2 conditioning attempts this session, on this program's own two formally-registered Trial #1 candidates, discovered the same qualitative pattern using two structurally analogous but independently-built magnitude classifiers:

| Candidate | Reference level | Conditioning variable | Result |
|---|---|---|---|
| `MNQ_CAA1` (continuation-after-absorption) | Prior RTH day's own high/low | Overnight (Globex) range, relative to trailing 20-day average | LOW-range days: two-gate pass at 10m/15m, improved MAE/MFE (1.36–1.46 vs. base 1.09–1.14), net-of-cost significant in BOTH blocks individually, 6/6-year replication, clean 8-cell parameter-robustness pass |
| `XAUUSD_ARLB1` (Asian-range/London-breakout fade) | The Asian (Tokyo) session's own range itself | Asian range size, relative to trailing 20-day average | NARROW-range days: two-gate pass at ALL 3 horizons (6/6 cells, every one p=0.0000), improved MAE/MFE (1.26–1.48 vs. base 1.24–1.31), net-of-cost significant in validation, 6/6-year replication, effect size essentially FLAT across an 8-cell parameter-robustness sweep |

## 2. The generalizable idea

In both cases, the conditioning variable was **not** a generic magnitude classifier applied blindly (as the program's own earlier, largely unsuccessful conditioning attempts had done — clustering-ratio, GEX regime, VPIN, etc., tried repeatedly against these same candidates and others, mostly NULL) — it was specifically **the activity/range regime of the period immediately preceding, and structurally tied to, the candidate's own reference level**:

- For `MNQ_CAA1`, the reference level (prior-day high/low) is tested during RTH; the conditioning variable (overnight range) measures how much price moved in the *session immediately before* that level gets tested.
- For `XAUUSD_ARLB1`, the reference level *is* the Asian range itself; the conditioning variable measures the *size of that very same range*.

**The mechanistic account that emerges from both**: a *calmer* period leading into (or defining) the reference level produces a *cleaner*, more informative test of that level once the candidate's own event fires — consistent with a "less noise, more signal" account rather than the "coiled spring, more noise breeds a bigger reaction" account that this program's own earlier magnitude classifiers (range-persistence, overnight-volume→RTH-vol) established as generally true for pure volatility prediction. This is not a contradiction: the magnitude classifiers correctly predict that a quiet period is followed by continued quiet, and it is precisely *within* that quiet, low-noise continuation that a directional signal becomes cleanly readable — a volatile, noisy antecedent period drowns out the same signal.

## 3. Why this succeeded where many prior conditioning attempts failed

This program's own record includes at least 8 prior conditioning attempts on `MNQ_CAA1` and `XAUUSD_ARLB1` combined (clustering-ratio level ×2, clustering-ratio acceleration, GEX regime, spread-level, gap-efficiency-adjacent ideas) that found no reliable discrimination. The two that worked shared a specific structural property the others lacked: the conditioning variable was **mechanistically coupled to the reference level itself** (the same price action that either forms or immediately precedes the level the candidate's own signal is built around), not merely a generically "relevant" market-state variable applied without that specific structural link.

## 4. Standing recommendation for future candidate development

When developing or refining a level-based or event-based directional candidate on this program, **explicitly test conditioning on the activity/range regime of the period that forms or immediately precedes the candidate's own reference level**, before reaching for generic, unrelated regime classifiers (volatility level, GEX, clustering-ratio, etc.). This is now a standing, evidence-based heuristic — not a guarantee (the already-tested spread-conditioned breakout, v22.192-197, used a structurally similar idea and still failed on realistic costs; the discrimination itself is not accompanied by a structural cost problem in either of the two successes reported here, both real spread/point-value channels rather than an entry-cost-endogenous one), but a genuinely productive lead worth checking early in any future Stage 2 diligence pass.

## 5. Status of both filters

Both remain Stage 2 refinements on already-registered Trial #1 candidates — no additional variant budget consumed, and the base candidates' own classifications (both PROMISING/EXPLORATORY) are unchanged. Both are presented as strong, fully-diligenced candidates for the owner's own consideration: formal re-registration as filtered variants, or direct incorporation into each candidate's own standing Stage 2 execution design (alongside `MNQ_CAA1`'s own catastrophic stop, v22.33, and `XAUUSD_ARLB1`'s own analogous stop, v22.97).

Full pytest suite reconfirmed 270 passed throughout. Not logged against any variant budget — synthesis of existing Stage 2 work.
