# MNQ Overnight Volume-Timing Centroid Conditioning of the Gap-Reaction — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.237)
**Status:** Track B (owner-directed 2026-09-08). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

Every prior overnight-conditioning screen in this program has used an AGGREGATE overnight measure — level (v22.102, volume), range (v22.185), or the overnight return's own magnitude (v19.21, v22.49/50). This is the first screen to use the *temporal shape* of overnight participation as its own conditioning variable, genuinely independent of every prior construction and of both frozen candidates (`MNQ_CAA1`, `XAUUSD_ARLB1`).

**Mechanism, named loser, both tested equally**: LATE-CONCENTRATED overnight volume (activity clustered close to the RTH open) plausibly reflects urgent, informed pre-market positioning with little time left for competitive liquidity to fully price it in before RTH begins — the overnight return should carry MORE genuine information into the RTH session. EARLY-CONCENTRATED overnight volume (activity clustered soon after the prior RTH close) plausibly reflects calmer, less information-driven flow that has hours to be re-evaluated, faded, or absorbed before RTH opens — the overnight return should carry LESS predictive content, or even revert.

## 2. Construction

`scripts/mnq_overnight_volume_timing_gap_reaction_evidence_gathering.py`. Reuses the overnight-window-slicing infrastructure from the already-validated overnight-range/-volume magnitude screens (v22.102, v22.185) verbatim. For each overnight window (prior RTH close 16:00 ET to today's RTH open 09:30 ET), computes: (1) the overnight return (log of today's RTH open / prior RTH close — the same "gap" quantity used throughout this program), and (2) a volume-weighted centroid — the mean bar-time-since-window-start weighted by each bar's own volume, normalized to a 0-1 fraction of the window's own length. Nights are terciled by centroid fraction within each block separately (EARLY vs LATE). Target: today's own RTH open-to-close return, correlated against the overnight return within each group. Fully causal — the overnight window and its own volume centroid are entirely known before today's RTH session opens. Standard dev 2020-2022/validation 2023-2025 split from the first run.

## 3. Result — discrimination NOT supported; the block, not the timing group, drives the difference

Panel: 1,547 trading days, mean centroid_frac=0.671 (overnight volume is, on average, skewed toward the RTH-open end of the window — a well-known, expected ramp-up pattern, not itself informative).

| Block | Group | n | r | p |
|---|---|---|---|---|
| Development | EARLY-centroid | 258 | +0.1207 | 0.3113 (continuation-leaning, ns) |
| Development | LATE-centroid | 258 | +0.0712 | 0.4153 (continuation-leaning, ns) |
| Validation | EARLY-centroid | 258 | −0.0376 | 0.6913 (reversion-leaning, ns) |
| Validation | LATE-centroid | 258 | −0.1733 | 0.0800 (reversion-leaning, ns, near-miss) |

**The discrimination hypothesis is not supported.** Both groups move together WITHIN each block rather than diverging from each other the way the mechanism predicted: development leans continuation in both EARLY and LATE (LATE not stronger, if anything weaker); validation leans reversion in both EARLY and LATE (LATE closer to significance, but in the wrong direction — reversion, not the predicted stronger continuation). What differs is the BLOCK, not the timing group — the same "real dev effect, different/opposite shape in validation" pattern this program has repeatedly documented for the underlying (unconditioned) overnight-return-to-RTH-reaction relationship itself (v19.21, MARGINAL).

## 4. Classification

**NULL for the timing-centroid discrimination hypothesis.** The temporal shape of overnight volume does not identify a meaningfully different overnight-return-to-RTH-reaction relationship than pooling all nights together. Does not alter or reopen v19.21's own MARGINAL classification for the underlying (unconditioned) mechanism, which stands unchanged.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
