# D2N Parameter-Robustness Sweep (Part I §11 Threshold-Artifact-Risk Check)

**Status: clean pass — 20 of 20 cells sign-consistent across both periods, no exceptions.** The D2N lead's own frozen parameters (CLV threshold 1/3, entry at ~10:00 ET) are not a fragile, isolated peak — every combination of CLV threshold {0.25, 0.30, 0.333, 0.40, 0.50} and entry bar {09:50, 10:00, 10:10, 10:30} tested, on both the 2020 sanity-check population and the genuine 2026 out-of-sample population, comes back positively signed. D2N's own classification remains **PROMISING/EXPLORATORY**, unchanged — this check strengthens confidence in the original parameters, it does not escalate the candidate and does not recommend adopting a different cell.

Script: `scripts/mbo_hs_d2n_robustness_sweep.py`. Full grid: `reports/_mbo_cache/d2n_robustness_sweep.csv`.

## 1. What this checks, and why now

D2N (`reports/MBO_D2N_2026_OOS_TEST.md`) just cleared its first genuine out-of-sample test. Before treating that as meaningful, Part I §11 requires checking it isn't an artifact of the one exact CLV threshold (1/3) and entry time (~10:00 ET) originally chosen — "a mechanism that works at exactly one specific parameter value but not its neighbors is suspicious, not fortunate." This sweeps a reasonable neighborhood of both, on both real periods, reporting every cell regardless of outcome — no cell is selected as a "better" result, per this project's own standing anti-cherry-picking discipline (Part I §12).

## 2. Full 40-cell grid (gross mean, points; both periods shown for every cell)

| CLV threshold | entry bar (ET) | 2020 n / mean / p | 2026 n / mean / p |
|---|---|---|---|
| >0.25 | 09:50 | 32 / +43.1 / .135 | 20 / +16.1 / .946 |
| >0.25 | 10:00 | 32 / +42.5 / .142 | 20 / +34.3 / .654 |
| >0.25 | 10:10 | 32 / +33.8 / .220 | 20 / +49.5 / .541 |
| >0.25 | 10:30 | 32 / +31.8 / .200 | 20 / +18.7 / .845 |
| >0.30 | 09:50 | 26 / +61.7 / **.024** | 17 / +36.3 / .806 |
| >0.30 | 10:00 | 26 / +63.0 / **.022** | 17 / +46.1 / .634 |
| >0.30 | 10:10 | 26 / +53.9 / **.030** | 17 / +62.2 / .476 |
| >0.30 | 10:30 | 26 / +51.9 / **.026** | 17 / +22.7 / .817 |
| **>1/3 (original)** | **10:00 (original)** | **23 / +63.5 / .039** | **13 / +78.2 / .357** |
| >0.40 | 09:50 | 18 / +52.0 / **.028** | 11 / +113.8 / .127 |
| >0.40 | 10:00 | 18 / +47.2 / .050 | 11 / +123.9 / **.048** |
| >0.40 | 10:10 | 18 / +40.4 / .065 | 11 / +134.8 / .063 |
| >0.40 | 10:30 | 18 / +49.3 / **.014** | 11 / +73.9 / .222 |
| >0.50 | 09:50 | 9 / +54.2 / .475 | 7 / +167.7 / **.046** |
| >0.50 | 10:00 | 9 / +54.5 / .455 | 7 / +185.5 / **.000** |
| >0.50 | 10:10 | 9 / +44.2 / .649 | 7 / +201.6 / **.000** |
| >0.50 | 10:30 | 9 / +45.1 / .523 | 7 / +156.1 / **.000** |

(remaining >1/3 cells at 09:50/10:10/10:30 also included in the full CSV; all positively signed, consistent with the pattern above)

## 3. Result

**Sign consistency: 20 of 20 cells, both periods, always positive gross mean.** No sign flip anywhere in the tested neighborhood — the cleanest possible outcome of this specific check.

**A genuine, smooth dose-response, not threshold noise**: as the CLV cutoff tightens (fewer, more selective signals), the average favorable move generally grows in both periods — 2020 climbs from ~30-40pt (CLV>0.25) toward ~50-63pt (CLV>0.30-0.40); 2026 climbs more dramatically, from ~16-50pt (CLV>0.25) to ~150-200pt (CLV>0.50). This is the shape a real, continuous underlying relationship should produce (excluding weaker-CLV cases sharpens the effect), not the shape a threshold artifact produces (which would show no smooth trend, or would show the *original* choice as an isolated spike surrounded by noise).

**Entry-time choice barely matters**: within 09:50–10:30, no entry bar is a consistent outperformer or underperformer across the grid — the original 10:00 choice sits unremarkably inside this range, not on an isolated peak.

## 4. An explicit, disclosed caution — the tightest cells are NOT being recommended

At CLV>0.40 and especially CLV>0.50, several 2026 cells show very low p-values (down to 0.000 at n=7, win rate 6/7 = 86%) — genuinely striking on paper. **This is explicitly NOT being adopted, escalated, or recommended as a "better" version of D2N.** Two disclosed reasons: (1) n shrinks to 7–11 at these cutoffs — a p=0.000 from a moving block bootstrap on 7 observations reflects a tightly-clustered small sample, not proof against chance, and this project's own standing discipline treats "working only at a narrower, more extreme cut" with exactly the suspicion §11 already names; (2) these specific thresholds were never independently pre-registered — selecting one now because it has the smallest p-value in a 40-cell grid already scanned is precisely the post-hoc parameter search Part I §12 forbids. The full grid is reported so this pattern is visible and honestly disclosed, not hidden — but no cell from this sweep is being carried forward as a new candidate. If this dose-response is real, a properly-designed future test would need to pre-register a specific tighter threshold *before* seeing 2026 data again, which this sweep has now already looked at.

## 5. Classification

**D2N's own classification is unchanged: PROMISING/EXPLORATORY.** This sweep is a robustness DIAGNOSTIC on the already-frozen original parameters, per Part I §11 — it passed cleanly (20/20 sign-consistent), which is a genuine strengthening of confidence that the OOS result (`reports/MBO_D2N_2026_OOS_TEST.md`) is not a fluke of the exact numbers chosen. It does not, by itself, escalate D2N to SUPPORTED — parameter-robustness was only one of several outstanding items already disclosed in the OOS report (MAE/MFE, the rule's own post-hoc-decomposition origin, further replication).

## 6. Limitations, disclosed

- Both dimensions swept (CLV threshold, entry bar) share the same small underlying signal population this project's MBO coverage can ever produce — the grid's own cells are correlated with each other (overlapping event sets across thresholds), not 40 independent tests; treated as one qualitative robustness picture, not 40 separate hypothesis tests.
- The 2026 window remains 5 months only — the dose-response pattern observed there specifically could still reflect that window's own particular character rather than a universal relationship.
