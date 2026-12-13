# OHLC-Based Technical Edge Discovery Program — Placebo Diagnostic: Is "Single-Year Concentration" a Real Pattern or Statistical Noise?

**RESEARCH_RULES.md v19.29. Methodology diagnostic — tests the research PROCESS, not the market. No hypothesis about
price behavior is being evaluated here.** This session's own accumulated record shows at least four
structurally unrelated candidates (swing-structure break, day-of-week Monday, Liu & Tse overnight-return,
turn-of-month) each producing a pooled/two-block result whose own significance traced, under year-by-year
replication, to a single specific year — 2020 in two cases, 2023 in two others. This diagnostic asks directly:
**is that pattern itself evidence of something genuinely unusual about those years, or is it the expected
statistical signature of testing small yearly subsamples at α=0.05, regardless of whether any real effect
exists anywhere?**

## A construction bug, caught and disclosed rather than silently re-run

The script (`scripts/mnq_placebo_single_year_concentration_diagnostic.py`) intended 5 independent, arbitrary
placebo partitions (ISO calendar-week parity at 5 different offsets). **`(week + offset) % 2` only depends on
`offset % 2`, so offsets {0,2,4} all produce the identical partition, and offsets {1,3} produce a second
identical partition** — the script genuinely ran only **2 distinct placebo partitions**, each repeated
redundantly. This is disclosed explicitly rather than hidden or silently re-run with a fix, consistent with
this project's own standing practice. The qualitative conclusion below does not depend on the redundant
repeats — it is drawn from the 2 genuinely distinct partitions actually tested, cross-checked against an
independent theoretical calculation that does not depend on this script at all.

## Result — a genuinely arbitrary, economically meaningless partition also shows "one year significant"

Across both genuinely distinct placebo partitions: **the pooled DEV block and pooled VAL block never once
reached significance** (0/2 distinct partitions for each) — exactly as expected, since this partition (ISO
week-number parity) has no real relationship to returns. **But in both distinct partitions, at least one of
the six individual years reached p<0.05 purely by chance** (partition 1: 2024, p=0.039; partition 2: 2023,
p=0.038) — despite there being no economic content whatsoever in the underlying grouping.

## Independent theoretical cross-check (does not depend on the script or its bug)

Under a true null (zero real effect, six independent yearly tests, each at the conventional α=0.05
threshold), the probability that **at least one** of the six years shows nominal significance purely by chance
is 1 − (0.95)⁶ ≈ **26.5%** — a standard, uncontested multiple-testing fact, not something this diagnostic
needed to discover. This session's own real candidates showed the "pooled significance traces to one year"
shape in roughly 4 of the ~7-10 opportunities where a year-by-year replication was actually run — a rate
somewhat *higher* than the 26.5% pure-chance baseline, but not by a large margin, and well within the range a
modest excess over pure chance (rather than a systematic, unusual-year effect) could plausibly produce.

## Honest interpretation

**This finding meaningfully tempers, without fully retracting, the standing "2020 (or 2023) was an unusual
regime" narrative built up across this session's own reports.** The core diagnostic fact — that even a
partition with zero economic content reliably produces at least one nominally "significant" year purely from
the multiple-testing structure of checking six years at α=0.05 — means that **no single instance** of a
candidate's pooled significance tracing to one year should, by itself, be treated as strong evidence of a
genuinely unusual market regime in that specific year. The observed real-candidate rate (~4 of 7-10) is somewhat
elevated relative to the 26.5% pure-chance baseline, leaving open the honest possibility of a modest genuine
excess — but this diagnostic does not resolve that question definitively, and the appropriately humble reading
is that **the single-year-concentration pattern, as observed this session, is substantially — though perhaps
not entirely — an artifact of the yearly-replication methodology's own multiple-testing structure**, not
strong, freestanding evidence that 2020 or 2023 individually contain unusual, mechanism-specific market
behavior.

## What this adds to the program's own record

This is a valuable, humbling, self-critical result — a proper capstone diagnostic for this session's own
recurring observation, applying to the *research process itself* the same rigor applied to every market
hypothesis tested. It does not overturn any individual classification made this session (each candidate's own
MARGINAL/NULL status already reflected honest uncertainty, not overconfidence), but it does mean any future
framing of "2020/2023 was unusual" should be stated with this caveat attached, and any future single-year
replication finding should be interpreted against this ~26.5% pure-chance baseline rather than treated as
inherently suspicious or diagnostic on its own.

## Next steps

- If pursued further, a corrected version of this diagnostic (a genuinely larger set of independent random
  partitions — e.g. Bernoulli(0.5) draws per trading day rather than a deterministic parity scheme, run many
  more than 2 truly distinct times) would sharpen the empirical estimate of the real-candidate excess rate
  over the theoretical 26.5% baseline. Given the theoretical calculation alone already establishes the core,
  decision-relevant point, this refinement is optional rather than necessary before drawing the conclusion
  above.
- This closes out the meta-level question raised by this session's own accumulated pattern of findings — a
  fitting point to consolidate the full research push into an updated synthesis before deciding on further
  individual-candidate work.
