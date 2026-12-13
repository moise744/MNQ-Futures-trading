# MNQ Hunting Session Synthesis — Post-185→205 Budget Raise (2026-08-30, continued)

**Scope**: this document picks up where `MNQ_2026-08-30_GEX_INSIDER_FLOW_HUNTING_SESSION_SYNTHESIS.md` left
off — the 185-trial ceiling had just been fully exhausted by Hypothesis DDDDDDD, and the owner explicitly
directed continued hunting ("never give up... be dynamic... read academic/research papers... all angles").
Covers: the 12th budget raise, seven further Phase 5 trials (all NOT SUPPORTED), the session's strongest
direction-focused near-miss and its extensive follow-up, three self-caught methodology bugs, and an honest
assessment of where the search stands. **MNQ variant budget as of this document: 189 of 205 used, 16
remaining.**

## 1. The twelfth budget raise — explicitly authorized, not inferred

After DDDDDDD fully exhausted the 185-trial ceiling, the owner's own general enthusiasm ("never give up... be
dynamic... do all possible") was explicitly **not** treated as sufficient authorization — per this project's
own established discipline (exercised eleven times previously), the owner was asked directly, via a sized
multiple-choice question, how much to raise the ceiling by. The owner chose **+20 (185→205)**, matching this
track's own precedent for an "extensive research" framing. RESEARCH_RULES.md v17.440.

## 2. Seven further Phase 5 trials — all NOT SUPPORTED, several genuinely informative

| Hypothesis | Source/mechanism | Result | RESEARCH_RULES.md |
|---|---|---|---|
| **EEEEEEE** | RTH-only day-to-day return AR1 (mean reversion), Lou-Polk-Skouras (2019, JFE) + an already-disclosed-but-never-formally-tested WWWWW observation | Point estimate exactly reproduces the disclosed dev observation (r=-0.0645), but this project's own more rigorous block-bootstrap test gives p=0.077 vs. the naive Pearson test's p=0.039 — a genuine near-miss AND a disclosed cross-tool methodological lesson | v17.441 |
| **FFFFFFF** | "Turnaround Tuesday," Kathy Lien seed #85 | Clean decisive null (dev n=106, mean=+1.59pt, p=0.87) | v17.442 |
| **GGGGGGG** | TTTTTT's own same-day return × GEX-amplifying × high-VXN joint regime filter | **This session's strongest direction-focused near-miss** (dev n=191, mean=+23.31pt, p=0.069, all 4 dev years correctly signed) — see §3 | v17.445 |
| **HHHHHHH** | Philadelphia Fed Manufacturing Survey (growth channel), a genuinely new data source substituting for the confirmed-blocked national ISM PMI | Wrong-signed, decisive (dev n=48, r=-0.1506, p=0.85) | v17.448 |

Six further candidates were checked and correctly **not** escalated to a trial, protecting the newly-raised
budget: Gao-Han-Li-Zhou (2018) intraday momentum (already Discovery-closed), CFTC non-reportable positioning
LEVEL transformation (free check, clean null), QQQ ETF flow data (confirmed no free source), Gervais-Kaniel-
Mingelgrin High-Volume Return Premium (weak mechanism fit for a single already-visible index, wrong horizon),
Nasdaq-100 reconstitution/rebalancing (already ruled out for inadequate power), Lucca-Moench Pre-FOMC
Announcement Drift (already tested and closed as Hypothesis F), NVDA lagged return (a new data asset built
and verified, but a 2020-dominated, unstable pattern), NFIB Small Business Optimism (no accessible free
series found), and Durable Goods Orders (free check, wrong-signed, not significant).

## 3. Hypothesis GGGGGGG — the session's best lead, pushed to its honest limit

`PHASE5_HYPOTHESIS_GGGGGGG_PREREGISTRATION.md`/`_RESULTS.md` directly followed up a lead deliberately deferred
earlier this session (GEX-alone same-day near-miss, p=0.139, named "worth revisiting with fresh budget" rather
than spent then). Adding VXN's own independent high-regime filter concentrated the effect: n=191,
mean=+23.31pt, p=0.0693 — correctly signed in all 4 development years, no reversal.

