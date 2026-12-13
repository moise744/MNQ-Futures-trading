# Phase 5 — Hypothesis HH: Mechanism Development + Pre-Registration
## Mega-Cap Earnings-Reaction Index Continuation, Extended — 5-Constituent Follow-Up to Hypothesis GG

**Status: pre-registered BEFORE any GOOGL/AMZN/META price or earnings data has been fetched or looked at** —
the constituent list, construction, and decision rule below are frozen first, exactly matching the discipline
RESEARCH_RULES.md 0.7/0.19 requires for a conceptual change (extending the constituent set is a new variant, not a free
parameter tweak). Sixth new MNQ hypothesis under the v17.4-raised 75-trial budget, an explicit, owner-directed
follow-up to `PHASE5_HYPOTHESIS_GG_RESULTS.md` (n=21, mean+166.36pt, p=0.0752 — the strongest near-miss this
continuation has produced, NOT SUPPORTED under its own frozen rule, flagged there as a legitimate candidate for
exactly this kind of larger-sample extension).

## 0. Why this is a new, separately-logged variant, not a re-run of GG

RESEARCH_RULES.md 0.19: a conceptual/structural change (here, extending the constituent list from 2 to 5 companies) is
a new hypothesis variant, logged with the same discipline as a fresh trial, not folded silently into the
original's own result. **This is not a post-hoc rescue of GG's own near-miss** — GOOGL, AMZN, and META's own
price/earnings data have not been fetched or examined at any point before this pre-registration was written;
the extension is motivated by GG's own stated methodological limitation (n=21 leans heavily on one company via
the non-overlap filter) and the general, pre-existing logic that a *larger, independently-justified* sample of
the same mechanism is a legitimate way to gain power — not by having peeked at whether more companies would
help.

## 1. Mechanism — unchanged from GG

See `PHASE5_HYPOTHESIS_GG_PREREGISTRATION.md` §1 for the full statement (PEAD applied at the
single-constituent-to-index level, named loser: participants trading the index without accounting for a
dominant constituent's own just-realized earnings reaction). Not restated in full here; nothing about the
mechanism itself changes.

## 2. What changes from GG — the constituent list only

**Constituents, frozen now**: AAPL, MSFT (GG's own two), plus **GOOGL, AMZN, META** — the next three largest
NDX-100 weights after NVDA (tested separately in AA)/AAPL/MSFT, a natural, pre-specified extension to "the top
tier of mega-cap weight," not an arbitrarily large or cherry-picked list. AVGO and TSLA are explicitly
**not** included in this round — a deliberate, stated boundary (five names, not an open-ended search through
the whole mega-cap universe looking for whichever set produces significance), left as a possible further
extension only if independently re-justified later, not silently added if this round's own result disappoints.

Every other element of the construction is **identical to GG**, unchanged: signal = `sign(reaction-session
return)`, reaction session = next trading day for AMC (confirmed via SEC EDGAR `acceptanceDateTime`, same
method as GG; BMO/unknown fallback logic identical to GG's own if any of the three new companies' events turn
out not to be AMC — not assumed in advance), target = MNQ 5-trading-day-forward return via the corrected
trading-day construction, direction-aligned test statistic, non-overlapping minimum-gap filter (5 trading
days), `block_bootstrap_mean` (block_size=1, n_bootstrap=5000, seed=0), materiality floor 2.0 points, alpha
0.05.

## 3. Decision rule (frozen)

**SUPPORTED** if `p < 0.05` AND `point_estimate > 0` AND `point_estimate > 2.0` on the pooled 5-constituent,
non-overlapping sample. **NOT SUPPORTED** otherwise. No constituent, window, or threshold will be altered
after the new data is fetched or results are seen.

## 4. Variant budget

Sixth trial under the v17.4-raised 75-trial ceiling (58/75 used before this trial, 17 remaining). Logged as
`hypothesis_id="H_HH_megacap_earnings_index_continuation_extended"`, phase 5, once results are computed.
