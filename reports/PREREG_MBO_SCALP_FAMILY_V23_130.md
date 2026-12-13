# PREREG v23.130: MBO scalping family MBS (owner decision v23.129)

**Written 2026-10-17, while the 1-second feature panel is still building. No 2020 or 2026 outcome has been computed.**

## Data
- **Panel:** `scripts/mbo_second_panel.py` → `reports/_mbo_cache/sec_panel/<date>.parquet`, front-month MNQ, RTH 09:30:00-15:59:59 New York, one row per second.
- **Features (all known at the end of each second):**
  - lp: last trade price;
  - n: trades;
  - bv / sv: aggressor buy / sell volume;
  - lbv / lsv: aggressor volume from events ≥ 10 lots;
  - swb / sws: sweeps, i.e. one aggressor event hitting ≥ 3 prices;
  - addb / adda / canb / cana: adds and cancels within 4 ticks of lp, by side.
- **Checks already passed:**
  - RTH volume matches the OHLCV cache (460,902 vs 460,933 on 2020-03-04);
  - prices differ only by the known roll adjustment;
  - **trade-side convention verified empirically:** corr(bv − sv, same-minute price change) = +0.74, so side 'B' on a trade record = buyer-initiated. (Earlier reports used a different record path; the empirical check decides.)

## Sets
| Set | Period | Use |
|---|---|---|
| Discovery | 2020 (all days) | Halves H1 = Jan-Jun, H2 = Jul-Dec |
| Sealed one-shot | 2026 Jan-May MBO panels | Frozen survivors only; no discovery script reads them |

## Hypotheses
- **Windows:** a 30-second signal window [t−29, t]; entry at the trade price of second t+1 (1-second latency); exit at the price at t+1+H, with **H ∈ {60 s, 180 s}**.
- **Thresholds:** causal: the 99th percentile of the feature's absolute value over the prior 20 trading days (2020-02 onward is tradable once 20 prior days exist).
- **Non-overlap:** events are non-overlapping (cooldown = H) and taken per hypothesis separately.

| ID | Mechanism | Signal | Direction | Earlier work / reopening reason |
|---|---|---|---|---|
| **M1** | Aggressor-burst continuation | Flow imbalance F = bv − sv over 30 s above the threshold, with the 30 s price move in the same direction | Follow F | Earlier tests used 5-minute bins or daily OFI (NULL); 30-second resolution on a full year is new |
| **M2** | Absorption reversal | \|F\| above the threshold but \|30 s price move\| ≤ 1 tick (flow absorbed) | Against F | v22.454 tested 5-minute bins (NULL); 30-second, full-year, new |
| **M3** | Large-print continuation | L = lbv − lsv over 30 s above the threshold | Follow L | Archived large-trade OFI was daily (NULL); intraday 30-second is new |
| **M4** | Sweep cluster continuation | S = swb − sws over 30 s with \|S\| ≥ 3 | Follow S | Archived #3 sweep-depletion REJECTED on a ~10-day sample; reopened for power |
| **M5** | Liquidity withdrawal | W = (canb − addb) − (cana − adda) over 30 s above the threshold (bids pulled more than asks) | Price moves toward the side pulled: short if bids are pulled | Archived #15 best-level net flow NULL on a small sample; reopened for power |

## Costs and fills
- Market order in and out: **1.5 pt round trip** (RESEARCH_RULES.md §20).
- Gross is also reported. A limit-order version is NOT assumed (no queue model, §20).

## Pass (each of the 10 cells: 5 hypotheses × 2 horizons; Holm across 10)
- mean net > 0 in **both** halves of 2020;
- Holm one-sided p < .05;
- above the 95th percentile of 200 random-direction placebos on the same timestamps.

**Path report for any pass (§16):** MFE/MAE at 60 s.

**Survivors:** frozen and tested once on sealed 2026. Mechanisms M1-M5 are not proven; any survivor without a credible mechanism needs two sealed passes (§14), and 2026 is only one.

**Frequency** (the owner's interest: "more opportunities per day") is reported per cell.

**No rescue:** no other windows, thresholds, horizons or features after results are seen.