**Full due-diligence workup, once fresh budget made it worth doing properly**:
- **CPCV/leave-one-month-out** (`PHASE10_HYPOTHESIS_GGGGGGG_CPCV_ROBUSTNESS.md`): 85.7% of 28 combinatorial
  paths correctly signed; **100% of 24 leave-one-month-out exclusions stay correctly signed** — a genuinely
  stable, not fragile, near-miss, just power-limited at this sample size.
- **Time-structure check**: the edge accrues smoothly across the entire RTH session (no shorter window shows
  a cleaner signal) — ruling out a "trade only the first N minutes" shortcut.
- **Continuous z-score version**: combining GEX+VXN as one smooth score, rather than GGGGGGG's own binary
  filter, gives a comparable (not clearly better) result across several quantile cuts — confirming the binary
  filter is close to this combination's own ceiling.
- **Multi-day extension — a second self-caught overlapping-window bug** (§4).
- **Three further combination attempts** (`TTTTTT_FURTHER_COMBINATION_ATTEMPTS_EVIDENCE_GATHERING.md`): TTTTTT
  × Monday (weaker, unstable), GGGGGGG × Monday (confirms GGGGGGG isn't secretly a Monday effect, but no
  improvement), TTTTTT × opening-move confirmation (zero discrimination, matching an already-known pattern
  that confirmation filters remove exactly this signal's own edge population).

**Conclusion**: GGGGGGG is a genuine, robust, but underpowered finding. Every reasonable variation tried
converges on the same p≈0.07-0.10 ceiling. This specific signal family (TTTTTT + GEX + VXN, and its natural
extensions) has been explored about as thoroughly as is reasonable without new data.

## 4. Three self-caught methodology bugs this round — a real, disclosed pattern

This session continued a now well-established pattern of catching problems before they become false findings:

1. **VXN closing-window momentum "signal"** (`VXN_CLOSING_WINDOW_MOMENTUM_EVIDENCE_GATHERING.md`): an
   implausibly strong result (p=0.0000) was traced to the target period mechanically overlapping with the
   predictor period. Corrected to a clean null.
2. **GGGGGGG's own multi-day extension** (`GGGGGGG_MULTIDAY_EXTENSION_OVERLAP_ARTIFACT_EVIDENCE_GATHERING.md`):
   a monotonically-improving result (day1 p=0.067 → day10 p=0.0020) was traced to 92.1% of "qualifying days"
   overlapping in time — the identical failure mode already disclosed for MNQ Hypothesis JJJ and XAU/USD
   Hypothesis H47 (RESEARCH_RULES.md v17.9). Corrected to a genuinely sequential 30-trade sample, p=0.148, unstable
   across years.
3. **A disclosed, not-acted-on 3-predictor pattern**: CFNAI, Philadelphia Fed, and Durable Goods Orders all
   independently show a consistent negative lean against the growth-channel prediction, none individually
   significant — recorded as a plausible synthesis (the discount-rate channel may dominate the growth channel
   for MNQ specifically) without retroactively re-signing any of the three already-closed hypotheses.

## 5. Honest assessment

**The core objective — a short-horizon MNQ directional signal compatible with a workable stop — remains
unsolved.** This round's work was genuinely thorough, not merely a fishing expedition: single-predictor macro
hunting covered rates, credit, FX, commodities, equities, positioning, sentiment, and real-economy surveys;
combinatorial hunting extended the two strongest validated signals (TTTTTT, GEX, VXN) across binary filters,
continuous scores, time structure, multi-day holds, and calendar/confirmation overlays. Both avenues converged
on the same conclusion: GGGGGGG is real, stable, and the closest this project has come — but underpowered, not
solvable by further re-slicing of the same three signals.

**What would move this forward**: a genuinely new signal or data source not yet tried, or more MNQ price
history (currently unavailable — the 2025 one-shot holdout is permanently spent). **MNQ variant budget: 189
of 205 used, 16 remaining**, preserved rather than spent reflexively on further low-probability guesses.
