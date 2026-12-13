# MNQ/XAU-USD OHLC-Refocused Track B Search — Consolidated Synthesis (v22.258-280)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.280)
**Scope:** All Track B screens run since the owner's own explicit course correction (2026-09-10): *"Find new mechanisms that could produce a small, short-horizon directional imbalance on MNQ, goldusd, using OHLC. why ar you using macro?"* — every screen in this batch is OHLC(+volume)-native price-structure research; no macro, cross-asset, options-surface, or COT data was used anywhere in this segment, per the standing correction (`feedback_ohlc_only_not_macro_for_track_b`).

## 1. Standing constraints, unweakened throughout

`MNQ_CAA1` and `XAUUSD_ARLB1` remain completely FROZEN (v22.233) — no deployment, optimization, retuning, or modification of either registered specification. Every screen in this batch is a genuinely new, independent hypothesis.

## 2. Tally (v22.258-280, 23 dated RESEARCH_RULES.md entries, 13 distinct constructions each tested on both instruments where the construction admits it)

| Construction | MNQ | XAU/USD |
|---|---|---|
| Body-gap run (non-overlapping bodies) | NULL | — |
| Conviction bar (large range + close-at-extreme) | MARGINAL | **PROMISING/EXPLORATORY (existence), REJECTED (cost)** |
| Single-bar absorption (real bug caught+fixed: forward-scan-confirmation lookahead) | NULL (post-fix) | — |
| Prior-day VWAP absorption | NULL | — |
| Prior-close absorption | NULL (genuine block-level sign reversal) | — |
| Overnight session-split breakout (Asian/European-equivalent) | NULL | — |
| Chop-break (end of an alternating run) | NULL (decisive) | — |
| Opening-hour/closing-hour sweep | MARGINAL | — |
| Range-expansion streak | NULL (decisive) | — |
| Inside Day (daily containment) | NULL (opposite-signed block contradiction) | NULL |
| Gap-fill-then-reaction (two-stage EVENT→REACTION) | NULL | NULL (cleaner) |
| New-extreme drought-length conditioning | NULL (discrimination) | — |
| Doji cluster breakout | **MARGINAL** (3/6-yr replication, non-single-year) | NULL |
| Volume-accelerating momentum burst (causal-by-design) | **MARGINAL** | **MARGINAL** (cleaner dev signature, cross-instrument corroborating) |
| SMA(20) rejection | NULL | NULL (decisive) |
| Two-sided rejection bar breakout | NULL (decisive) | NULL |

**Overall: 3 MARGINAL findings, 0 clean two-gate passes, 0 formally registered.** One genuinely important methodological catch (the single-bar-absorption forward-scan-confirmation lookahead bug, v22.260 — saved as a standalone, generalizable lesson, `feedback_forward_scan_confirmation_causality.md`).

## 3. The two most encouraging leads, and why neither is deployable yet

- **XAU/USD conviction bar** (v22.267): the cleanest statistical existence claim in this batch — a genuine partial two-gate pass, 6/6-year sign consistency with zero dissent — but **decisively REJECTED on realistic cost**: the event's own definition (a top-decile-range bar) is mechanically tied to exactly the volatile conditions where the real bid/ask spread widens too (mean entry spread 8-9× the gross edge). This is the third confirmed instance of this exact endogenous-cost failure mode in the program's history (after the spread-spike-direction screen, v22.156, and the weekend Judas-swing candidate, v22.246-247).
- **Volume-accelerating momentum burst** (v22.275-276): the most cross-instrument-corroborating shape found this batch — both MNQ and XAU/USD independently show a decisive, well-powered development-block reversal effect for the identical construction, both fading (without flipping) in validation. Neither instrument's own validation block clears significance, so this remains MARGINAL on both, not escalated further.
- **Doji cluster breakout** (v22.273): a real, 3-of-6-year-replicated continuation effect on MNQ spanning both the dev and validation blocks (not the single-year-concentration artifact this program has repeatedly calibrated against) — but the pooled two-gate standard is not cleared, and the XAU/USD version does not replicate it at all.

## 4. Recurring lessons reconfirmed this batch

