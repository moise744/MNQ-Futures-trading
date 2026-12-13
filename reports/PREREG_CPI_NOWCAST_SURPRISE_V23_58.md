# §5.1 test #4: CPI surprise vs the Cleveland Fed nowcast (the public information state) → MNQ (pre-registered 2026-10-02, before computing)

**Why (owner requirement §5.1).**
- The market's expectation before CPI is built from public information. The Cleveland Fed's daily nowcast is its best-known free proxy.
- The surprise against that information state should explain MNQ's reaction better than a naive surprise does. And if the RTH session keeps moving on it, that move would be tradable.

**Data.**
- `data/prerelease/cleveland_nowcast/nowcast_month_2026-10-02.json` (clevelandfed.org webcharts, retrieved 2026-10-02): for each target month, the daily nowcast values and the "Actual" plotted on the release date.
- **Disclosures:**
  - "Actual" may be the current (revised, SA) value rather than the first print;
  - the nowcast history is taken as published.
- CPI release time is 08:30 ET (pre-market).

**Variables (2020-2025 releases only; 2026 = S2, not computed on).**
- s_now = actual headline CPI MoM − the nowcast on the day before release. s_core: the same for core.
- s_naive = actual − the previous month's actual.
- Windows:
  - W_pre = MNQ 08:29 → 09:29 (the reaction is already priced before the RTH open);
  - W_rth = 09:30 → 15:59 (tradable).

**Tests (family of 4, Holm; Spearman, predicted negative: hotter inflation → lower Nasdaq):**
- **C1:** s_now vs W_pre (the information-processing check).
- **C2:** s_now vs W_rth (tradable continuation).
- **C3:** s_core vs W_rth.
- **C4 (the §5.1 comparison):** |rho(s_now, W_pre)| > |rho(s_naive, W_pre)|, by bootstrap of the difference.

**Screens:** halves, years. A trade version for W_rth (sign set from 2020-22 only) net of 1.5 pt.


## RESULT (2026-10-02, `scripts/cpi_nowcast_surprise.py`)
- 156 CPI releases parsed (2013-2026; all on weekdays); 70 with MNQ data in 2020-2025. Mean |s_now| 0.10 vs |s_naive| 0.23: the nowcast is a far better expectation.
- **C1** s_now -> pre-open (08:29 -> 09:29): **rho -0.496 (p < .001)**, halves -0.42 / -0.48. The market prices CPI against the public information state, before the RTH open.
- **C2** s_now -> RTH: +0.087 (p .48) -> NULL. No tradable continuation.
- **C3** s_core -> RTH: **+0.253** (p .035, Holm .105), halves +0.24 / +0.52. The OPPOSITE of the predicted sign: the RTH session reverses the pre-open reaction. Post-hoc, frozen as CPIR1 and **REJECTED on S3** (see `FREEZE_CPIR1_V23_58.md`).
- **C4** nowcast vs naive surprise: |rho| +0.50 vs +0.36; difference +0.14 (bootstrap P(<=0) .14), not significant.
- Holm 0 / .48 / .105 / .28. Trade "short RTH if hot": -15.9 (halves +12.4 / -44.2).
- **§5.1 conclusion:** the pre-release information state (nowcast) is the right expectation measure, and the market uses it, but the information is priced pre-open. Nothing tradable in RTH.
