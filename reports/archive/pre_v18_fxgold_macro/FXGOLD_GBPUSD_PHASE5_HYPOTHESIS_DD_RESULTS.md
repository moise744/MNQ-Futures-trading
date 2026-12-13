# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis DD Results: Weekly Initial Jobless Claims (ICSA) — "Bad News Is Good News" Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_DD_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — the third and final leg of this replication, weak-but-correctly-signed in development, essentially flat in validation, closing the ICSA family across all three pairs with no pair showing anything close to significance

## Gate 1 — Development block (2008-2021)

n=730 ICSA weekly reports. Pearson correlation: `icsa_change` vs. forward 1-week GBP/USD return.

r=+0.0536, p=0.1481 — correctly signed (predicted positive), the strongest development-block point estimate
of the three pairs (USD/JPY-EE: r=−0.0257; EUR/USD-CC: r=+0.0021; GBP/USD-DD: r=+0.0536), but not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=155 ICSA weekly reports.

r=+0.0061, p=0.9403 — correctly signed but essentially flat, does not corroborate the (already weak)
development-block lean.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation — closing the ICSA family across all three pairs

**A completed three-pair table shows no pair reaching anything resembling a genuine near-miss**: USD/JPY-EE
(correctly signed, weak, dev r=−0.0257/validation r=−0.0617); EUR/USD-CC (correctly signed, essentially exact
zero, dev r=+0.0021/validation r=+0.0169); GBP/USD-DD (correctly signed, the strongest but still weak
development-block estimate, dev r=+0.0536/validation r=+0.0061). No pair shows a validation-block correlation
exceeding r=0.07 in magnitude. This is a clean, uninformative null across the entire family — weekly initial
jobless claims do not carry detectable 1-week-forward information for any of the three major USD pairs tested,
contrasted with MNQ-PPP's own comparably-constructed near-miss on equities (dev r=+0.1553, p=0.0970), which
remains the strongest single result in this specific predictor's own history across either track.

No hypothesis's own disposition changes as a result of this synthesis (RESEARCH_RULES.md 0.7/0.20 — cross-pair
synthesis, not a reopening).

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=30`. **GBP/USD variant budget: 30 of 40 used,
10 remaining.**
