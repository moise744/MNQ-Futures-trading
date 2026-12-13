# D2N — Sub-Population Concentration Check (Descriptive)

**Status: descriptive, no new hypothesis registered, nothing adopted.** Closes the last item flagged as outstanding in `D2N_CONSOLIDATED_EVIDENTIARY_RECORD.md`'s own "still missing" list. Asks whether D2N's own edge is reasonably spread out across day-of-week, calendar month, and distance-below-value-area-low, or concentrated in a narrow slice that a pooled average could be masking. Every cut below is reported as found — none is used to select a refined rule (Part I §12's own anti-post-hoc-rescue discipline applies in full).

Script: `scripts/mbo_d2n_subpopulation_concentration.py`. Data: `reports/_mbo_cache/d2n_2020_2026_oos_test.csv` (the 36-trade population, already computed) merged with `reports/_mbo_cache/hs_profile_2020.parquet` / `hs_profile_2026.parquet` (daily `close`/`prior_val`/`atr`, already computed). No new MBO extraction.

## 1. Day of week (breakdown day)

| weekday | n | mean (pt) | win% |
|---|---:|---:|---:|
| Monday | 11 | +109.45 | 72.7 |
| Tuesday | 6 | +164.92 | 83.3 |
| Wednesday | 4 | +50.38 | 50.0 |
| **Thursday** | **8** | **−46.34** | **37.5** |
| Friday | 7 | +64.75 | 71.4 |

Every weekday but Thursday is positive. Thursday stands out — and, checked against the two chronologically-separate periods, is **not** a single-period artifact: 2020's own 5 Thursdays average −49.30pt, 2026's own 3 average −41.42pt, both negative, both smaller in magnitude than the pooled all-days average of roughly +70pt in each period. This cross-period consistency is more credible than a single-year fluke would be, but n=8 total (5 and 3 split across the two periods) is still small enough that this could easily be noise — no formal significance test was run on this specific cut (8 observations is too few for a bootstrap result to mean much), and it is reported as a texture, not a finding. **Not escalated into a "skip Thursday" rule** — that would be exactly the kind of narrow, post-hoc condition Part I §12 flags as consuming research credibility without independent justification.

## 2. Calendar month (breakdown day)

| month | n | mean (pt) | win% |
|---|---:|---:|---:|
| Jan | 5 | −39.65 | 40.0 |
| Feb | 3 | +74.75 | 66.7 |
| Mar | 8 | +158.84 | 75.0 |
| Apr | 2 | +131.25 | 100.0 |
| May | 4 | +200.44 | 75.0 |
| Jun | 2 | +120.25 | 100.0 |
| Jul | 3 | +15.75 | 66.7 |
| Aug | 1 | +20.50 | 100.0 |
| Sep | 3 | −12.50 | 33.3 |
| Oct | 4 | −62.19 | 25.0 |
| Nov | 1 | +94.50 | 100.0 |

No usable pattern — with only 36 trades spread across 11 distinct months (1–8 per month, several with n≤3), this is far too thin to interpret at all; it is included for completeness, not because any month here means anything on its own.

## 3. Distance below value-area-low (ATR-normalized)

Breakdown-day close relative to the prior day's own value-area low, normalized by that day's own ATR, terciled across the full pooled sample:

| tercile | n | mean (pt) | win% | dist (ATR) range |
|---|---:|---:|---:|---|
| SHALLOW (just below VAL) | 12 | +116.42 | 75.0 | [0.01, 0.15] |
| MID | 12 | +79.50 | 66.7 | [0.15, 0.41] |
| DEEP (far below VAL) | 12 | +10.54 | 50.0 | [0.51, 1.46] |

A visually monotonic gradient — shallower breakdowns show a stronger edge, deeper breakdowns weaker — but **neither the DEEP-vs-SHALLOW block-bootstrap difference (−105.88pt, p=0.342, 95% CI [−194.60, +64.65]) nor the continuous correlation between distance-below-VAL and outcome (r=−0.154, p=0.559, 95% CI [−0.484, +0.229]) clears significance.** The gradient is a real, disclosed shape worth keeping in mind, not a confirmed discrimination — at n=36 (12 per tercile), a difference this size is well within what chance alone could produce.

## 4. Interpretation

None of the three cuts produces a statistically defensible discrimination. The distance-below-VAL gradient is the most visually suggestive (monotonic, mechanistically plausible — a shallow breakdown plausibly reflects a level genuinely still "in play," while a deep breakdown may already reflect a more decisive directional shift the reversion account doesn't apply to) but does not clear significance at this sample size; the Thursday weakness is cross-period-consistent but too small a slice (n=8) to trust on its own. Month is uninterpretable at this n. **None of the three is adopted as a refinement — this check exists to disclose whether D2N's own edge is concentrated or spread, and the honest answer is that no sub-population here can be distinguished from the pooled average with any confidence; the pooled 36-trade result remains the only defensible summary of what has been found.**

## 5. Classification

**Descriptive, not a hypothesis test.** Does not change D2N's own classification (PROMISING/EXPLORATORY). Closes the last outstanding item in the consolidated evidentiary record's own "still missing" list.
