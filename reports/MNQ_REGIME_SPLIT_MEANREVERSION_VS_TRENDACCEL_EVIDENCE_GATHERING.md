# MNQ — Mean-Reversion vs. Trend-Acceleration Regime Split (Book-Grounded ACTIVE Direction #3)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.1)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC ledger, 0/60 used throughout).
**Script:** `scripts/mnq_regime_split_meanreversion_vs_trendaccel.py`

## 1. Motivation and book grounding

Directly implements RESEARCH_RULES.md §25's book-grounded ACTIVE direction #3, the most theoretically load-bearing of the four distilled from `books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_DIRECTIONS.md` (§2 items 4, 7; §3.3). The book describes two qualitatively opposite liquidity-provision regimes: ordinary "tit-for-tat" resilience, where competitive liquidity providers absorb and buffer a move (favoring fade of a sweep), and "market-maker panic," where a run of same-direction moves makes liquidity providers on the *opposing* side withdraw, thinning the book and accelerating the very move that spooked them (favoring continuation). The book states outright that identifying which regime a given moment belongs to is a genuinely open question with no known static discriminator.

This screen tests the v22.1 activity-clustering-ratio classifier (`reports/MNQ_ACTIVITY_CLUSTERING_RATIO_MAGNITUDE_EVIDENCE_GATHERING.md`, PROMISING/EXPLORATORY for magnitude, replicated 6/6 years) as a specific, falsifiable candidate discriminator, conditioning an already-characterized fade mechanism: the overnight-level sweep-failure-reclaim (v21.6, MARGINAL, the best MAE/MFE ratio found on the ACTIVE list, 1.133 pooled).

## 2. Pre-registered hypothesis

Stated before any result was seen: the fade edge (MAE/MFE ratio, forward-return significance) of a reclaim event should be **more favorable in the LOW clustering-ratio tercile** (an "ordinary/resilient" regime reading at the sweep) **than in the HIGH clustering-ratio tercile** (an "elevated/near-critical" reading), where the same nominal fade trade may instead be fighting a self-reinforcing continuation. All three terciles reported regardless of outcome (Part I §12). Explicitly not a re-test of v21.6's own pooled result, which stands unchanged — this asks which *subset* of the same event population carries the more reliable edge.

## 3. Construction

Reuses v21.6's own overnight-level/sweep/reclaim/MAE-MFE machinery and v22.1's own causal clustering-ratio classifier verbatim (Part II §II.8 reuse discipline), combined for the first time. Each reclaim event is tagged with the `clustering_ratio` value at its own entry bar; tercile boundaries computed from the reclaim-event population itself, separately within each dev/validation block (n≈240 events per tercile per block — a real power constraint, disclosed below).

## 4. Results

| Block | CR tercile | n | MFE/MAE ratio | Significant cells (fade direction) |
|---|---|---|---|---|
| Dev | LOW (ordinary) | 240 | **1.207** | 15m only, p=0.0387, **favorable sign** |
| Dev | MID | 239 | 1.101 | none |
| Dev | HIGH (near-critical) | 239 | 1.112 | none (10m near-miss, p=0.073) |
| Val | LOW (ordinary) | 237 | **0.887** | none |
| Val | MID | 237 | 1.019 | 10m, p=0.0367, **unfavorable sign** (fade loses) |
| Val | HIGH (near-critical) | 237 | **1.089** | 5m, p=0.0293, **favorable sign** |

**Development is broadly consistent with the pre-registered hypothesis**: the LOW tercile shows the best MAE/MFE ratio (1.207) of the three and the only cell that is both significant and correctly-signed for the fade.

**Validation fully contradicts the ordering, not merely fails to confirm it**: the LOW tercile has the *worst* MAE/MFE ratio of the three (0.887, below parity — actually unfavorable) and no significant cell at all; the HIGH tercile has the *best* validation-block MAE/MFE ratio (1.089) and the only positively-signed significant cell in the entire validation block. The MID tercile's own lone significant cell is negatively signed (the fade *loses* on average at 10m).

## 5. Interpretation

This is a genuinely honest negative result for the pre-registered discriminator hypothesis specifically: development leans toward confirming it, validation not only fails to reproduce that lean but flips the ranking outright (worst tercile becomes best, best becomes worst). This is exactly the "real development-block pattern, contradicted or unconfirmed under validation" shape this program has now documented across every data-scope regime it has tried (pure-OHLC, OHLC+MBO/options, OHLC+volume) — and here it recurs even for the most theoretically load-bearing of the four book-grounded directions, using a classifier that itself independently replicated across 6/6 years on its own (magnitude) terms.

**A genuine, disclosed power limitation, not a rescue attempt**: splitting an already-modest event population (1,429 reclaim events total, 2020–2025) into three regimes within two already-split dev/validation blocks leaves only ≈240 events per cell — a real constraint on how much can be concluded from any single cell's own significance or non-significance, and a plausible (though unproven) contributor to the sign instability observed. This mirrors, at a smaller scale, exactly the concern the v20.9 split-boundary placebo diagnostic already raised about this program's own two-gate methodology more generally: single-cell significance on a modest sample is not, by itself, strong evidence.

**Classified NULL for the pre-registered regime-discrimination hypothesis** (the specific ordinary-vs-panic ordering is contradicted in validation, not merely unconfirmed). This does **not** reopen or alter v21.6's own pooled MARGINAL classification for the overnight-level sweep mechanism itself, which stands exactly as reported. It also does not falsify the book's own qualitative account of two regimes existing — only that this specific, OHLC+volume-native operationalization of "which regime" does not discriminate the fade edge in a way that replicates out of sample, at the event-count this candidate currently affords.

## 6. Next step

The two remaining book-grounded ACTIVE directions (§25) are: #1, surprise-conditioned re-tests of already-tested event classes (a different application of the same underlying "expectedness" idea, on higher-frequency event populations than the sweep-failure-reclaim's own modest count, which should afford materially more statistical power); and #4, a volume-weighted candle-body-location proxy for queue imbalance (explicitly pre-registered as likely to replicate the already-NULL v19.3 rejection-candle screen — a low-cost, quick screen to close out the list). Direction #1 is the more promising next step given this screen's own demonstrated power constraint.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
