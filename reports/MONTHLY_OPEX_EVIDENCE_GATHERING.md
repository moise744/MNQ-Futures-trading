# Evidence-Gathering: Monthly Options Expiration (3rd Friday) — CORRECTED: the "Real Volatility Effect" Was a Day-of-Week Confound

**CORRECTION, added after this report was first written and already cited elsewhere (Phase 6 OpEx-conditioning
follow-up).** §2 below originally concluded the volatility-compression finding was "real and robust." It was
not options-specific. See §5 for the full correction — read that before trusting anything in §2.

**Not a pre-registered hypothesis test.** A genuinely new candidate (confirmed via grep — only mentioned in
passing before, never tested), distinct from the already-excluded quarterly quadruple-witching candidate and
every other calendar effect tested this session. Includes a real methodological self-correction, caught before
being reported as a finding.

## 1. The claim and construction

Dealers net short options gamma near monthly expiration hedge in the same direction as price, dampening
volatility and pinning price beforehand; once expiration passes, that pressure releases. Tested with only
calendar dates (3rd Friday of each month, publicly computable) — no options data needed.

## 2. Check 1 (volatility/range) — real, and robust

Per-event comparison (3 days before OpEx vs. 5 days after), n=47 independent monthly events: **mean −54.04 pts,
p=0.0004, CI=[−84.79, −25.03]**. This result is identical whether tested with a naive or a carefully-corrected
i.i.d. bootstrap (appropriate here since OpEx events are ~30 days apart, well beyond any tested horizon — no
overlap concern). **A real, statistically robust finding**: MNQ's daily range is measurably wider in the days
before monthly OpEx than in the days after.

## 3. Check 2 (directional post-OpEx drift) — did NOT survive correction; my own first-pass result was an artifact

**First pass reported**: 10-day post-OpEx forward return significant at p=0.01 (mean +132.63 vs. baseline
+57.30). **This was wrong.** The script iterated OpEx dates from a Python `set` (no guaranteed chronological
order) while applying a block-bootstrap with `block_size=10` — a block bootstrap assumes the sequence has
meaningful temporal adjacency to preserve; applying it to an arbitrarily (non-chronologically) ordered list of
already-independent events is methodologically incoherent, and produced an artificially small p-value.

**Corrected** (chronologically sorted, i.i.d. bootstrap — the appropriate choice given the events are
genuinely independent and non-overlapping): **none of 5d/10d/15d/20d clear conventional significance** —
5d p=0.332, 10d p=0.061, 15d p=0.082, 20d p=0.054. All are directionally positive and the 10d/20d figures sit
just above the conventional bar, but none clear it. A trimmed-mean check (dropping the 2 highest and 2 lowest
of 47 observations) does reach significance (p=0.014) — **not reported as a finding**, since selectively
trimming outliers after seeing the data is itself a form of data-dredging, informative only for confirming
that a couple of extreme events are doing most of the work in the untrimmed result, not a legitimate basis for
a significance claim.

## 4. Disposition (original — superseded by §5)

~~Check 1 (volatility compression) is real and worth carrying forward...~~ **This conclusion does not survive
§5's correction. Do not cite §2 as evidence of an options-specific effect — see §5.**

## 5. Correction: the volatility-compression finding is a day-of-week confound, not an OpEx effect

While extending this finding to weekly (every-Friday) options expiration as a genuine replication attempt
(more events, same mechanism, `weekly_opex_volatility_evidence_gathering.py`), the same pre/post range-diff
construction was run centered on **every weekday, not just Friday** — as a control this report's own §2 never
performed. The result was decisive: **every single weekday shows a highly significant effect (p<0.0001), but
the sign flips systematically** — Monday/Tuesday/Wednesday show range *expanding* afterward (+26 to +37 pts),
Thursday/Friday show range *contracting* afterward (−40 to −51 pts). This is a well-documented, purely generic
intra-week volatility cycle (lower early in the week, higher later) — **nothing to do with options expiration
at all.** Since monthly OpEx dates are *always* the 3rd Friday by definition, §2's original test was
unknowingly just re-measuring this same generic Friday effect.

**Directly confirmed**: OpEx Fridays (n=47, mean −54.04 pts) and *ordinary, non-OpEx* Fridays (n=154, mean
−49.70 pts) show statistically indistinguishable compression — the direct difference test gives −4.34 pts,
**p=0.804**, a wide CI comfortably spanning zero. There is **no measurable OpEx-specific component** beyond
the generic Friday pattern. §2's "real, robust finding" was real (the numbers were computed correctly) but
misattributed — a genuine day-of-week regularity, not evidence about options expiration specifically.

**What this means for downstream work**: `PHASE6_HYPOTHESIS_S_OPEX_CONDITIONING.md` tested whether H_S's own
edge differs near vs. away from OpEx and found no significant difference — that check's own null conclusion is
unaffected by this correction (it was testing H_S directly, not relying on the OpEx-mechanism framing), but its
motivating premise (a proximate cause worth checking) should be understood as "H_S doesn't depend on this
generic Friday pattern," not "H_S doesn't depend on options expiration specifically."

**This is the eighth methodology catch this session, and the most consequential — it corrects a result already
reported as solid**, not just a first-pass draft caught before publication (H_R, CS-spread, VIX9D-slope, the
original OpEx-directional check, and 52-week-high were all caught before being reported as real; this one
required going back and correcting an already-standing conclusion). Caught only because a genuine replication
attempt included a control this report's own original version never ran.

## 6. Disposition (actual)

**Closed. No genuine options-expiration effect found, at either monthly or weekly cadence, on either
volatility or direction.** The real, standing finding from this whole investigation is the generic day-of-week
volatility cycle itself (Mon/Tue/Wed range-expansion, Thu/Fri range-compression, p<0.0001, n≈200-207 per
weekday, robust across block sizes 1-30) — not a new trading signal by itself (it's a volatility-regime fact,
not a directional one, and near-certainly a well-known, stale market-microstructure regularity per RESEARCH_RULES.md
§0.7's staleness gate, not independently verified against the broader literature here), but worth recording
accurately rather than leaving the OpEx misattribution standing. No variant-budget cost.
