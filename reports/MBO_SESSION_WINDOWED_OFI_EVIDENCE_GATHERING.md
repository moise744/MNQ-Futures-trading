# Evidence-Gathering: First-Hour (Session-Windowed) MBO Order-Flow Imbalance — Clean Null, Genuinely Multi-Timeframe Design

**Not a pre-registered hypothesis test.** A distinct construction from the already-closed full-day OFI
candidates (`MBO_ORDER_FLOW_IMBALANCE_EVIDENCE_GATHERING.md`, both single-day and accumulated 5-day, both
null): does order flow specifically during the **first hour** of the cash session (09:30–10:30 ET, the same
"information digestion" window already motivating this session's TORB and half-hour-momentum candidates)
predict the **rest of that same day**, rather than the next day?

## 1. The design — genuinely multi-timeframe

The signal (first-hour MBO order flow) and the target (10:30–16:00 ET intraday OHLCV return) are built from
different data sources and represent a within-day, higher-resolution-signal-to-same-day-target structure —
directly in the spirit of this session's owner-directed multi-timeframe research (0.16). Reuses the verified
extraction and corrected side-mapping from the full-day OFI candidate exactly, adding only a time-of-day
filter on the trade tape (09:30–10:30 ET, via NY-timezone conversion of each trade's `ts_event`).

## 2. Results

**Boundary check**: 27,270 trades in the first-hour window on the verification day, OFI in valid range —
consistent with the already-verified side-mapping (reused directly, not re-derived).

**Full 2020 run**: 259 of 314 available days processed (2 errored on the same expected Good Friday/Christmas
thin-session edge case as the full-day candidate).

**Check 1 (first-hour OFI → rest-of-day return)**: r=+0.0393, p=0.435, CI=[−0.055, +0.135], n=259 — clean
null.

**Check 2 (extreme first-hour-OFI subset, top decile)**: n=26, mean=+18.59pt vs. baseline −3.37pt, p=0.165 —
not significant; small subsample, no gradient or clustering scrutiny needed given it doesn't approach
significance in the first place.

**Check 3 (economic significance — trading rule)**: mean P&L=+0.85pt/trade, p=0.908 — essentially zero.

## 3. Disposition, and the full MBO order-flow thread's conclusion

**Closed. Clean null, no artifact requiring further scrutiny.** Combined with the already-closed full-day
(single-day and accumulated) candidates, this completes **three genuinely distinct order-flow-imbalance
constructions** tested this session — full-day single, full-day accumulated 5-day, and first-hour
session-windowed — all well-powered (n=259–311), all clean nulls. Raw order-flow imbalance, in every form
tested, does not predict MNQ forward returns on the available 2020 MBO corpus. The verified extraction
infrastructure remains available for genuinely different future variants (e.g., OFI conditioned on trade
size/large-trade filtering, or paired with a regime signal) without re-deriving the side-mapping. No
variant-budget cost (MBO 2020 remains discovery/falsification-only per RESEARCH_RULES.md §0.8).
