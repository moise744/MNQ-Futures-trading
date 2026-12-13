# External Academic Source: Mesfin (2026), "Structural Limits of OHLCV-Based Intraday Signals in MNQ Futures"

**Not a new hypothesis test.** A genuine mechanism-discovery find (RESEARCH_RULES.md §0.15, academic-research sourcing
category) — an independent, non-peer-reviewed preprint (arXiv 2605.04004, independent researcher, May 2026)
studying MNQ futures specifically. Rank-6 source per RESEARCH_RULES.md §0.12 (hypothesis generator/corroboration, never
an authority, regardless of its academic framing) — read and evaluated at that standing, not adopted on its
own say-so.

## 1. What the paper actually did, and found

Fourteen signal families tested on 947 days of 5-minute MNQ bars, 2021–2025. Standard applied to every signal:
T-statistic ≥2.0 on out-of-sample walk-forward results, ≥30 trades, positive net return after a fixed 2.0-point
round-trip friction cost, and consistent performance across all tested years. **Every one of the fourteen
signal families failed** — not because the underlying signals measure nothing, but because the maximum gross
edge across all of them (0.07–1.50 points/trade) never exceeds the 2.0-point friction floor.

**This is genuine, independent, methodologically rigorous corroboration of this project's own repeated finding**
across this session's intraday-microstructure candidates (IB extension, volume spike, CS-spread, POC migration
— all null) and the broader Cross-Asset/Intraday-Microstructure syntheses. A different researcher, different
exact signal set, different data window, same conclusion via the same kind of honest, cost-inclusive,
walk-forward discipline this project itself insists on.

## 2. Two named signals that looked strong — correctly NOT treated as leads

The paper reports two additional signals (RTH Confluence Signal, T=5.83, N=538; London Session Signal B, T=5.15,
N=289) that appear to clear all five criteria with a wide margin. **These are explicitly NOT part of the
paper's own tested falsification study.** The paper states directly: *"Two signals from a separate research
program are included here as positive controls. Their job is to confirm that the methodology is not just
rejecting everything. These signals were developed independently and are not the subject of this paper."*

**Correctly not pursued as candidates here**: these are unverified, self-reported results from the same solo
researcher's separate, unpublished work — not independently tested by this paper's own rigorous process, and
not verifiable without reconstructing a non-trivial GMM (Gaussian Mixture Model) regime classifier plus a
rolling Markov transition-probability estimator, a substantial modeling undertaking with no independent
verification that the "positive control" framing itself is honest or free of the same overfitting risk the
paper's own 14-signal study was designed to guard against. Per RESEARCH_RULES.md §0.12's own discipline, a source's
rank does not guarantee its own internal consistency — this is exactly that case, and the paper's *own* tested
methodology (rank-6, but methodologically serious) is trusted here; its untested, other-project claims are not.

## 3. One flagged near-miss — also correctly not pursued

"Gap continuation short" (short at 09:30 ET on a gap-down day with Kalman-filter-estimated velocity >2.5):
T=3.23, mean net +14.52 pts, 68.2% win rate — but **explicitly marked "FAIL – N<30" by the paper's own stated
criteria** (only 22 qualifying events across the whole 2021-2025 window). Not pursued: the author's own verdict
already disqualifies it, it requires implementing a Kalman-filter velocity estimator (real modeling complexity)
for a candidate too underpowered to trust even in principle, and it sits adjacent to this project's own
already-tested overnight-gap territory (Hypothesis Q, conditional overnight reversal, weekend gap — all closed).

## 4. The paper's own stated future direction — already covered by this project

The paper suggests tick-level data as the most promising extension, speculating some of these edges "actually
live" at sub-bar resolution. **This project has already tested exactly that territory using real MBO/tick data**
(the full two-book MBO microstructure framework, re-audited this session — `MBO_HYPOTHESIS_COMPLETE_AUDIT.md`
— confirms all 19 candidate mechanisms there are resolved). This external paper's speculative future direction
does not open new ground for this project specifically; it was already checked.

## 5. Disposition

**Filed as corroborating evidence, not a new candidate source.** Strengthens confidence that this session's
consistent intraday-null findings are not an artifact of this project's own specific methodology — an
independent researcher using different signals, data, and code reached the same structural conclusion. No new
hypothesis proposed from this paper; its one genuinely-tested near-miss is underpowered by its own author's
admission, and its two impressive-looking signals are unverified claims from outside the paper's own tested
scope. Source preserved at `reports/_mesfin_2026_mnq_structural_limits_extracted.txt` for any future reference.
