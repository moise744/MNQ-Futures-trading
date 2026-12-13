# MNQ Multi-Day-Extreme Intraday-Hold Reversal — Daily Roll-Spread Illiquidity Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.330+)
**Status:** Track B, fresh mechanism-inventory hunting after the reference-level activity-regime filter recipe was found exhausted (0/4, v22.327-330). Budget-free Discovery-phase, no variant budget consumed. **NULL for the discrimination hypothesis — a cross-block ordering flip, no consistent account confirmed.**

## 1. Motivation

Conditions the intraday-only-hold multi-day-extreme-move reversal candidate (v22.236-237, MARGINAL — real, cost-surviving, CPCV-clean edge, statistically underpowered at ~150 events/block) on a DAILY-resolution Roll (1984) implied illiquidity estimator computed over the trigger's own formation window. Genuinely distinct from the already-tried accompanying-volume conditioning on this exact candidate (v22.327, NULL for discrimination) and from the multi-day-HOLD sibling's own separate volume conditioning (v22.133-135). Roll's estimator has already been validated on this program as an *intraday* magnitude classifier (v22.290-291, decisive 6/6-year replication on both MNQ and XAU/USD) but never applied at daily resolution nor as a conditioning variable on any directional candidate.

**HIGH-illiquidity account:** a 3-day extreme move occurring in a genuinely illiquid environment (wide effective bid-ask bounce, thin two-sided participation) is more likely a mechanical dislocation/overshoot, favoring a stronger reversal once liquidity normalizes. **LOW-illiquidity account:** an extreme move in an efficient, well-supported environment reflects a genuine, still-unfolding shift in consensus value, favoring a weaker reversal (or continuation). Both tested equally.

## 2. Construction

`scripts/mnq_multiday_extreme_intraday_roll_spread_conditioning_evidence_gathering.py`. Reuses v22.236's own frozen `build_daily_panel` (the 3-day-cumulative-return trigger, z-scored vs. a trailing 60-day distribution, extreme decile) verbatim. Adds a daily Roll spread = 2·sqrt(max(0, −Cov(ΔClose_t, ΔClose_{t−1}))) over a trailing 20-trading-day window of daily RTH closes, shifted so the trigger day's own covariance information is strictly prior-day-only (no lookahead). Extreme-trigger days terciled by this illiquidity measure within each block.

## 3. Result

| Block | LOW illiquidity | MID illiquidity | HIGH illiquidity |
|---|---|---|---|
| Dev (n=65/28/47) | mean +0.00097, p=0.41 (ns) | mean −0.00057, p=0.48 (ns) | mean **+0.00194**, p=0.22 (ns) |
| Validation (n=58/46/52) | mean **+0.00289**, p=0.10 (ns) | mean +0.00035, p=0.78 (ns) | mean +0.00026, p=0.85 (ns) |

No cell approaches significance anywhere (n too small per tercile once split three ways, ~150 total events split further). All 6 cells lean reversal (no sign flip), but the tercile ORDERING flips between blocks: development's own largest point estimate is HIGH-illiquidity (matching the dislocation account); validation's own largest point estimate is LOW-illiquidity (matching the opposite, efficient-move account) — the same non-generalizing cross-block ordering-flip shape already documented for other regime-discrimination attempts on other candidates (v22.2, v22.74, v22.109, v22.211).

## 4. Classification

**NULL for the discrimination hypothesis.** Neither account is confirmed consistently across both blocks; the small per-tercile sample (already disclosed as this candidate's own binding power limitation, v22.237) makes any tercile split here still less powered than the already-marginal pooled test. Does not alter v22.236-237's own pooled MARGINAL classification, which stands entirely on its own already-established evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
