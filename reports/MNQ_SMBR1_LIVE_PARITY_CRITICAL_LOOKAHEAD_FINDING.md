# MNQ_SMBR1 — Critical Live-Data-Parity Finding: The Registered Edge Is Not Causally Executable

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.100)
**Status:** Live-data-parity check (Part II §II.10), requested as part of "live-data parity and paper-trading preparation using the frozen Stage-3 specification." **This is a decisive, serious finding that blocks live/paper deployment of `MNQ_SMBR1` as currently specified — reported honestly and in full, per this program's own established practice of treating a well-documented negative result as genuinely valuable research (Part I §1), the same way the `FFFFFF` and Monday-RTH strategies' own real, serious bugs were found and disclosed rather than smoothed over.**
**Script:** `scripts/mnq_smbr1_live_causal_reformulation_check.py`

## 1. The issue

`MNQ_SMBR1`'s own registered construction defines entry as "at the streak's own final bar's own close." Whether a given bar IS the streak's own final bar is only knowable in retrospect — it requires observing the NEXT bar's own direction to confirm the streak did not continue further. **A live/causal execution system cannot know, at the moment a qualifying bar closes, whether it is "the final bar" (entitled to a signal) or merely an interior bar of a still-forming, longer streak** — the original Python construction only ever fires once per maximal streak, at its own true end, which requires seeing one bar beyond the signal bar itself.

This is a subtle form of look-ahead that evaded this program's own standard "does this feature use bar i+1's data" check (Part II §II.7), because the FEATURE itself (streak length and body-shape up to bar i) genuinely uses only bar i and earlier — but the EVENT SELECTION (which bars are treated as eligible "final" bars in the backtested population, as opposed to excluded interior bars of a longer streak) implicitly depends on bar i+1's own direction.

## 2. The test

Two independent, fully causal reformulations of the identical underlying idea were tested, asking whether the measured edge survives once genuine causality is enforced:

**Reformulation 1 — first-qualifying-bar**: fire the signal at the FIRST bar where the streak-so-far reaches length ≥3 and is monotonic-so-far, without waiting to see if the streak keeps extending. Genuinely causal, but a materially different (larger, less selective) event population than the registered one.

**Reformulation 2 — next-bar-after-final**: keep the EXACT SAME registered event population (the streak's own retrospective final bar), but enter one bar later, at the very next bar's own close — the bar whose own direction change is what retrospectively confirmed the prior bar was final. Fully causal, and uses the IDENTICAL event count (n=8,190 dev / 7,651 validation) as the registered trial, delayed by exactly one bar. This is the cleanest possible controlled test.

## 3. Results

| Reformulation | Block | n | mean | p |
|---|---|---|---|---|
| 1 (first-qualifying-bar) | Dev | 13,552 | +0.000002 | 0.9213 |
| 1 (first-qualifying-bar) | Val | 12,661 | −0.000019 | 0.3513 |
| 2 (next-bar-after-final, same n as registered) | Dev | 8,190 | −0.000001 | 0.9680 |
| 2 (next-bar-after-final, same n as registered) | Val | 7,651 | −0.000023 | 0.3307 |

**Both fully causal reformulations collapse to a clean, decisive null** — point estimates essentially exactly zero, p-values nowhere near significance, in both development and validation, for both reformulations independently.

**Reformulation 2 is the more decisive of the two**: it uses the identical event population as the registered trial (verified: n=8,190 dev matches exactly), changing only the entry timing by one bar. This rules out "a different, less selective event-detection algorithm" as an explanation — the SAME events, entered one bar later, show no edge at all.

## 4. Interpretation

**The entire measured 15-minute forward-return effect is concentrated specifically in the single bar immediately following the streak's own retrospective final bar** — the very bar whose own direction reversal is what defines "the streak has ended" in the first place. Once that bar has already closed (the only way to know, causally, that the streak has ended), essentially all of the edge has already occurred and cannot be captured. This is not a minor execution-slippage concern — it is a structural, load-bearing dependency on information that is, by construction, unavailable at the moment a causal system could act.

**This is analogous to, though more subtle than, a classic look-ahead bias** — akin to defining a signal using tomorrow's own high, except here the leaked information is only a same-bar directional fact (whether the immediately following bar reverses), not a raw future price level. It was not caught during the extensive Discovery/Stage 1/Stage 2/CPCV/DSR pipeline (45+ diligence checks across v22.76–v22.96) because every one of those checks correctly verified the FEATURE construction was causal (no bar i+1 data used in computing streak length or body shape) — none of them specifically asked "is the retrospective final-bar-of-streak EVENT SELECTION itself causally knowable at signal time," which is a genuinely different question.

**This finding does NOT invalidate the underlying retrospective statistical pattern as Discovery-phase research** — the pattern that "a monotonic-body streak's own true final bar tends to be followed by reversal" is real, well-replicated, and remains valid research of record exactly as reported (two-gate pass, 6/6-year replication, 28/28 CPCV, cross-instrument/session generalization). What this finding shows is that **this specific pattern cannot be converted into a live-executable trading signal in its current form** — Question C (tradability, RESEARCH_RULES.md §6) is answered decisively NO, for a reason more fundamental than cost or slippage: the signal itself is not causally actionable.

## 5. What this means for `MNQ_SMBR1`'s own classification and next steps

- **Classification revised**: `MNQ_SMBR1` remains PROMISING/EXPLORATORY for the retrospective statistical claim (Question A/B), but is now explicitly flagged **BLOCKED for live/paper deployment as specified** (Part I §23's own taxonomy) — not because of a data limitation, but because the signal's own event-selection logic is not causally executable.
- **Live-data parity and paper-trading preparation, as requested, cannot proceed for this construction** — writing a Pine Script or paper-trading harness that implements the registered logic literally would either (a) be non-causal and therefore not something any real broker/platform could execute, or (b) if forced into a causal form (as tested above), would trade a construction with no demonstrated edge. Neither is an honest deliverable, and neither was produced.
- **The formal registration (MNQ-OHLC Trial #2) and all Stage 1/Stage 2 statistical results stand unchanged as research of record** — this finding does not retroactively alter what was measured, only what can honestly be claimed about live deployability going forward.
- **A genuinely new research question, not a continuation of `MNQ_SMBR1` as registered**, is whether a causally-executable variant capturing a similar mechanism exists (e.g., using intrabar/sub-minute data to detect a reversal in progress rather than waiting for a full bar's own close, or reframing the mechanism around a different, causally-knowable confirmation signal) — this would be new Discovery-phase work under a new hypothesis ID, not a modification of `MNQ_SMBR1`'s own registered specification, per Part II §II.12.

## 6. What this document is not

This is not a re-test or an invalidation of the formal registration's own numbers — those remain accurate descriptions of the retrospective pattern. This is not a recommendation to deregister or delete the trial (Part I §23: "never delete a rejected or null hypothesis from the research record"). It is a rigorous, honest live-data-parity finding of exactly the kind Part II §II.10 exists to produce, arrived at specifically because this preparation work was done carefully rather than treated as a formality — the same discipline that previously caught real, serious deployment bugs in the `FFFFFF` and Monday-RTH strategies before they could matter.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — a diagnostic finding, not a new hypothesis test.
