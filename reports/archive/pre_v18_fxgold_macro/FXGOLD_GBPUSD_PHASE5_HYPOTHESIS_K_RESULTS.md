# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis K Results: Monday Day-of-Week Effect

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_K_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — weak in both directions, completing the three-pair Monday-effect family with no pair showing a real effect

## Gate 1 — Development block (2008-2021)

725 Monday trading days, mean daily return = −0.000227; 3,625 Tuesday-Friday days, mean = −0.000061.
Difference (Monday − Tue-Fri) = −0.000166, p=0.4580 — correctly signed (predicted negative) but weak, not
close to either significance or a genuine near-miss.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

154 Monday days, mean = +0.000255; 776 Tuesday-Friday days, mean = −0.000151. Difference = +0.000405,
p=0.2888 — wrong-signed, also weak.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation — completing the three-pair Monday day-of-week effect family

**A cross-pair comparison, now complete across all three pairs**:

| Pair | Dev diff | Dev p | Validation diff | Validation p |
|---|---|---|---|---|
| USD/JPY (Q) | −0.000294 | 0.1736 (near-miss, correct sign) | +0.000847 | 0.0612 (near-miss, wrong sign) |
| EUR/USD (K) | −0.000006 | 0.9988 (exact-zero null) | +0.000252 | 0.3304 (weak, wrong sign) |
| GBP/USD (K) | −0.000166 | 0.4580 (weak, correct sign) | +0.000405 | 0.2888 (weak, wrong sign) |

**No pair shows a genuine, statistically credible Monday effect, and no pair's own result rises to the level of
a strong near-miss on both gates.** GBP/USD's own result sits between USD/JPY's own noisier (if still ultimately
null) sign-flip pattern and EUR/USD's own essentially exact-zero development-block result — weak evidence in
the predicted direction on development, weak evidence in the wrong direction on validation, neither remotely
close to significance in either block. **This is a clean, uninformative null across the entire three-pair
family**, consistent with the classic academic weekend-effect literature — and the Kathy Lien corpus's own
specific equity-context "Monday sells off, Tuesday rallies" observation — simply not describing modern
major-pair FX behavior at this straightforward full-Monday-vs-rest resolution. No hypothesis's own disposition
changes (RESEARCH_RULES.md 0.7 — cross-hypothesis synthesis, not a reopening). The mirror "Turnaround Tuesday"
construction (an afternoon rebound specifically following a Monday/Tuesday-morning selloff, a narrower,
intraday-conditioned claim rather than a full-day comparison) remains a distinct, untested future candidate,
not chased this round.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=11`. **GBP/USD variant budget: 11 of 40 used, 29
remaining.**
