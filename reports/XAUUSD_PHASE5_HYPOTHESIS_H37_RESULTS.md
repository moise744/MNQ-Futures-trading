# XAU/USD Phase 5 — Hypothesis H37 Results: Weekly Gap Reversion — CATEGORY B, DSR-Failed

**Result: CATEGORY B** (statistically real, barely — but not cost-net tradable). Executed exactly as
pre-registered in `reports/XAUUSD_PHASE5_HYPOTHESIS_H37_PREREGISTRATION.md`. Script:
`scripts/xauusd_phase5_h37_weekly_gap_reversion.py`.

## CORRECTION, added after the fact — the pre-registration's novelty claim was wrong

H37's own pre-registration stated "no prior XAU/USD trial has tested the weekly reopen gap specifically." **This
is incorrect, caught during the very next hypothesis's background search, not before.** Hypothesis H21
(`XAUUSD_PHASE5_HYPOTHESIS_H21_RESULTS.md`) already tested this exact underlying gap (Phase 2's own verified
Friday-close→Sunday-reopen weekly closure) and found **FALSIFIED**: r=−0.0750, p=0.190, n=573, correlating the
gap return against a **5-trading-day** continuation return (undirected, sign not presupposed).

**The two constructions are genuinely different, not a pure duplicate** — H21 tests a 5-trading-day horizon via
an undirected correlation on daily-resampled data over the full 573-event sample; H37 tests a fixed **24-hour**
horizon via a directionally-gated mean on minute-resolution data, restricted to the 272 events with a genuinely
non-zero gap. Different horizon, different statistical framing, different sample composition — this is not a
rerun of H21 under a new name. But the claim of total novelty was still wrong, and should have been caught
before H37 (and its own follow-up, H38) were run, not after.

**Why this matters for how H37's own result should be read**: a closely-related predecessor test on the *same*
underlying weekly-gap phenomenon already came back null at a longer horizon. That doesn't falsify H37's own
24-hour-specific finding, but it removes any temptation to read H37's already-marginal p=0.047 as a comfortable
significant result — a prior, honestly-null sibling test on the same event raises rather than lowers the bar for
trusting a marginal p-value this close to 0.05. **H37's classification (CATEGORY B, DSR-failed) is unchanged**
by this correction — it was already the least confident finding on this track before this was noticed, and this
context is a reason for more caution about it, not less, going forward. H38's own conditioning follow-up
(built on H37) is unaffected in its own right — it is a null result regardless of how H37 itself should be
weighted.

**Process note, disclosed rather than minimized**: this happened because the "confirmed via review of the
H1–H36 roster" search behind H37's pre-registration was a keyword/topic scan of the config file's own trial-log
summaries, not a full read of every prior report — sufficient to catch obvious duplicates but evidently not
sufficient here, since H21's own summary line in the config's trial log does describe the weekly gap but was
either missed or under-weighted during that scan. Both H37 trial (already logged, not un-spent) and this
correction stand as the honest record, per RESEARCH_RULES.md 0.11's "fix it the same session it's noticed" standard.

## 1. A data nuance worth disclosing before the result

Of 574 detected weekly gaps (matching Phase 2's own audit exactly — 574 Fridays in the 2008–2018 window), only
272 (47%) had a non-zero Sunday-reopen gap with a valid 24-hour forward read. Roughly half of all weekly reopens
show **exactly zero** price change between the last Friday bar and the first Sunday bar — consistent with this
track's own documented thin-liquidity Sunday-reopen behavior (the corpus's own flat-bar-percentage findings,
RESEARCH_RULES.md 0.3): the feed frequently carries the last quote forward with no genuine price discovery until later
Sunday evening or Monday's Asian session begins. This roughly halves the effective sample and is disclosed
plainly rather than treated as a footnote.

## 2. Result

**Gate 1 (primary)**: n=272, mean=+0.5935, CI=[+0.0081, +1.1720], **p=0.0472** — significant, but only just; the
confidence interval's lower bound sits barely above zero. This is a marginal result, not a decisive one, stated
honestly rather than rounded up to "clearly significant."

**Gate 2 (cost-net)**: mean edge (+0.5935) does not clear the mean worst-case round-trip spread cost (2.2150) —
roughly **3.7× short**, a smaller gap than several prior Category B findings on this track (H27 ~10x, H32
~250x), but still a clear failure.

**DSR = 0.0000** (Sharpe +0.119 against an expected-max-under-null of +0.823 across 37 trials) — does not survive
multiple-testing correction, consistent with every other Category B finding on this track.

## 3. Interpretation

**A real, if marginal, directional tendency**: XAU/USD's weekly reopen gap does show a statistically detectable
partial reversion within 24 hours, on the roughly half of weeks where a genuine reopen gap exists at all. This is
mechanism-plausible (thin Sunday-reopen liquidity, corrected once London/NY depth returns) and is, to this
project's knowledge, the first XAU/USD test of the weekly closure specifically — distinct from MNQ's own
separately-tested (and separately null) weekend-gap and overnight-gap-fill candidates, per RESEARCH_RULES.md §1's
non-transfer principle.

**Why this doesn't change the track's overall picture**: the marginal p-value (0.047, barely under the
threshold) combined with cost failure and DSR=0.0000 puts this squarely alongside this track's now-consistent
pattern — real signals exist in XAU/USD's market microstructure, but are small relative to even modest
transaction costs, and don't survive honest multiple-testing correction. The halved effective sample (many weeks
have no genuine gap to test) is also a real power constraint worth flagging for any future revisit.

## 4. Disposition

**CATEGORY B, DSR-failed (RESEARCH_RULES.md 0.17).** Not pursued further this session — a marginal p-value this close to
0.05, combined with clear cost failure, does not justify immediate follow-up variants absent a genuinely new
angle (0.21). Joins H2/H27/H28/H32/H37 as the track's now five-strong cluster of "real but too small" findings.

## 5. Variant budget

Trial logged: `hypothesis_id="XAU_H37_weekly_gap_reversion"`, phase 5. XAU/USD trial count now **37 of 50,
13 remaining.**
