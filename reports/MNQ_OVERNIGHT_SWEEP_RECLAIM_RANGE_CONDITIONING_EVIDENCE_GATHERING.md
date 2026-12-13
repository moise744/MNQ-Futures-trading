# MNQ Overnight-Level Sweep-Failure-Reclaim — Overnight-Range Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.329+)
**Status:** Track B, continuing the systematic application of the "reference-level activity-regime" filter recipe. Budget-free Discovery-phase, no variant budget consumed. **NULL for the discrimination hypothesis — a real, well-powered development-block effect (WIDE-range/reversion) that does not survive validation.**

## 1. Motivation

Applies the reference-level activity-regime filter recipe (v22.206-210, the one recipe proven to sharpen both `MNQ_CAA1` and `XAUUSD_ARLB1`) to the overnight-level sweep-failure-reclaim candidate (v21.6, MARGINAL — the best pooled MAE/MFE ratio, 1.133, found among any ACTIVE-list mechanism). This is the closest possible structural analog to the recipe's own two proven applications: `MNQ_CAA1`'s reference level is the prior RTH day's own range, and its filter conditions on that same window's own size; here the candidate's reference level IS the overnight session itself, so overnight range is not a related regime variable, it is the reference window's own size, directly.

Distinct from every prior conditioning attempt on v21.6 (clustering-ratio, v22.2/5, REJECTED for a frozen-threshold filter; directional asymmetry up- vs. down-sweep, v22.286, NULL) — overnight RANGE has never been tried on this specific candidate. (A related but distinct construction — prior-*day RTH* range conditioning the *prior-day-level* sweep-failure-reclaim, v21.3 — was already tested and closed NULL at v22.211; this screen uses the overnight window's own range on the overnight-level candidate specifically, the more structurally direct pairing.)

**NARROW-overnight-range account:** a level formed during a genuinely quiet overnight session is a cleaner, more meaningful boundary, favoring a stronger, more reliable fade/reclaim. **WIDE-overnight-range account:** a level formed during an already-volatile overnight session has already been tested under real pressure, favoring a stronger reaction when swept again during RTH. Both tested equally.

## 2. Construction

`scripts/mnq_overnight_sweep_reclaim_range_conditioning_evidence_gathering.py`. Reuses the frozen overnight-level sweep/reclaim event population verbatim (v21.6: `compute_overnight_levels`, `find_sweeps_and_reclaims`); each event tagged with that day's own overnight range (high − low of the overnight session), terciled within each block separately. Standard dev 2020-2022/validation 2023-2025 split; forward log-return at 5/10/15-minute horizons, signed onto the fade direction (`-reclaim_dir`).

## 3. Result

| Block | NARROW range | MID range | WIDE range |
|---|---|---|---|
| Dev (n=240/238/240) | ns at all 3 (5m p=0.43, 10m p=0.78, 15m p=0.38) | ns at all 3 (5m p=0.81, 10m p=0.18, 15m p=0.27) | ns 5m (p=0.16), ns 10m (p=0.11), **SIG 15m (p=0.0000, mean +0.00057, fade wins)** |
| Validation (n=237/236/238) | ns at all 3 (5m p=0.17, 10m p=0.14, 15m p=0.84) | ns at all 3 (5m p=0.24, 10m p=0.80, 15m p=0.83) | ns at all 3 (5m p=0.50, 10m p=0.21, **15m p=0.41, mean −0.00002**, wrong sign) |

Development's only significant cell is WIDE-range at 15m, decisively so (p=0.0000) — matching the WIDE-range account's own prediction. But validation's matching cell (WIDE-range, 15m) is not merely non-significant, it is essentially flat and slightly negatively signed — no replication at all, and no other cell in validation approaches significance in any tercile.

## 4. Classification

**NULL for the discrimination hypothesis.** A real, decisive development-block effect (WIDE-range/reversion favoring the fade) that does not survive validation in either significance or sign — the same recurring "real dev effect, fails validation" shape already documented extensively across this program's own conditioning attempts, including three prior applications of this exact filter recipe this segment (v22.327 MID-tercile validation-only near-miss, v22.328 opposite-subgroup ordering flip, v22.211 no discrimination at all). Does not alter v21.6's own pooled MARGINAL classification, which stands entirely on its own already-established evidence.

**Segment-level observation on the filter recipe itself:** across the four MARGINAL/ACTIVE-list candidates it has now been tried on this segment (multi-day extreme-move volume, v22.327; overnight-VWAP-deviation, v22.328; Doji-cluster, v22.329; overnight-level sweep-reclaim, this screen), the "reference-level activity-regime" recipe has NOT transferred cleanly to any of them — it remains, so far, a finding specific to `MNQ_CAA1` and `XAUUSD_ARLB1`'s own particular constructions (static, single-touch level tests with a heavy-volume or breakout trigger), not a generalizable filter for MARGINAL candidates broadly.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