- **The endogenous-cost failure mode** (an event defined by extremeness is mechanically tied to the moment real transaction costs widen) is now a well-established, three-times-confirmed pattern specific to XAU/USD's own real-spread cost structure — any future "large/extreme bar" construction on XAU/USD should expect this risk and check it early, before extensive further diligence.
- **The forward-scan-confirmation lookahead trap** (measuring a forward-return window from the TRIGGER bar rather than the CONFIRMATION bar when a construction requires scanning forward to confirm an event) is now documented as a second, independent instance of the general "retrospective knowledge" lookahead family (after `MNQ_SMBR1`'s own confirmed flaw) — any future construction requiring a forward scan must be checked for this specific bug before trusting a too-clean result.
- **Causal-by-design discipline**: the volume-accelerating-momentum-burst and new-extreme-drought screens were both deliberately built to fire at the FIRST bar where a pattern already fully qualifies (never requiring later confirmation) — directly applying the lesson from `MNQ_SMBR1`'s own retrospective-final-bar flaw before running, rather than discovering it after the fact.
- Classical, single-bar/multi-bar candle geometries (two-sided rejection, plain SMA rejection) continue to show no detectable directional content on either instrument — consistent with the broader pattern that decades-old, widely-taught retail indicators tend to be arbitraged away (the staleness gate, Part II §II.7).

## 5. Next steps, not decided (original assessment, v22.281)

No candidate from this batch is ready for formal pre-registration. Two reasonable paths, offered not decided: (a) continue the OHLC-native search for a construction that clears both the two-gate standard AND a realistic-cost check simultaneously (the binding constraint every promising lead in this batch has failed on cost, not existence); (b) revisit the doji-cluster or volume-accelerating-burst candidates with a realistic-cost check of their own, even though neither cleared the two-gate standard, to see whether their own economics are more forgiving than the conviction bar's (their gross magnitudes are smaller, so this is not expected to help, but has not been directly checked). Per the owner's own standing fully-autonomous instruction, the search continues without further prompting.

## 6. Addendum: v22.282-288 (path (b) pursued, plus 5 further fresh screens)

**Path (b) result — confirmed not to help, as anticipated**: the MNQ Doji-cluster cost check (v22.282) shows development doesn't even clear GROSS significance at the point-value level, and validation's own real gross edge (+3.96pt, p=0.008) loses net-of-cost significance (p=0.11) once the disclosed 1.5-point cost is applied — a genuine power limitation, weaker than `MNQ_CAA1`'s own equivalent check. The XAU/USD volume-accelerating-burst cost check (v22.285) is more decisive: net of the corpus's own real spread, BOTH blocks turn significantly negative (p=0.0000, win rate ~36%) — a **FOURTH confirmed instance** of the same endogenous-cost failure mode (joining v22.156, v22.246-247, v22.267). The pattern is now well-established enough that any future "extreme/accelerating bar" construction on XAU/USD should be checked against realistic cost early, before extensive further diligence, per the standing recommendation in §4.

**Five further fresh screens (v22.283, v22.284, v22.286, v22.287, v22.288), all closed NULL**: overnight-return × overnight-range conditioning (discrimination hypothesis unsupported, mild non-significant texture only); VWAP-TWAP cumulative spread (clean sign-flip null); overnight-sweep directional asymmetry (the pre-registered mechanism — MNQ's own upward drift implying a stronger down-sweep effect — was **contradicted**, not merely unconfirmed: it is the up-sweep-faded-short subset that carries the real, non-replicating development effect); the classical 4-bar "Three Line Strike" candlestick pattern (decisive null, staleness gate); overnight-range midpoint bias (mirrors the already-NULL Initial-Balance-bias screen's own shape exactly).

**Updated tally (v22.258-288, 31 dated entries)**: still 3 MARGINAL findings (unchanged from §2), still 0 clean two-gate passes, still 0 formal registrations. The endogenous-cost pattern is now the single most load-bearing finding of this entire search phase — four independent constructions, each with a real, sometimes decisive gross statistical effect, uniformly fail on realistic XAU/USD cost. No genuinely new avenue has yet sidestepped this constraint; the search continues per the owner's own standing fully-autonomous instruction.

Full pytest suite reconfirmed 274 passed throughout this entire batch, including the v22.282-288 addendum. Framework-only synthesis — no new hypothesis tested, no result altered, not logged against any variant budget.
