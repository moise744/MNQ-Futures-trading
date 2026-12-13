# XAU/USD Phase 10 — H43/H46 CPCV Results: Broadly Stable (89.3% of Paths Positive), With One Disclosed Weak Region

**Result: the correlation is directionally stable across most of the sample, with one identified, named
weak/reversed region — not a uniform, rock-solid result, but a materially more reassuring picture than a
single pooled number alone would suggest.** Executed exactly as pre-registered in
`reports/XAUUSD_PHASE10_HYPOTHESIS_H43_CPCV.md`. Script: `scripts/xauusd_phase10_h43_cpcv.py`.

## 1. Result

Reference (pooled, full 2008–2022 combined period, fixed 0.0200 threshold): n=1,976, r=+0.1136, p=0.0000.

**28 combinatorial 2-group test paths** (8 contiguous ~247-day groups, all `C(8,2)` pairs):

| Metric | Value |
|---|---|
| Mean r across paths | +0.0996 |
| Median r across paths | +0.1199 |
| Std dev of r | 0.0920 |
| Min / Max r | −0.1975 / +0.2242 |
| Paths with r > 0 | **25/28 (89.3%)** |
| Paths with p<0.05 AND r>0 | 16/28 (57.1%) |
| Paths with r < 0 (wrong-signed) | 3/28 |

## 2. The one disclosed weak/reversed region

All three wrong-signed paths involve **groups 4 and/or 5**, and the single strongest wrong-signed result is the
`(4,5)` path itself: r=−0.1975, p=0.0000 — decisively negative. Mapped to calendar dates: **group 4 spans
2015-02-23 to 2016-12-20, group 5 spans 2016-12-22 to 2019-11-01** — together, essentially the entire
2015–2019 window, which this project's own regime taxonomy (`XAUUSD_EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS.md`
and prior corpus-audit work) already independently characterizes as gold's "range/recovery" regime, distinct
from the surrounding bull/crisis periods. This is stated as a descriptive observation, not a proven causal
explanation — no further test was run to confirm *why* this specific regime behaves differently, consistent
with this project's own honest-disclosure standard (the same treatment H_S's own unexplained 2022 H1 weak
period received).

## 3. Interpretation

**This is a genuinely more informative result than either extreme (uniform stability or total instability) would
have been.** 25 of 28 paths — spanning every combination that does *not* heavily weight the 2015–2019 window —
show the predicted positive relationship, and more than half are independently significant on their own. This
is not a fragile finding propped up by one lucky sub-period; it is a broadly stable relationship with one
specific, nameable, regime-concentrated exception. That the exception aligns with an already-independently-
characterized "quiet" gold regime (rather than falling in a random, unexplainable spot) is a mild point in favor
of the finding being a genuine, regime-dependent economic relationship rather than a statistical artifact —
though this is offered as context, not proof.

## 4. What this does and does not resolve

**Does not resolve the DSR tension from H46** — CPCV addresses estimate stability across sub-periods, a
different question from DSR's own Sharpe-magnitude-vs-trial-count correction. Both checks now exist for this
candidate and should be read together, not one substituting for the other.

**Does strengthen the overall evidentiary picture**: dev-block discovery (H43) → out-of-sample replication with
a larger effect (H46) → broadly stable across combinatorial sub-periods with one named exception (this check).
Three complementary forms of evidence, none individually sufficient for a Category C claim (per RESEARCH_RULES.md 0.5's
own full-toolkit requirement, DSR still unresolved), together making this the best-evidenced candidate this
project has produced on the XAU/USD track.

## 5. Variant budget

Not logged against the variant budget — Phase 10 validation-rigor diagnostic on an already-tested candidate,
matching H_S's own CPCV precedent.
