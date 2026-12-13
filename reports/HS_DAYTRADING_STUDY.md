# H_S as a DAY TRADE — can the same signal be entered and exited within one session? (v22.432)

Owner-directed (2026-09-23): "enter as usual but exit at end of day... not aiming to scalp... find different ways... I want day trading."
Scripts: `scripts/hs_daytrading_family.py`, `hs_daytrading_stage2.py`, `hs_daytrading_stage3.py`, `hs_daytrading_stage4_mirror.py`
(events: `reports/hs_daytrading_stage2_events.csv`). RTH only (09:30-15:59 ET), flat by the close, MNQ per-contract points, cost 1.5 pt round trip.
Dev 2020-22 / validation 2023-25, block-bootstrap; no threshold tuning; every test reported.

## Question 1 — same H_S signal, exit the same day
H_S's signal is known only after a trading day CLOSES below the prior day's value-area low, so a day trade is the NEXT session:
| test | dev | val | pooled |
|---|---|---|---|
| D1 long at open → close (194 signals) | −2.2 pt (p .96) | +27.2 (p .08) | +14.0 (p .21) |
| D2 long at 10:00 → close (194 signals) | −3.9 (p .83) | +34.9 (p .008) | +17.5 (p .077) |
Positive in 5/6 years but 2022 is −46 to −49 pts — the same regime failure the 5-day design has. Dev-insignificant/val-significant is the asymmetry Part I §10 treats as suspicious.

## Question 2 — does the frozen extreme-vol skip fix it? (pre-registered extension, D1S/D2S)
On the MIN_GAP signal sample D2S looked good (dev +16.8 p .11, val +35.6 p .019, pooled p .008). **But the larger-sample check says the skip is not what helps**
(stage 3): with EVERY breakdown day (no MIN_GAP thinning, n=477) D2A is +15.8 pts pooled (p .014) and the skipped-out days are equally positive (+15.9),
so D2AS ≈ D2A. The 2022 improvement on the thinned sample was sample-specific. **The vol skip is dropped for the day trade.**

## Question 3 — power and the drift confound (stage 3)
Every breakdown day → 10:00 next session → close (D2A): dev +13.2 (p .16), val +18.6 (p .052), pooled +15.8 pts (p .014, n=477, win 57%).
Not market drift: all sessions +1.5 pts; sessions after NON-breakdown days −5.4 pts. D2AS minus after-non-breakdown: pooled +21.1 pts p .017 (dev p .06, val p .16).
Years (D2AS): 2020 +32, 2021 +16, 2022 −29, 2023 +27, 2024 −2, 2025 +36 → 4/6 clearly positive, 2022 the outlier, 2024 flat.
Value-area geometry is specific to the downside: close ABOVE prior VAH → short: +3.1 pts (p .58, null); close INSIDE value → long: −8.9 (null).

## Question 4 — other day-trading frameworks built on the same value area (all pre-registered)
Same-day intraday cross below prior VAL → long: +2.95 pts (p .68); "80% rule" long after opening below VAL and re-entering: −4.5 (p .53);
80% rule short after opening above VAH: +5.7 (p .68); open below prior VAL → long at open: +14.7 (p .11, the same effect as D2A seen from the open). None passes.

## Intraday shape and risk (descriptive)
Mean cumulative pts from the 10:00 entry: 11:00 +2, 12:00 +16, 13:00 +19, 14:00 +21, 15:00 +29, close +28 (skip-applied set) — the gain builds through the day, no early spike to scalp.
MAE from entry: median 69 pts, 75th 130, 90th 193, max 434; MFE median 93. 59% of trades dip more than 50 pts, 31% more than 100 pts — a tight intraday stop would cut most winners.

## Classification and verdict
- Statistical existence: **MARGINAL** (lean PROMISING): a next-session long after a close below the prior value-area low earns ~+16 pts gross (~$32/contract, ~$29 net) at ~57% win rate,
  both blocks positive, pooled p .014, 5-6 years mostly positive, not explained by drift, downside-specific. It does NOT clear the pre-set bar (both block p<0.10 and Holm over 11 tests): dev p .16, Holm adj. ≈.14.
- Economics: ~80 trades/yr × ~$29 ≈ $2.3k/yr per contract with a 100-200 pt adverse swing common; per-trade edge/risk is small. Not adopted, not tuned.
- It is NOT a better H_S: the 5-day hold's mean per-contract P&L is several times larger. The day-trade version trades edge for no overnight exposure.
- Nothing here needed the fundamentals or the vol skip; H_S live engine and hybrid unchanged.
Next steps if wanted: re-test the frozen D2A rule when MNQ 2026 data exists; cost-net check with real fills; owner decision on whether a ~$2k/yr/contract day version is worth running.

## Addendum (v22.433): what is the D2A effect? Decomposition (`scripts/hs_daytrading_stage5_decompose.py`)
Question: is the next-session day-trade effect the value-area structure, or generic "weak close" reversion (the v22.407 LOW-CLV lead)? Fixed rules, descriptive, block-bootstrap.
- **Not generic weak-close reversion.** 2×2 (below prior VAL × day closed in bottom third of its own range): below-VAL & LOW-CLV (66% of breakdown days, n=318) +6.4 pt (p .44);
  **below-VAL & NOT LOW-CLV (n=162) +34.5 pt (dev +19.5 p .18, val +48.7 p<.005, pooled p<.005)**; above-VAL & LOW-CLV +28.2 (p .11); neither −10.1 (p .04).
  So the effect sits in breakdowns that closed OFF their lows (buyers defended), not in closes at the lows.
- **Dose-response does not scale with depth**: depth below VAL <0.25 ATR +16.9, 0.25-0.75 +17.5, >0.75 +11.8 pt — flat, non-monotonic (weakens a pure "deeper breakdown reverts more" story).
- Breakdown day DOWN close-to-close (n=443) +13.4 pt (p .03); up days too few (n=37).
- The exploratory cell by year: 2020 +21, 2021 +35, 2022 +6, 2023 +7, 2024 +51, 2025 +78 (6/6 positive, n=21-33 each); threshold sensitivity CLV>0.25 +28.0 (p<.005), >0.333 +34.5, >0.5 +24.5 (p .18, n=85).
- **Caveats that stop it being adopted**: (1) the cell was chosen AFTER seeing the 2×2 — post-hoc (Part I §12), dev p .18; (2) an aligned cross-check FAILS: on the 5-day H_S trades (overlapping days) CLV>1/3 trades did WORSE than CLV≤1/3
  (dev −$82 vs +$69, val +$151 vs +$227 per contract), so this is at most a next-session-open effect, not an H_S-wide quality marker.
- **Classification: exploratory lead only (not MARGINAL-promoted).** Frozen for a fresh out-of-sample test when MNQ 2026 data exists: `D2N` = close < prior VAL AND day CLV > 1/3 → long 10:00 next RTH session → exit RTH close.
