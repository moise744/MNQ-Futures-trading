# XAU/USD Track — Deflated Sharpe Ratio (DSR) Analysis Across All 21 Logged Trials

**Track:** XAU/USD. **Status:** methodology/validation work, applying RESEARCH_RULES.md 0.5's own required standard ("Report PSR first, then DSR... where multiple variants are compared") — never previously done in this track. No new hypothesis tested; this re-evaluates existing results under the correct multiple-testing lens.

## 1. Why this was necessary, and why it hadn't been done yet

Every XAU/USD hypothesis so far reported its own individual block-bootstrap p-value in isolation. **None of them accounted for the fact that 21 separate trials were run this session against the same corpus.** RESEARCH_RULES.md 0.5 is explicit that this correction is required, not optional, whenever multiple variants are compared — and this project's own MNQ-track history has already demonstrated exactly why: a result that looks solid on its own p-value can still be an artifact of how many things were tried. **No PSR/DSR module existed anywhere in the shared codebase before this**, despite being cited in reports going back to the MNQ track — a real, disclosed gap, now closed with a new, boundary-case-verified module (`engine/features/deflated_sharpe.py`).

## 2. Module verification (this project's own "verify via boundary case" discipline, applied before trusting new statistical code)

Three checks, all passing before this module was used on real data:
1. Pure noise (mean≈0): PSR ≈ 0.38–0.5 (correctly reflects weak/negative sample evidence, not falsely confident).
2. A strong, clean synthetic signal (mean=1, std=1, n=500): PSR = 1.0000 (correctly near-certain).
3. **The decisive check**: the best Sharpe ratio cherry-picked from 50 independent pure-noise trials gave a naive PSR of 0.9679 (looks spuriously excellent evaluated alone) but a DSR of only 0.2981 once properly deflated against the other 49 trials — confirming the module correctly "sobers up" a cherry-picked result instead of endorsing it.

## 3. A disclosed construction limitation

Most of this track's 21 trials logged their **raw underlying return series** (e.g., H5's raw monthly gold return), not the **signed strategy return** their own decision rule implies — only H1, H4, H14, H17, and H18 logged an already-signed series. For the trial *population* used to estimate the expected-maximum-Sharpe-under-the-null (the DSR benchmark), each trial's own logged series was used as-is — defensible, because for a hypothesis that never established a credible directional sign, an unsigned series is still a fair sample of "what this particular look could produce by chance." **For the specific candidate under evaluation (H2), the properly signed strategy return was re-derived from the original construction** (`trade_side = -sign(asian_return)`, applied to `london_return` — exactly H2's own Gate 2 formula), not taken from the as-logged raw series.

## 4. Result — the sobering headline

| | Value |
|---|---|
| H2 signed-strategy Sharpe (per-bet, unannualized) | **+0.03619** (n=2,869; skew +1.01; excess kurtosis +15.76 — genuinely non-Normal, PSR's skew/kurtosis correction is doing real work here) |
| Naive PSR (vs. benchmark SR=0) | **0.9755** — looks excellent evaluated in isolation |
| Expected max Sharpe achievable by chance across the 21 trials actually run | **+0.6399** |
| **DSR (H2's Sharpe vs. that benchmark)** | **0.0000** |

**H2's DSR does not merely fall short of the project's 0.95 confidence bar — it is essentially zero.** Once honestly corrected for having run 21 trials this session, there is no statistical basis to believe H2's true Sharpe exceeds what 21 independent looks at this corpus could produce by chance alone.

**Robustness check on the benchmark's own construction**: H12's own logged series (a volatility-difference statistic, not a price return, with a per-period Sharpe of +1.549 that dominates the 21-trial population's variance) is a genuinely different *kind* of statistic than the other 20 trials' price-return series — a legitimate heterogeneity concern for the benchmark calculation. Recomputed excluding H12 (N=20): expected-max-under-null drops to **+0.0932**, still comfortably above H2's own +0.0362, giving **DSR = 0.0010**. **The conclusion is robust to this caveat, not dependent on it** — H2 fails deflation either way.

## 5. What this means for H2's standing in this track

**H2's own individual block-bootstrap result (r=−0.075, p=0.005) is not wrong or fabricated** — it remains an honestly-computed statistical fact about that one test, run and reported before this deflation analysis existed. What changes is the **confidence this track should place in it as a real, still-standing finding** once the full 21-trial multiple-testing context is honestly applied: DSR says this project should not be more confident that H2 reflects a genuine effect than it would be about the best result from 21 independent coin-flip-style attempts. **H2's Category B classification (RESEARCH_RULES.md 0.17) is not retracted** — Category B was always a statement about single-trial statistical significance and cost-net magnitude, not about multiple-testing-adjusted confidence, and this analysis does not change H2's own reported numbers. But this finding should now always be cited **alongside** its DSR, not on its own p-value, in any future summary of this track's results (§6's honest-reporting discipline).

## 6. Standing methodology requirement, going forward

Every future XAU/USD hypothesis's return-series logging must include the **properly signed strategy return** (the actual realized return the pre-registered decision rule implies), not only the raw underlying-asset return, specifically so this DSR analysis can be re-run cleanly as the trial count grows — this was a real gap in 16 of this session's 21 trials, now disclosed and fixed going forward, not silently left as a limitation future sessions would have to rediscover.

## 7. Track status, updated

Twenty-one hypotheses tested (H1–H21). Zero Category C. H2 (Category B) and H20 (Category B) both remain statistically real at the individual-trial level but neither has been shown to survive proper multiple-testing deflation (H2 explicitly fails it here; H20 was not separately deflated in this pass but is a strictly smaller effect than H2 in relative terms and would be expected to fail at least as decisively). H12 remains a supported-descriptive-only regime fact (not subject to a tradability deflation question at all, since it was never a P&L claim). This track's honest headline, updated: **no finding in this track currently survives this project's own full validation standard (individual significance AND multiple-testing-corrected confidence) well enough to be called a validated edge.**
