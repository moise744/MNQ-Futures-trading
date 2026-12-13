# MNQ — Phase 5 — Hypothesis TTTT Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED. A clean, mathematically-explicable result: splitting the position dilutes
rather than combines the strengths of its own two component exit rules.

---

## 1. Construction (unchanged from pre-registration)

XXX's own frozen Bollinger-touch reversion signal, reused byte-for-byte, split into two equal units at entry:
Unit 1 exits at a fixed take-profit at the band's own rolling midpoint if reached; Unit 2 holds with the
original, unmoved 1.5×ATR(20) stop for the full 10-minute hold, independent of the midpoint event. Full frozen
pre-registration: `reports/PHASE5_HYPOTHESIS_TTTT_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **n = 14,149 qualifying sequential trades** — identical sample throughout this signal family.
- **Gate 1 (dev, statistical)**: mean = **+0.3372** points, **p = 0.0320** — correctly signed and significant
  (though the weakest significance of any Gate-1-passing trial in this signal's own history). **PASS.**
- **Gate 2 (dev, materiality)**: mean (+0.3372) falls well short of the 0.5-point floor. **FAIL.**
- **Unit 1 own mean return: +0.1817** — **exactly matching KKKK's own hard-midpoint-exit result.**
- **Unit 2 own mean return: +0.4928** — **exactly matching XXX's own original no-trail result.**

**This is not a coincidence — it is the construction working exactly as specified**: Unit 1's own exit rule is
identical to KKKK's own construction; Unit 2's own exit rule is identical to XXX's own construction. The
blended trade return is, by definition, a 50/50 average of these two already-known results: 0.5×(0.1817) +
0.5×(0.4928) = 0.3372, matching the observed mean exactly.

## 3. Decision and interpretation

**NOT SUPPORTED, and a genuinely clean, mathematically-explicable outcome, not merely another null.** Since
this family's own prior results already established XXX (+0.493pt) as *stronger* than KKKK (+0.1817pt),
**any 50/50 blend of the two must fall strictly between them — necessarily worse than XXX/LLLL's own already-
best single-position result, never better.** Splitting the position doesn't combine the *strengths* of each
exit rule — it averages a stronger rule with a weaker one, diluting rather than improving on the better half.

**A useful, disclosed lesson for any future execution-design work on this signal**: partial scale-out
constructions built from two exit rules of *unequal* known quality will underperform simply running the full
position under the *better* of the two rules alone (here, XXX/LLLL's own approach). A partial scale-out is
only a promising direction if *both* component legs are independently competitive — which was not tested here
and would require a genuinely different Unit 1 exit rule (not the already-known-weaker KKKK construction) to
be a fair, well-motivated test.

**This does not reopen or diminish LLLL's own frozen near-miss disposition** — LLLL (a single moved stop, not
a split position) remains this family's own strongest, closest result, entirely unaffected by this trial.

**MNQ variant budget: 123 of 135 used, 12 remaining.**
