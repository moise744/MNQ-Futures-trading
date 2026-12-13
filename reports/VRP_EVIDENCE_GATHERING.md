# Evidence-Gathering: Variance Risk Premium (VRP) — Closed After Catching Two Real Methodological Issues

**Not a pre-registered hypothesis test.** `MECHANISM_DISCOVERY_2026-08-07.md` Candidate 1, the strongest survivor
of the latest mechanism-discovery pass. **Result: does not hold up, once checked properly — and the process of
checking it properly caught two real mistakes before either could have led to a false conclusion.**

## 1. The claim and construction

Bollerslev, Tauchen & Zhou (2009) and a 2025 *Journal of Futures Markets* paper: the gap between implied
variance (options market's forward expectation) and realized variance (what actually happened) is a real,
time-varying risk premium with documented forecasting power for subsequent equity returns. Constructed
causally: VRP_t = (VIX_t/100)² − trailing 21-trading-day realized variance of MNQ's own returns, both terms
knowable at time t. Zero new data cost (VIX + MNQ OHLCV, both already owned).

## 2. Mistake #1, caught before trusting anything: inflated significance from overlapping windows

The first pass used plain `pearsonr`/`ttest_1samp`, treating each day as an independent observation. But
5/20/60-day forward returns overlap almost completely from one day to the next — this badly overstates
significance, the same "bets vs. raw count" issue this project's own methodology has always required
block-bootstrap correction for. **The first-pass 20-day result looked strongly significant (naive p=0.0038) —
after correcting with `block_bootstrap_correlation` (block size = horizon), it is not significant at all
(p=0.295).** None of the three horizons' full-range correlations survive correction:

| Horizon | r | Naive p | Block-bootstrap p |
|---|---|---|---|
| 5d | −0.006 | 0.863 | 0.975 |
| 20d | +0.093 | **0.004** | 0.295 |
| 60d | +0.032 | 0.334 | 0.705 |

## 3. What survived the first correction, and mistake #2

The extreme-decile check (top 10% VRP days) survived block-bootstrap correction at 20d (p<0.0001) and 60d
(p=0.046) even after fixing mistake #1. This looked like a genuine, if nonlinear, tail effect. Testing whether
it held within 2023 alone versus 2020-2022 combined, both subsets showed large, significant effects — initially
reassuring, unlike VIX/SKEW's clean sign-reversal instability.

**But this used a per-period-recomputed quantile threshold** (top 10% *within* each tested subset), not a
single, fixed, full-sample cutoff — a second, subtler methodological inconsistency, different from the causal
trailing-percentile convention used for VIX/SKEW. Redone with one fixed full-sample threshold, broken out by
individual year:

| Year | n (high-VRP days) | Year's own mean | High-VRP mean | p |
|---|---|---|---|---|
| 2020 | 63 | +317.99 | +511.39 | 0.066 (not significant) |
| 2021 | 25 | +168.72 | +568.02 | **0.0000** |
| 2022 | 8 | −307.80 | +191.72 | 0.370 (not significant, tiny n) |
| 2023 | 1 | — | — | untestable |

**Genuinely unstable across years** — significant in 2021, borderline in 2020, not significant in 2022 (n=8,
too thin to mean much), and 2023 barely produces any days that clear a fair, fixed extreme-decile bar at all.
This is a different flavor of instability than VIX/SKEW's sign-reversal, but the same underlying conclusion:
not a result that would have generalized reliably if traded across this period.

## 4. Disposition

**Closed at the Discovery stage.** Every layer of this check — the raw full-range correlation, and the
extreme-decile version that initially survived one round of correction — ultimately fails to hold up once
checked as carefully as this project checks everything else. Not carried forward to pre-registration. No
variant-budget cost.

**Worth stating plainly**: this is not a wasted exercise. Catching the overlapping-window significance
inflation, and then catching the inconsistent-threshold issue on top of it, is exactly the discipline that
makes a negative result here trustworthy rather than just another unchecked claim — the same "we almost fooled
ourselves and caught it" value this project has produced more than once this session, now with a genuinely new
candidate rather than a repeat.

## 5. Follow-up: retested with the primary paper's own stated-essential methodology fix — still null

The two mistakes above were caught while checking a construction I approximated from a search summary, not from
the actual Bollerslev, Tauchen & Zhou (2009) paper. Rather than reach for an unrelated fourth candidate, I
located and read the full paper directly (`reports/_bollerslev_tauchen_zhou_2009_extracted.txt`, extracted via
`pypdf` from the Duke-hosted PDF after WebFetch and the Read tool's built-in PDF rendering both failed — no
poppler-utils in this environment). Two concrete, actionable findings from the primary source itself:

1. The paper states its result **"depend[s] crucially on... accurate realized variation measures constructed
   from high-frequency intraday, as opposed to daily, data."** §1-4 above built realized variance from *daily*
   MNQ log returns — precisely the weaker construction the paper itself warns against.
2. The paper's own strongest, most consistently reported result is at the **quarterly (~63 trading day)
   horizon** — longer than most of what was tested above.

This is a motivated methodology correction on the existing best candidate, not a new, unmotivated one — the
project already owns 1-minute MNQ OHLCV, so the fix cost no new data. Rebuilt realized variance from 5-minute
MNQ bars (summed squared 5-minute log returns per day, trailing 21-day window, annualized —
`scripts/vrp_evidence_gathering_v2_highfreq.py`), re-tested at the same horizons plus the paper's own
quarterly horizon, block-bootstrap significance throughout:

| Horizon | n | r | p (block-bootstrap) |
|---|---|---|---|
| 5d | 985 | −0.054 | 0.419 |
| 20d | 970 | +0.028 | 0.678 |
| 60d | 930 | +0.067 | 0.480 |
| 63d (paper's own strongest-reported horizon) | 927 | +0.066 | **0.478** |

**Still a clean null, including at the exact horizon the primary paper itself reports as strongest.** Year-by-year
breakdown at 63d additionally shows a sign flip (2020 naive r=−0.14, 2023 naive r=+0.30), the same
regime-instability signature — not a real, generalizing relationship, just noise moving around.

**This closes the VRP candidate more firmly than §1-4 alone did.** The first pass's null could have been
attributed to an imprecise construction; this pass used the primary source's own stated-essential methodology
(high-frequency realized variance, already-owned intraday data, the paper's own best horizon) and still found
nothing. No further re-specification of this candidate is warranted absent genuinely new evidence, per RESEARCH_RULES.md
0.22.

## 6. Final disposition

**Closed, Discovery stage, on two independent constructions — daily-RV (§1-4) and high-frequency-RV matching
the primary paper's own methodology (§5).** No variant-budget cost (Discovery phase, 0.20). Reusable assets
preserved: `scripts/vrp_evidence_gathering.py`, `scripts/vrp_evidence_gathering_v2_highfreq.py`,
`reports/_bollerslev_tauchen_zhou_2009_extracted.txt` (full primary-source text, available for any future
VRP-adjacent question without re-fetching).
