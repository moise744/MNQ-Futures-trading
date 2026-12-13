# FSV robustness: a broader Nasdaq-100 basket (pre-registered 2026-10-01, before fetching or computing)

**Purpose (§19: test the idea, not one construction).** FSV-EXP/FSV1 used 9 mega-caps.
- If the mechanism is real (Reg SHO short volume reflects market makers filling buyers, so it measures broad buying pressure), a broader basket should show the **same signs**:
  - AGG → overnight negative;
  - AGG → next RTH positive.
- This is a robustness check on the same inspected period. It cannot confirm anything, and it **does not change FSV1's frozen rule**.

**Basket (fixed now).** 16 additional large NDX names, so 25 in total:
- the 9 from FSV;
- plus NFLX, ADBE, PEP, CSCO, AMD, INTC, QCOM, TXN, AMGN, INTU, HON, AMAT, SBUX, ISRG, GILD, MU.
- Survivorship caveat: the names are today's large-caps, applied to 2020-2025.
- Construction:
  - AGG25 = Σ short / Σ total over the 25;
  - AGG16 = the 16 additional names only, which is the cleanest independent check, since it contains none of the original 9.
  - Same z (60 days) and the same windows as v23.25.

**Tests (no Holm decision: robustness).**
- AGG16 and AGG25 → W0 (overnight) and W1 (next RTH): sign and Spearman rho, halves and years.
- **Pass (robustness):** AGG16 shows W0 < 0 and W1 > 0 in both halves.
- **Fail:** sign flips. FSV1's status would then be downgraded to MARGINAL (construction-specific).

**Data.** FINRA CNMS 2019-12..2025-12, re-fetched with the wider symbol list into `data/finra_short_volume/cnms_wide.csv`. 2026 is still not fetched.


## RESULT (2026-10-01, `scripts/fsv_broad_basket.py`): ROBUSTNESS FAIL -> FSV1 downgraded to MARGINAL
- 1,572 FINRA days (2019-10..2025-12), 26 symbols, 1,489 sessions.
- Bug caught: `g.T` is pandas' transpose, not the column "T". Fixed to `g['T']`; the same lesson was recorded earlier.
- Sanity: AGG9 reproduces v23.25 exactly (W0 -0.084, W1 +0.058).
- **AGG16 (the 16 independent names; correlation with AGG9 is 0.31):**
  - W0 rho -0.037 (p .16), negative in both halves (-0.02 / -0.05): weakly consistent;
  - **W1 rho +0.018 (p .48), halves -0.013 / +0.049: the next-session tilt does not generalise.**
- AGG25: W0 -0.085 (p .001); W1 +0.048 (p .06), halves +0.004 / +0.089. Driven by the mega-caps.
- **Pre-registered verdict: FAIL.** The next-session effect is specific to the 9 mega-caps, not a broad buying-pressure effect. **FSV1 downgraded from PROMISING/UNRESOLVED to MARGINAL** (construction-specific). Its freeze record stands for reference.
- The overnight-dip part has weak support from the independent names.
