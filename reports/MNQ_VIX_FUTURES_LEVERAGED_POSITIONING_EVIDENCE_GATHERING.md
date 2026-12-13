# MNQ — VIX Futures Leveraged-Fund Positioning → Forward Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Data layer:** `OHLC+options`-adjacent (Part I §3) — CFTC COT positioning in VIX futures.
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget.
**Script:** `scripts/mnq_vix_futures_leveraged_positioning_evidence_gathering.py`

## 1. Motivation and prior context

**Reasonable hypothesis / prior context only, not evidence (Part VI):** the archived program's own `vix_futures_positioning_mnq_evidence_gathering.py` (pre-v18, frozen ledger) ran a dev-block-only (2020–2023) pass, deliberately holding back 2024+ for a later validation never formally pursued. This screen is a genuinely new Discovery-phase test under the current program, reusing only the already-debugged publish-lag/panel-construction logic verbatim (Part II §II.8), computing this session's own standard 2020–2022/2023–2025 two-gate split openly from the start.

**Mechanism / named loser (Part II §II.6):** leveraged/speculative funds systematically sell (go short) VIX futures for carry during calm periods — a crowded "short volatility" trade. When realized volatility rises, these positions face margin calls and forced buy-to-cover, itself stressing risk-asset prices — a reflexive feedback loop (documented analogue: the February 2018 "Volmageddon" episode). **Predicted sign: negative** — more extreme net-short leveraged-fund VIX futures positioning predicts a *worse* MNQ forward return.

## 2. Construction

Weekly leveraged-fund net VIX-futures positioning (long − short) as a fraction of open interest, rolling 52-week z-score, causally lagged (identical publish-lag/panel logic to the COT screen). Two tests per block: (a) unconditioned correlation between z-score and forward-week log-return; (b) the mechanism's own sharper, asymmetric prediction — the extreme-short-only subset (bottom tercile of z), one-sample t-test against zero (predicted mean < 0).

## 3. Results

| Block | Test | n | Statistic | p |
|---|---|---|---|---|
| Dev (2020–2022) | Unconditioned r | 156 | r=-0.0945 (matches predicted sign) | 0.2404 |
| Dev | Extreme-short-only mean fwd return | 52 | **+0.00866 (opposite of predicted sign)** | **0.0217 [significant]** |
| Val (2023–2025) | Unconditioned r | 155 | r=-0.0073 (matches predicted sign) | 0.9284 |
| Val | Extreme-short-only mean fwd return | 52 | +0.00374 (opposite of predicted sign) | 0.3784 |

## 4. Interpretation

The unconditioned correlation matches the predicted sign in both blocks (weakly) but is nowhere near significant in either. The mechanism's own sharper, asymmetric test — the extreme-crowded-short subset — is where the interesting result lives: development shows a **significant, positively-signed** mean forward return (p=0.0217) — the *opposite* of the "crowded short-vol precedes a worse outcome" prediction — and validation, while not significant, shows the *same* (wrong-signed) direction. Both blocks agree on sign, contradicting the mechanism consistently, with one of the two individually significant.

A plausible reading, offered as a reasonable hypothesis, not tested further here: leveraged funds are typically compensated for bearing short-vol risk in ordinary times (that is why the carry trade persists structurally) — periods of unusually crowded short-vol positioning may simply coincide with genuinely calm, trending-up markets (in which the carry trade is working), rather than with latent fragility that shows up in an *average* one-week-forward return. The Volmageddon-style tail event may be real but rare enough not to show up in an unconditional weekly-average test — a fundamentally different question (tail/crash-conditional behavior) from the one asked here.

**Classification: the extreme-short-tail test is REJECTED** (evidence actively contradicts the proposed mechanism, consistently signed across both blocks, significant in one) — genuinely different from a NULL result, which would mean no detectable relationship either way. **The unconditioned test remains NULL** (correctly signed but nowhere near significant in either block).

## 5. Session status

This closes the readily available VIX-futures positioning candidate and, with it, the most immediately promising options/positioning-adjacent data sources identified at the start of this chapter. **6 distinct OHLC+MBO/options combinations tested this v20.x cycle**: raw OFI (NULL), swing-break order flow (MARGINAL, unreplicated), GEX-regime momentum (NULL), NQ COT positioning (NULL), DIX (NULL), VIX-futures leveraged positioning (REJECTED for its own sharpest sub-test, NULL unconditionally). No candidate has reached SUPPORTED or a genuinely replicated PROMISING/EXPLORATORY status. VIX9D term structure remains untested but has a disclosed coverage limitation (data only spans 2020–2023, no 2024–2025), which would materially weaken any two-gate test.
