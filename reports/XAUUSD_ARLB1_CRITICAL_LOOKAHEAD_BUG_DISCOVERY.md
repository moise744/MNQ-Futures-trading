# XAUUSD_ARLB1 — CRITICAL Lookahead/Date-Alignment Bug Discovery

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.373)
**Status:** CRITICAL methodological finding — `XAUUSD_ARLB1`'s own entire evidentiary record traces to a confirmed lookahead bug, not a real market mechanism. Reclassified from PROMISING/EXPLORATORY to **ARTIFACT** (RESEARCH_RULES.md §23: "the original result traced to a methodological or data problem").

## 1. Summary

While building a fresh, unrelated cross-instrument screen (an overnight-session swing-point-density classifier applied to XAU/USD's own pre-New-York window, v22.372's own natural follow-up), a suspiciously decisive result surfaced a construction concern that led directly to discovering a genuine, confirmed lookahead bug in `XAUUSD_ARLB1`'s own original construction script (`scripts/xauusd_asian_range_london_breakout_evidence_gathering.py`, first introduced v22.67) — the single most consequential finding of this program's entire multi-hundred-version history, since `XAUUSD_ARLB1` is the sole formally-registered trial on the XAU/USD-OHLC ledger and has been the subject of over 20 subsequent validation, Stage-2, and Stage-3 rounds (v22.67-v22.106, v22.116, v22.226, v22.229-230), all built on top of the same flawed reference-level construction.

**Once the bug is corrected, the entire statistical effect — the two-gate pass, the 6/6-year replication, the favorable MAE/MFE, the CPCV pass, the PBO clean read, everything — disappears completely.** This is not a tradability problem (as with `MNQ_SMBR1`'s own BLOCKED-for-live-execution finding, v22.100, where the retrospective statistical pattern was real but not causally tradable) — this is a discovery that the original statistical pattern itself was never real to begin with; it was an artifact of comparing a London breakout against Asian-range data that had not yet occurred at the time of the breakout.

## 2. The bug, precisely

`engine/features/xauusd_sessions.py`'s own `session_label()` function assigns each bar to `{tokyo, london, new_york, off_hours}` based on local wall-clock hour in each session's own timezone, with an explicitly documented convention: overlapping hours are assigned to the LATER session ("NY wins London/NY overlap").

Tokyo's own raw local-hour mask (JST 00:00–08:59) corresponds to UTC ~15:00–23:59 of the PRECEDING UTC calendar date (Asia/Tokyo = UTC+9, so subtracting 9 hours from JST midnight crosses the UTC date boundary backward). New York's own raw local-hour mask (EST/EDT 08:00–16:59) corresponds to UTC ~13:00–21:59 of the SAME UTC calendar date. These two raw windows overlap heavily (UTC ~15:00–21:59), and per the documented NY-wins convention, that entire overlap is relabeled `"new_york"`, leaving only a narrow RESIDUAL `"tokyo"`-labeled fragment for a given UTC calendar date: **empirically verified as UTC ~22:00–23:59**, consistently across every date checked (2024-01-02 through 2024-01-12 sampled directly, and confirmed programmatically for the full 2020–2025 corpus below).

That means for a single UTC calendar date D, the chronological order of session labels is: **`london` (UTC ~08:00–13:00) → `new_york` (UTC ~13:00–22:00) → `tokyo` (UTC ~22:00–24:00)** — the residual "tokyo" fragment is the LAST session of the day, not the first.

`find_breakouts()` in the original script computes:
```python
tokyo = full[full["session"] == "tokyo"]
asian_hi = tokyo.groupby("utc_date")["high"].max()
asian_lo = tokyo.groupby("utc_date")["low"].min()
london["asian_hi"] = london["utc_date"].map(asian_hi)   # SAME utc_date, no shift
```
This maps the SAME calendar date's own residual "tokyo" fragment (chronologically LAST) onto that SAME date's own "london" bars (chronologically FIRST). Every "Asian range" value used to test a London breakout is therefore price data from **9–16 hours in the future** relative to the breakout bar it is being compared against.

## 3. Direct verification (not assumed — measured)

Two independent checks, both run on the full 2020–2025 corpus:

**(a) Timestamp-ordering check**: for every actual London breakout event in the original construction, is the breakout bar's own timestamp before or after the same-date Tokyo data used to define its own reference level?

```
fraction of london breakout bars whose own timestamp is BEFORE the same-date
tokyo data used to define their own reference level: 1.0000  (100%)
```

Every single breakout event's reference level was, without exception, computed from data that had not yet occurred.

**(b) Reproduction-then-correction check**: the original (buggy) construction was re-run verbatim on a fresh corpus load and reproduces the exact previously-published numbers, ruling out any other discrepancy:

| Block | n events | Horizon | ORIGINAL fade mean | ORIGINAL p |
|---|---|---|---|---|
| Dev | 982 | 15m | +0.000155 | 0.0000 |
| Dev | | 30m | +0.000238 | 0.0000 |
| Dev | | 60m | +0.000341 | 0.0000 |
| Val | 952 | 15m | +0.000131 | 0.0007 |
| Val | | 30m | +0.000159 | 0.0007 |
| Val | | 60m | +0.000354 | 0.0000 |

(Exactly matching the numbers originally reported at v22.67.)

The construction was then corrected to use `tokyo(D-1)` — the residual fragment from the PRECEDING UTC calendar date, which genuinely does precede that date's own London session — mapped onto `london(D)`, and re-verified as 100% causally valid (every breakout bar's own timestamp now genuinely postdates the reference-level data used):

