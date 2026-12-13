# MNQ Hunt Continuation Synthesis — RESEARCH_RULES.md v17.4/v17.5 Hunting Cycle (2026-08-13)

**Purpose**: consolidate 8 trials (CC through JJ, trial_ids 56-64, one trial number consumed twice by FF's
own bug-fix cycle) tested under the raised 75-trial MNQ budget and the v17.5 primary-source/layered-research
discipline, before deciding whether continued single-hypothesis spending is the best use of the 14 remaining
trials. Matches this project's own established practice (`EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS_2026-08-07.md`)
of periodic consolidation rather than letting individual reports accumulate without a synthesized view.

## 1. Full roster, this continuation

| Hypothesis | Mechanism | n | mean (pts) | p | Disposition |
|---|---|---|---|---|---|
| **CC** | Weekly Value Area breakdown → 1-day reversion (H_S extension, coarser timeframe) | 45 | +18.33 | 0.5116 | NOT SUPPORTED, weak near-miss |
| **DD** | Cross-asset (SMH/N225/GDAXI) correlation regime conditions MNQ momentum | 73 | +77.14 | 0.2024 | NOT SUPPORTED, near-miss — **weakened under extension (→II)** |
| **EE** | FOMC statement sentiment → 14:00-14:30 ET reaction | 29 | +23.21 | 0.1240 | NOT SUPPORTED, weak near-miss |
| **FF** | MNQ quarterly CME roll-date pressure reversal | 16 | +27.34 | 0.8592 | NOT SUPPORTED, clean null |
| **GG** | Mega-cap (AAPL/MSFT) earnings-reaction → MNQ continuation (PEAD-style) | 21 | +166.36 | 0.0752 | NOT SUPPORTED, strongest near-miss — **dissolved under extension (→HH)** |
| **HH** | GG extended to 5 constituents (+GOOGL/AMZN/META) | 23 | −5.53 | 0.9412 | NOT SUPPORTED, disconfirms GG |
| **II** | DD extended to 5-asset basket (+SPY/QQQE) | 73 | +43.41 | 0.4972 | NOT SUPPORTED, disconfirms DD's strength (not its sign) |
| **JJ** | FOMC minutes sentiment → 14:00-14:30 ET reaction (reuses EE's lexicon) | 31 | +3.19 | 0.7748 | NOT SUPPORTED, clean null |

**Zero wrong-signed results.** Every point estimate that had a directional prediction landed on the predicted
side of zero at first test. **Zero results have survived their own follow-up scrutiny where scrutiny was
applied** — both extension tests (GG→HH, DD→II) moved the result further from significance, one collapsing the
sign entirely.

## 2. The central finding: near-misses in this space do not hold up to extension

This is the most important, generalizable finding of this continuation, more valuable than any single
hypothesis's own result. Two of this continuation's most promising point estimates (GG, DD) were each extended
along their own most natural axis (more constituents; a broader, still-relevant basket) using data already
owned, with the extended construction frozen *before* looking at whether it would help. Both weakened; one
collapsed entirely and reversed sign. The most parsimonious, honest explanation: **these near-misses were
driven by a small number of idiosyncratic events within an already-small sample** (GG's own result leaned on
MSFT for 14 of 21 events; DD's basket was narrow enough that two additional highly-correlated proxies
materially diluted it), not by a genuine, generalizable mechanism. This is a textbook illustration of exactly
the overfitting risk RESEARCH_RULES.md 0.7's curve-fitting and threshold-artifact checks exist to catch — caught here
not by a bootstrap or a hold-out, but by the much simpler, equally valid method of asking "does this hold up
if I include one more equally-relevant data point the mechanism's own story says should behave the same way."

## 3. What this does and does not mean, at the confidence level RESEARCH_RULES.md §6 requires

**Established fact**: none of the 8 candidates tested this continuation clears H_S's own frozen-rule bar
(p<0.05, material). Two of the four most promising candidates were shown, via genuine extension, to be weaker
than they first appeared.

**What this does not mean**: it does not mean the MNQ mechanism space is exhausted, or that primary-source-
grounded discovery (RESEARCH_RULES.md v17.5's own newly-formalized discipline) is the wrong approach — every one of
these 8 candidates was a genuinely novel, non-duplicate, mechanism-first construction, not a manufactured
variant, and this is exactly the kind of honest, falsification-first record RESEARCH_RULES.md 0.6/0.7 call for. Two
clean nulls (FF, JJ) and two disconfirmed near-misses (HH, II) are real, valuable negative results — they
narrow the search space honestly rather than leaving ambiguous "maybe" results standing.

**What this session's own remaining-budget question actually is**: given the demonstrated pattern (correctly-
signed-but-fragile results, none surviving genuine scrutiny), continuing to generate one-off primary-source
candidates at the same rate has a plausible, but not certain, risk of producing more of the same — informative
individually, but with a lower expected "this one holds up" rate than the raw p-values alone might suggest,
now that this continuation has its own empirical track record of how its own near-misses behave under
extension.

## 4. Recommendation (engineering judgement, RESEARCH_RULES.md §6 category 3, not a rule)

Per RESEARCH_RULES.md 0.21 (deprioritization, not impossibility) and 0.7 (selectivity is the real comparative
advantage): rather than continue spending trials on undifferentiated fresh candidates at the prior pace, the
higher-value use of the remaining 14-trial budget is likely one of:
1. **A genuinely different mechanism *class*** from what this continuation has tried (all 8 were either
   level/regime-conditioned return predictors or event-window text-sentiment tests) — e.g., something using
   Databento's own MBO/MBP depth data (not touched this continuation, though extensively mined in the project's
   earlier v15-v16 cycle) or a genuine multi-layer A/B/C timeframe construction (0.16) with a lower-timeframe
   execution component, which nothing this continuation tested actually attempted.
2. **Applying the same extension-based robustness check *before* reporting any future near-miss as promising**,
   built into the research process from the start rather than as an afterthought — i.e., when a future candidate
   comes back correctly-signed with p in the 0.05-0.15 range, the very next step should be identifying its own
   natural extension axis and testing that immediately, before spending owner attention on a result that may
   not survive it.
3. **Owner input on priority** — continue broad, fast candidate generation at the current pace; slow down and
   invest more design time per candidate; or shift remaining budget toward Stage 2 work on H_S itself (still
   marginal, still has an open intraday-harvesting research question per RESEARCH_RULES.md 0.23 v17.5).

Not recommended: mechanically testing CC and EE for the same extension pattern already shown twice to weaken
near-misses of this general shape — the expected information gain is low given the now-demonstrated pattern,
and RESEARCH_RULES.md 0.7's own selectivity principle argues against spending scarce budget on a check whose likely
outcome is already reasonably well-predicted by DD's and GG's own results.

## 5. Variant budget status

61 of 75 genuine MNQ trials used, **14 remaining**, as of this synthesis.
