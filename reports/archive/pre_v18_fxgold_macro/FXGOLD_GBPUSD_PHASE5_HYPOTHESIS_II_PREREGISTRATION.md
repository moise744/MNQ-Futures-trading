# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis II Pre-Registration: CFTC Asset Manager Positioning — Real-Money Trend-Confirmation Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 35 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new predictor and PARTICIPANT CLASS for this track's
own CFTC-positioning family — **Asset Manager (real-money/institutional)** positioning, distinct from
**Leveraged Money (speculative/hedge-fund)** positioning, the only trader classification tested so far across
this track's already-closed level/flow/tail-extremity family (Hypotheses G/H/V and their cross-pair
replications D/U/P — all NOT SUPPORTED, a genuinely three-way-divergent picture per the family's own already-
closed synthesis). **Tested on GBP/USD first**, continuing this session's own established practice of
weighting new work toward the least-depleted pair given USD/JPY's critical scarcity (2 of 40 remaining) and
EUR/USD's own tightening budget (4 of 40 remaining).

## 1. Candidate and mechanism family — a genuinely different participant class, opposite predicted direction from the already-closed Leveraged Money family

New data source built this round, from already-owned raw data: `data/cftc_cot/gbpusd_tff_weekly_assetmgr.csv`,
extracted via `scripts/extend_cftc_asset_mgr_corpus.py` — **no new download required**, since the raw yearly
CFTC "Traders in Financial Futures" files already saved at `data/cftc_cot/raw/` (used to build the already-
closed Leveraged Money corpus) already contain `Asset_Mgr_Positions_Long_All` / `Asset_Mgr_Positions_Short_All`
columns, confirmed present by direct inspection before writing the extraction script. Same coverage as the
existing corpus: 839 weekly observations, 2010-07-20 through present (the TFF report's own Asset-Manager/
Leveraged-Money breakdown format does not exist before 2010, the same disclosed data-availability limit
already established for the Leveraged Money family).

**Mechanism, genuinely distinct from — and predicting the OPPOSITE relationship to — the already-closed
Leveraged Money hypotheses**: Leveraged Money (hedge funds, CTAs, systematic/momentum-chasing speculative
capital) was tested under a **contrarian squeeze/reversal** theory — crowded positioning predicts a reversal as
the crowd is eventually forced to unwind. **Asset Manager positions (pension funds, insurance companies,
mutual funds — structural, longer-horizon "real money") are behaviorally distinct**: this class of capital
typically builds and holds positions gradually, based on structural/fundamental macro views that persist over
months to years, rather than chasing short-term momentum or being subject to the same margin-driven squeeze
dynamics as leveraged speculative capital. The literature on institutional positioning generally treats real-
money flows as a **trend-confirmation/continuation** signal, not a contrarian one — an accumulating extreme
position is read as evidence of sustained conviction that continues to express itself, not as a crowd about to
be forced out. **Predicted sign for GBP/USD (USD-per-GBP quoting convention): positive** — an extreme positive
(long) Asset Manager z-score predicts continued GBP/USD appreciation; an extreme negative (short) z-score
predicts continued depreciation.

**Named participant**: the Asset Manager cohort itself (and market participants who track and front-run
disclosed institutional positioning trends) — a structurally different class of flow from every already-tested
CFTC-positioning candidate in this track.

## 2. Construction — frozen, reusing the already-established methodology exactly except the trader class and predicted sign

Identical construction to the already-closed Leveraged Money family (Hypotheses G/D/D): 52-week rolling
z-score of `net_asset_mgr_position` (long − short), a 3-day publish lag (CFTC's own reporting delay), a 7-day
forward return window, `block_bootstrap_correlation` with `block_size=4`. **Only the underlying position
series (Asset Manager instead of Leveraged Money) and the predicted sign (positive instead of negative) differ
from the already-closed family** — reusing an already-validated methodology deliberately, per RESEARCH_RULES.md 0.11,
rather than inventing a new statistical approach for what is fundamentally the same kind of test on a
different participant class.

## 3. Sample period and split — the same data-availability-driven split already established for this family

Development block: **2011-01-01 to 2021-12-31** (not this track's standard 2008 start — the TFF Asset-Manager
breakdown does not exist before 2010, and a full 52-week burn-in period is needed before the first usable
z-score, matching the already-disclosed boundary used for the Leveraged Money family). Validation block:
2022-01-01 to 2024-12-31. Holdout: 2025-01-01 to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_correlation`, α=0.05, one-tailed **positive**. Gate 2 (validation block):
identical construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_II_cot_assetmgr_continuation"`, phase 5, trial 35 of the declared 40. Whether to
replicate on EUR/USD (4 of 40 remaining) or USD/JPY (2 of 40 remaining, reserved for very-high-confidence
candidates only) will be decided after this result.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No result
from the already-closed Leveraged Money family (Hypotheses G/H/V/D/U/P) is assumed to transfer here (RESEARCH_RULES.md
0.12) — a genuinely new, independent test of a different participant class, predicting the opposite sign for
an explicitly stated, different reason.
