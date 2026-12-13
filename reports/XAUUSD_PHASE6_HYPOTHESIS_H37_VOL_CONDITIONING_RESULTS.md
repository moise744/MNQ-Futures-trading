# XAU/USD Phase 6 — H37 Vol-Conditioning Results: No Concentration Found

**Result: NO MEANINGFUL CONCENTRATION FOUND.** Executed exactly as pre-registered in
`reports/XAUUSD_PHASE6_HYPOTHESIS_H37_VOL_CONDITIONING.md`. Script: `scripts/xauusd_phase6_h37_vol_conditioning.py`.

## 1. Result

| Group | n | mean | p |
|---|---|---|---|
| Above-median prior-week range | 135 | +0.6063 | 0.1880 |
| Below-median prior-week range | 136 | +0.6049 | 0.0970 |

Unlike H35's own conditioning of H27 (which found real concentration in high-London-range days), **this split
finds essentially no difference at all** — the two groups' point estimates are nearly identical (+0.6063 vs
+0.6049), and neither is individually significant once the pooled n=272 sample is halved (both lose the
significance H37's own pooled test barely had, p=0.047 → p=0.19/0.10 in each half, a straightforward power loss
from halving the sample, not evidence of a real regime effect in either direction).

## 2. Interpretation

**Established fact**: prior-week realized price range does not meaningfully condition the weekly-gap-reversion
effect — it appears roughly uniform across volatility regimes, unlike H27's own PM-fix drift, which
concentrated clearly on high-London-range days (H35). This is a genuinely informative negative for the specific
conditioning hypothesis tested (not a re-statement of H37's own pooled finding, which stands unchanged) — it
rules out "the effect is really just a high-vol-week phenomenon diluted by noise in calm weeks" as an
explanation for H37's marginal cost-shortfall, at least along this particular conditioning axis.

## 3. Disposition

No further conditioning variants pursued on this specific H37 thread this session, consistent with 0.19's
degree-of-freedom discipline — one honest, well-motivated conditioning check was pre-registered and run; it
came back null, and iterating through further candidate conditioning variables looking for one that "works"
would be exactly the kind of undisciplined search this project's own standards exist to prevent.

## 4. Variant budget

Trial logged: `hypothesis_id="XAU_H38_h37_vol_conditioning"`, phase 6. XAU/USD trial count now **38 of 50,
12 remaining.**
