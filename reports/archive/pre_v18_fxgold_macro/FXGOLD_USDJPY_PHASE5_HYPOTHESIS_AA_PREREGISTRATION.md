# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis AA Pre-Registration: VIX vs. Broad Dollar Index (Direct Test of "USD as Dominant Safe Haven")

**Track:** FX & XAU/USD, pair ledger: **USD/JPY** (this hypothesis tests the broad dollar index directly, not
a specific FX pair — logged to this ledger per the same disclosed convention already used for Hypothesis T's
own pooled cross-pair test, since it is directly motivated by and follows on from USD/JPY-C and USD/JPY-Z's
own results). **Phase:** 5, trial 27 of the declared 40. **Status:** FROZEN before any result is seen
(RESEARCH_RULES.md 0.20). Letter sequence continues past Z to AA, following the same convention already used
elsewhere in this project for hypothesis sequences exceeding 26 (e.g. the archived MNQ track's own WWW/XXX/YYY
naming).

## 1. Candidate and mechanism family — a direct, first-order test of a hypothesis this session's own results have twice motivated but never directly tested

Hypothesis C (VIX vs. USD/JPY forward return) found a decisively wrong-signed result relative to the classic
"yen is the safe-haven currency" framing — VIX up associated with USD/JPY UP, not down — and speculated,
without independent proof, that the US dollar itself might be a dominant flight-to-safety currency on this
pair. Hypothesis Z (AAII retail sentiment vs. USD/JPY forward return) then found the SAME directional pattern
with a genuinely independent predictor, strengthening that speculative reading without ever directly testing
it. **Both of those hypotheses only ever inferred "USD dominance" indirectly, from what USD/JPY itself did not
do (weaken on risk-off) — neither ever tested the actual claim directly: does a broad measure of US dollar
strength itself, not any single pair, rise when risk sentiment deteriorates?** This hypothesis closes that gap.

**Mechanism**: the classic "flight to quality/safety" argument, applied to the US dollar broadly rather than
to JPY specifically — during periods of rising risk aversion (proxied by VIX), global capital is proposed to
flow disproportionately into US-dollar-denominated assets (US Treasuries, dollar cash) as the world's primary
reserve currency and deepest, most liquid safe-asset market, appreciating the dollar broadly across its own
trade-weighted basket — not merely against JPY, and not contingent on any single bilateral pair's own
idiosyncratic dynamics (carry-trade unwind flows, BoJ policy stance, etc.).

**Named participant**: global institutional and reserve-manager capital reallocating toward US-dollar assets
during risk-off episodes — a broader, macro-structural version of the same flight-to-quality flow already
informally invoked (but never directly tested) by Hypotheses C and Z.

**Sign, stated in advance**: **positive** — a rise in VIX (daily change) is predicted to correlate positively
with the broad trade-weighted dollar index's (DTWEXBGS) own forward daily return (the dollar strengthens
broadly as risk aversion rises).

## 2. Construction — frozen

Reuses the already-established VIX-loading logic from Hypothesis C (`scripts/
phase5_hypothesis_fxgold_usdjpy_c_vix.py`, RESEARCH_RULES.md 0.11 code reuse) and the already-owned DTWEXBGS series
(`data/external_macro/fred_dtwexbgs.csv`, originally fetched for MNQ Hypothesis JJJ, reused here as a data
source only, never as a result-transfer, per RESEARCH_RULES.md 0.11/0.12).

`vix_change[t] = VIXCLS[t] − VIXCLS[t-1]`. `dxy_fwd_ret[t] = ln(DTWEXBGS[t+1]) − ln(DTWEXBGS[t])` (the broad
dollar index's own next-day forward return — DTWEXBGS is itself a daily series with no intraday granularity,
so no 1-minute FX corpus is used for the target side of this specific hypothesis; both series are matched on
their own shared calendar dates, inner join). **Statistical tool**: Pearson/block-bootstrap correlation
(`block_bootstrap_correlation`, `engine/features/significance.py`), identical tool to Hypothesis C's own —
reused deliberately, not a new tool.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): block-bootstrap correlation (`vix_change`, `dxy_fwd_ret`), α=0.05, one-tailed positive.
Gate 2 (validation block): identical construction, run and reported regardless of Gate 1's outcome for
transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2) — direct, first-order evidence for the "USD as
  dominant safe haven" reading that Hypotheses C and Z could each only imply indirectly.

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_AA_vix_vs_dxy_usd_dominance"`, phase 5, trial 27 of the declared 40, logged to
the USD/JPY ledger per §1's disclosed convention.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing, and no
claim about any specific FX pair (this tests the broad dollar index directly, deliberately avoiding any single
pair's own idiosyncratic confounds). A SUPPORTED result here would strengthen, not prove beyond doubt, the
"USD as dominant safe haven" reading — DTWEXBGS's own basket composition and the VIX-dollar relationship's own
stability across regimes remain open considerations for any future work building on this result.
