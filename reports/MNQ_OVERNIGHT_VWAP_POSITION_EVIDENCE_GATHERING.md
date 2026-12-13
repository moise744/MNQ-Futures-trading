# MNQ Overnight VWAP Position Within Its Own Range — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.342+)
**Status:** Track B, a seventh fresh BASE mechanism this session. Budget-free Discovery-phase, no variant budget consumed. **NULL.**

## 1. Motivation

Tests the overnight session's own VWAP position within its own range — (overnight_vwap − overnight_low) / (overnight_high − overnight_low), a close-location-value analogue applied to the entire overnight session's own volume-weighted average rather than a single bar's close. Genuinely distinct from every prior overnight construction: the overnight-range magnitude classifier (v22.185) uses the range's own size, not VWAP's position within it; the overnight-VWAP-deviation screen (v22.49/50) measures the RTH open's own displacement from overnight VWAP, not where VWAP sits within the overnight range; the sweep/reclaim and confirmed-breakout screens (v21.6, v22.340) use the range's own extremes, not this pressure-positioning measure.

**CONTINUATION account:** a high overnight-VWAP-position (VWAP near the overnight high) reflects genuine buying pressure absorbed and held elevated, favoring continuation into RTH. **REVERSAL account:** overnight volume concentrated near one extreme reflects an overextended, thin-liquidity imbalance more likely to mean-revert once RTH's own deeper liquidity reasserts. Both tested equally.

## 2. Construction

`scripts/mnq_overnight_vwap_position_evidence_gathering.py`. Reuses `compute_overnight_vwap` (v22.49) and `compute_overnight_levels` (v21.6) verbatim; VWAP position computed once per trading day, fully known at the RTH open (causal); top/bottom tercile position defines the event.

**A real bug caught and fixed before trusting any result**: the first run produced "too few observations" at every single horizon in both blocks (0 matches despite 516 events) — traced to a date/Timestamp comparison mismatch (`daily.index` converted to `pd.Timestamp` via `pd.to_datetime`, then compared directly against `future_slice.index.date`, an array of plain `datetime.date` objects — the two never compare equal). Fixed by comparing against `d.date()` instead of the raw Timestamp.

## 3. Result (post-fix)

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=516) | ns at all 5 horizons, all POSITIVE (5m p=0.47, 10m p=0.24, 15m p=0.09 near-miss, 30m p=0.17, 60m p=0.11), consistently continuation-leaning | mirror image |
| Validation (n=516) | ns at all 5, inconsistent sign (negative at 5m/60m, positive at 10m/15m/30m) — essentially flat/noisy | mirror image |

Development leans consistently toward continuation at every horizon (no sign flip within the block) with one genuine near-miss at 15m. Validation shows no coherent pattern at all — not a clean fade of the development lean, closer to noise.

## 4. Classification

**NULL.** Development's own consistent (if non-significant) continuation lean does not carry over to validation, which shows no detectable relationship in either direction.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
