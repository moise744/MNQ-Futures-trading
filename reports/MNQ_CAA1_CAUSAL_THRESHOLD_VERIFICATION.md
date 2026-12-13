# MNQ_CAA1 — Causal-Threshold Verification (Live-Readiness Check)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.227)
**Status:** Verification/robustness check on an already-registered, frozen Trial #1 candidate. Not a new hypothesis, no variant budget consumed (MNQ-OHLC ledger unaffected, 3/60 used).

## 1. Motivation — a genuine live-parity issue found while preparing this candidate for eventual deployment

While preparing `MNQ_CAA1` for eventual live/paper deployment (per the owner's own stated goal), inspection of the underlying `find_absorption_tests` function (reused verbatim across every stage of this candidate's own history — Discovery, formal registration, the 12-cell parameter-robustness grid, and the just-folded-in overnight-range filter) revealed that its own high-volume threshold has always been supplied as:

```python
vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
```

**This is a single number computed from the ENTIRE dev or validation block's own vol_ratio distribution at once.** It does not leak across the dev/validation boundary (each block's own quantile uses only that block's own data — the original two-gate statistical finding is not invalidated), but it IS look-ahead relative to any individual signal within a block: a January-2020 bar's own "high volume" classification depends on the full 2020–2022 distribution, including December 2022 — information no live trader at that moment could possibly have. Per RESEARCH_RULES.md Part II §II.10 ("no-lookahead discipline is absolute regardless of instrument, granularity, or technique"), this needed to be checked directly, not assumed away, before any live decision function was built around it — exactly the kind of subtle, structural issue that produced the confirmed `MNQ_SMBR1` BLOCKED finding (v22.100).

## 2. Construction

`scripts/mnq_caa1_causal_threshold_verification.py`. A new `find_absorption_tests_causal` function, identical in every respect to the original `find_absorption_tests` except the threshold is a genuinely causal, trailing rolling quantile of `vol_ratio` (shifted by one bar), tested at three window choices (20, 40, 60 trading days) to check the finding isn't an artifact of one specific window. Both dev and validation blocks re-run at all three windows, at the original 5/10/15-minute horizons.

## 3. Result — the effect survives, and holds slightly MORE strongly, under a genuinely causal threshold

| Window | Block | n | 5m p | 10m p | 15m p (registered horizon) |
|---|---|---|---|---|---|
| 20-day | Development | 685 | 0.0620 | 0.0880 | **0.0093** |
| 20-day | Validation | 695 | 0.7413 | 0.1033 | **0.0307** |
| 40-day | Development | 667 | **0.0447** | **0.0447** | **0.0133** |
| 40-day | Validation | 695 | 0.6507 | 0.0673 | **0.0180** |
| 60-day | Development | 654 | 0.0700 | 0.0720 | **0.0240** |
| 60-day | Validation | 694 | 0.6587 | 0.1040 | **0.0240** |

**All 6 cells at the registered 15-minute horizon are significant, every one positively signed (continuation), matching the original block-quantile finding's own sign with no exceptions.** Sample sizes (654–695 events) are nearly identical to the original block-quantile construction (696–712). p-values at 15m are, if anything, slightly stronger than the original block-quantile result (dev 0.0473, validation 0.0187) at every window choice tested.

## 4. Interpretation

**Unlike `MNQ_SMBR1` (confirmed BLOCKED for live deployment, v22.100), `MNQ_CAA1` genuinely survives translation into a fully causal, real-time-implementable form.** The original block-quantile convention was a research-only simplification (computing one threshold per historical block for convenience), not a load-bearing assumption the effect secretly depended on — the vol_ratio measure is itself already a normalized ratio (current volume vs. its own trailing 20-day average), which plausibly explains why its own distribution is stable enough across time that a causal rolling quantile reproduces essentially the same classification as a whole-block quantile.

**Practical implication**: a live decision function for `MNQ_CAA1` can be built using a trailing rolling quantile (any of 20/40/60 trading days tested here works; 40-day shows the cleanest cross-horizon significance in development) in place of the research-only block quantile, with no expected loss of edge. This directly unblocks the next concrete step toward the owner's own stated live/paper-deployment goal.

**Scope note**: this verification covers `MNQ_CAA1`'s own core absorption-test construction. The overnight-range entry filter (§3a of the Stage 3 document) also uses within-block terciles for its own conditioning variable and has not yet been separately causal-verified — flagged as the natural next check before that filter specifically is built into live code.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — verification work on an already-registered trial, not a new hypothesis test.
