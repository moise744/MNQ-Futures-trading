# Phase 5 — Hypothesis WW Results: H_S × Monday Interaction — NO CONFIRMED CONCENTRATION

**Result: NO CONFIRMED CONCENTRATION** on Monday signal days. Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_WW_PREREGISTRATION.md`. Full console output and script:
`scripts/phase5_hypothesis_ww_hs_monday_interaction.py`.

## 1. Result

| Group | n | mean | p |
|---|---|---|---|
| Monday signal days | 24 | +83.15 pt | 0.2580 |
| Non-Monday signal days | 117 | +62.26 pt | 0.1130 |

Monday's point estimate is somewhat larger than non-Monday's (+83.15 vs +62.26), but **neither group is
individually significant** on its own (both p > 0.10, both wide CIs comfortably including zero) — splitting
H_S's already-modest 141-event sample by weekday leaves each group too thin and too noisy to confirm or rule
out an interaction. Per the pre-registered decision rule, this is **not** classified as genuine concentration:
the Monday group's own p-value (0.258) does not clear the required significance bar on its own terms.

## 2. A descriptive observation, explicitly NOT elevated to anything

The full weekday breakdown (reported descriptively, exactly as pre-registered) shows Wednesday as the
individually strongest sub-group: n=33, mean=+190.75, **p=0.0020** — nominally far stronger than Monday's own
result. **This is disclosed and immediately flagged as not a finding of any kind**, for reasons stated plainly:
this hypothesis was deliberately pre-registered to test *only* the Monday split, specifically to avoid an
undirected fishing expedition across all five weekdays (§1 of the pre-registration). Noticing that a different,
untested split happens to look stronger after the fact is precisely the post-hoc pattern-mining RESEARCH_RULES.md
0.7/0.20 exist to prevent — especially here, where this is already the *second* layer of interaction-mining on
the same 2020–2023 corpus this session (raw-price Monday effect → H_S×Monday interaction → now an unregistered
H_S×Wednesday observation). Pursuing this further would compound, not resolve, the multiple-testing risk this
hypothesis's own pre-registration explicitly flagged as a caution before running. It is recorded here as a
Discovery-phase curiosity only, with an explicit recommendation not to spend further budget chasing it this
session.

## 3. Interpretation

**Established fact**: no confirmed Monday-specific concentration of H_S's own edge. **Statistical evidence,
honestly bounded**: with only 141 total events, splitting by weekday was always going to leave individually
underpowered groups — this result neither strengthens nor meaningfully weakens confidence in H_S's own
already-known marginal status, and should not be read as "H_S doesn't work on Mondays" any more than as "H_S
especially works on Wednesdays." The exploratory multiple-testing caveat stated in this hypothesis's own
pre-registration turned out to be exactly the right caution to have stated in advance.

## 4. Disposition

**Closed as NO CONFIRMED CONCENTRATION (RESEARCH_RULES.md 0.17 Category A for this specific interaction claim).** H_S's
own status is unaffected — its corrected, marginal (p=0.0560) pooled result remains the operative finding of
record. The Wednesday observation is filed as an unregistered Discovery-phase curiosity, not pursued.

## 5. Variant budget

Trial logged: `hypothesis_id="H_WW_hs_monday_interaction"`, trial_id 77, phase 5. Genuine MNQ trial count now
**74 of 75, 1 remaining.**