| Block | n events | Horizon | CORRECTED fade mean | CORRECTED p |
|---|---|---|---|---|
| Dev | 973 | 15m | +0.000006 | 0.7453 |
| Dev | | 30m | +0.000030 | 0.4260 |
| Dev | | 60m | −0.000024 | 0.7580 |
| Val | 948 | 15m | −0.000046 | 0.1900 |
| Val | | 30m | −0.000033 | 0.5153 |
| Val | | 60m | +0.000024 | 0.5913 |

**No cell approaches significance in either block at any horizon.** The corrected, causally valid construction shows no detectable effect. Event counts are nearly identical (973/948 vs. 982/952 — a ~1% difference from the date-boundary shift, not a construction failure).

Script: `scripts/xauusd_arlb1_critical_lookahead_bug_diagnostic.py`.

## 4. Why this evaded 20+ prior validation rounds

`v22.101`'s own "causal-executability confirmation" pass explicitly stated: *"`XAUUSD_ARLB1`'s own entry (a close beyond an ALREADY-COMPLETED prior session's own range) requires no retrospective knowledge — the Asian range is fully known before London begins, and the breakout check uses only the current bar's own close — confirmed genuinely causal, no look-ahead issue."* This reasoning was correct in its ABSTRACT logic (a genuinely completed prior session's range is a legitimate reference level) but was never checked against the actual bar timestamps the code was using — it assumed `session_label`'s own "tokyo" tag for a given UTC calendar date meant "the Asian session that precedes that date's own London," without verifying this empirically. It does not; it means "the residual Asian-labeled fragment on that date," which — because of the NY-wins-overlap precedence rule — is actually the LAST session of that date, not the first.

Every subsequent diligence round (v22.68's own timing-concentration check, v22.69's own parameter-robustness grid, v22.97's own Stage 2 exit-method work, v22.101's own CPCV/PBO, v22.103's own deployment-readiness audit, v22.105's own execution-degradation stress test, v22.106's own scalp-translation work, v22.116's own final consolidated report, v22.226's own 2026 holdout replication, v22.229's own causal-filter verification, v22.230's own live-signals-module parity tests) inherited and re-confirmed the SAME underlying event population and reference-level construction without ever independently re-deriving the timestamp relationship from first principles — each treated v22.101's own causality claim as already-settled ground truth rather than re-verifying it. This is a genuinely instructive process lesson: **a "causal-executability confirmation" is itself a claim that needs empirical timestamp verification (as done here), not merely abstract reasoning about what a label is presumed to mean.**

## 5. What this does and does not affect

- **`XAUUSD_ARLB1`'s own registered hypothesis, trial log entry (trial_id=1, XAU/USD-OHLC ledger), and every downstream Stage 2/3 document are reclassified ARTIFACT.** The variant-budget slot itself is NOT refunded or reopened for a different candidate under the same trial_id (Part II §II.13's own reopening-policy discipline) — the ledger still shows 1/60 used, but the trial's own classification is now ARTIFACT, not PROMISING/EXPLORATORY.
- **The registered specification is NOT modified or retuned** — this is a discovery that the original evidentiary basis was invalid, not an optimization of a still-valid mechanism. Nothing about `find_breakouts()`'s own frozen parameters is changed; the corrected timestamp-alignment IS a different, new construction (tokyo(D-1)→london(D)), tested here purely as a diagnostic to determine whether ANY real effect survives, not as a replacement registration.
- **A genuinely fresh, causally-valid version of the underlying idea (Asian-range set the night before, tested against London's own breakout) now exists as Discovery-phase-only evidence: NULL.** If the owner wishes to pursue a corrected version of this mechanism as a NEW hypothesis, it would require its own fresh Discovery-phase workup (robustness, replication, cost-check) from this NULL starting point — not a resurrection of `XAUUSD_ARLB1`'s own prior "positive" record, which is now known to be invalid.
- **`MNQ_CAA1`, `MNQ_SMBR1`, and `MNQ_MDEHV1` are entirely unaffected** — none of them use `session_label` or any Tokyo/London/NY session-pairing construction; this bug is specific to XAU/USD's own session-based scripts.
- **Other XAU/USD screens using the same "tokyo(same-date)+london(same-date)" or "tokyo(same-date)+london(same-date) → new_york(same-date)" pattern are also flagged as suspect and require their own re-verification** — most directly, `XAUUSD_PRE_NY_RANGE_VOLATILITY_EVIDENCE_GATHERING.md` (v22.186, currently classified PROMISING/EXPLORATORY for magnitude) uses the identical same-date `tokyo+london → new_york` grouping. Because that screen's own target is a RANGE (order-independent max/min), the contamination is less severe than ARLB1's own open-to-close DIRECTION test, but the residual same-date Tokyo fragment (occurring immediately after NY closes) could still mechanically inflate the measured NY-volatility correlation, since post-NY-close prices plausibly still reflect however volatile NY itself was. **This requires its own dedicated re-verification pass, not yet completed as part of this report** — flagged explicitly as the highest-priority next item, not silently left standing.
- **XAU/USD screens using a DIFFERENT session pairing that does not require this same-date tokyo+london→same-date-target grouping are NOT automatically implicated** — e.g., any construction already using an explicit prior-date offset, or any construction that never combines "tokyo" with same-date "london"/"new_york", should be checked individually before being assumed clean or assumed contaminated.

## 6. Re-verification of v22.186 (pre-NY range magnitude classifier) — CONFIRMED, not affected

`XAUUSD_PRE_NY_RANGE_VOLATILITY_EVIDENCE_GATHERING.md` (v22.186) uses the identical same-UTC-date `tokyo`+`london` grouping flagged above, but its own target (a max-high-minus-min-low RANGE, order-independent) is structurally less vulnerable to the same-date contamination than `XAUUSD_ARLB1`'s own order-dependent open-to-close DIRECTION test. Re-run with the identical corrected `tokyo(D-1)+london(D)` mapping (script: `scripts/xauusd_pre_ny_range_volatility_causal_reverification.py`):

| Construction | Block | LOW-tercile mean NY RV | HIGH-tercile mean NY RV | diff | p |
|---|---|---|---|---|---|
| Original (buggy) | Dev | 0.000164 | 0.000479 | +0.000316 | 0.0000 |
| Original (buggy) | Val | 0.000176 | 0.000440 | +0.000264 | 0.0000 |
| Corrected | Dev | 0.000128 | 0.000520 | +0.000392 | 0.0000 |
| Corrected | Val | 0.000126 | 0.000488 | +0.000362 | 0.0000 |

**The effect not only survives the correction — it strengthens slightly in both blocks** (removing the contaminated same-day tail fragment and replacing it with the genuinely preceding night's own Tokyo residual produces an even cleaner, more coherent "coiled spring" relationship). **`XAUUSD_PRE_NY_RANGE_VOLATILITY_EVIDENCE_GATHERING.md`'s own PROMISING/EXPLORATORY classification for magnitude is CONFIRMED, not an artifact** — order-independent range-based constructions using this same-date grouping pattern are far less vulnerable to this specific defect than order-dependent directional ones, though each such construction still warrants its own individual re-verification rather than being assumed clean by analogy.

## 7. Immediate corrective actions taken

1. `XAUUSD_ARLB1` reclassified ARTIFACT in the Part III variant-budget summary table and in this dedicated report.
2. `MEMORY.md` updated (this materially changes the program-level picture: the project's own sole formally-registered XAU/USD candidate, subject to extensive deployment-readiness work, is not a real edge).
3. `XAUUSD_PRE_NY_RANGE_VOLATILITY_EVIDENCE_GATHERING.md` (v22.186) re-verified with the corrected construction — CONFIRMED unaffected, classification unchanged (§6).
4. Any FUTURE XAU/USD construction combining `tokyo`+`london` and grouping by the SAME `utc_date` (whether as a predictor of same-date `new_york`, or in any other pairing) must use the corrected `tokyo(D-1)` offset going forward — this is now a standing construction requirement for this track, not merely a one-off fix.
5. A grep audit of every existing XAU/USD script referencing both `tokyo` and `london` found one further affected screen: `scripts/xauusd_asian_late_extreme_london_direction_evidence_gathering.py` (v22.219, already classified NULL) joins a same-date `tokyo` panel against a same-date `london` panel the same way — since tokyo(D)'s residual fragment occurs chronologically AFTER london(D), this specific screen's own causal narrative ("Asian late-extreme timing predicts the FOLLOWING London direction") is actually backwards (it tests whether a LATER tokyo movement correlates with an EARLIER london return), though because the screen is already NULL and does not feed any registered candidate, this is disclosed as a known, lower-priority accuracy issue rather than re-verified in full here. No other XAU/USD script in the corpus combines `tokyo` and `london` into a single same-date panel (verified via a full-corpus grep of every script referencing both session labels) — the remaining tokyo/london co-references (`xauusd_phase5_h2_session_relationship.py`, `xauusd_phaseC_session_comparison_evidence_gathering.py`) test each session as an independently-filtered subset of an otherwise-unrelated base construction, never joining them into a single combined panel, and are unaffected.

Full pytest suite reconfirmed 274 passed (no engine/production code was modified — this is a diagnostic-only finding on already-registered/already-classified constructions, no code path exercised by the test suite was touched). Not logged as a new hypothesis test against any variant budget — this is a validity/causality diagnostic, mirroring the precedent of `MNQ_SMBR1`'s own v22.100 CRITICAL finding.
