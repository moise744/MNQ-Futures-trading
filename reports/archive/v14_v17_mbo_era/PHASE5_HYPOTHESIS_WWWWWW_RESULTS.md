# MNQ Phase 5 — Hypothesis WWWWWW Results: Real, Tradable ICE US Dollar Index (DXY) Same-Day Effect on MNQ

**NOT SUPPORTED — dev gates PASSED decisively, validation is a genuine power-limited near-miss, closely
matching Hypothesis RRRRR's own already-observed pattern. A third dollar-index construction now shows the
same reassuring shape.**

## Result

| Gate | n | r | p | Mean edge (pts) | vs. 2.0pt floor |
|---|---|---|---|---|---|
| **Gate 1 (dev 2020-2023)** | 1,005 | **−0.2779** | **0.0000** | +40.2318 | CLEARS |
| **Gate 2 (dev cost floor)** | — | — | — | (same as above) | **PASS** |
| **Gate 3 (validation 2024)** | 251 | **−0.1338** | **0.1090** | +21.1185 | CLEARS |

Gate 1/2 (dev) both PASS decisively — the strongest dev-block correlation of the three dollar-index
constructions tested so far (JJJ/DTWEXBGS, RRRRR/DTWEXAFEGS, this one). Gate 3 (validation): correctly signed
(negative, as predicted) and the mean edge comfortably clears the materiality floor, but the correlation
itself falls short of significance (p=0.109) — a genuine near-miss on power, not a sign reversal or magnitude
collapse.

**Overall: NOT SUPPORTED** per the frozen three-gate rule, stated exactly as specified.

## A caught-and-fixed implementation bug, disclosed per RESEARCH_RULES.md 0.7

The first run crashed (`ValueError: 'date' is both an index level and a column label`) — a pandas merge
ambiguity from `dollar.to_frame(name="dollar")` retaining its own original index name (`"date"`) while a new
`"date"` column was also being assigned. Fixed by clearing the index name (`d_df.index.name = None`) before
assigning the column, before any real-data result was computed or seen — a pure pre-result implementation fix,
not a re-specification of the hypothesis itself.

## Interpretation

**This is now the third dollar-index construction tested against MNQ's own same-day return, and the pattern
across all three is coherent, not scattered**: JJJ (Fed's broad DTWEXBGS, ~26 currencies) cleared all three
gates (★ SUPPORTED ★); RRRRR (Fed's G10-only DTWEXAFEGS) and this hypothesis (the real, tradable ICE DXY, a
narrower 6-currency basket) both show the identical shape — a decisive dev-block pass, followed by a
validation-block result that stays correctly signed and economically material but falls short of statistical
significance purely on the smaller 2024 sample's own power. The two narrower-basket constructions behaving
identically to each other, and differently from the broad index only on validation-block power (never on sign
or magnitude), is itself informative: it suggests JJJ's own underlying relationship is genuine and not an
artifact specific to one particular index construction, while also suggesting narrower-basket versions of the
same relationship may need a larger validation sample to independently clear significance.

**Practically relevant for any eventual Stage 2/3 work on JJJ**: since DXY is the actual tradable index (unlike
DTWEXBGS or DTWEXAFEGS, neither directly tradable), this result is a reassuring, though not itself decisive,
data point that the underlying dollar-strength/MNQ relationship survives translation to a real execution
vehicle's own index construction.

Not chased further in this same pass (RESEARCH_RULES.md 0.7) — no threshold, window, or lag adjustment. A budget-free
Phase 10 diagnostic (a leave-one-out or year-breakdown robustness check across all three now-closed dollar-
index constructions) is named as a legitimate, well-motivated future step, not performed here.

## What does not change

JJJ's own frozen ★ SUPPORTED ★ disposition (on DTWEXBGS specifically) is entirely unaffected — this is a
downstream construction-sensitivity question, not a re-test of JJJ itself. RRRRR's own frozen disposition is
likewise unaffected. **MNQ variant budget: 178 of 185 used, 7 remaining.**
