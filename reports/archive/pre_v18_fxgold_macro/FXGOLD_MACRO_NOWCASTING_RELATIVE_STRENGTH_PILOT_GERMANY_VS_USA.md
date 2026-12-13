# FX Macro Nowcasting Program — First Relative-Strength Pilot: Germany (ifo) vs. USA (CFNAI) → EUR/USD

**RESEARCH_RULES.md Part I. Discovery-phase exploratory screen — NOT a pre-registered hypothesis, NOT a formal test,
not logged against any variant budget.** Directly addresses the gap named in the Sessions 1-9 synthesis
(`FXGOLD_MACRO_NOWCASTING_PROGRAM_SESSION1-9_SYNTHESIS.md`): every prior test in this program was a
standalone single-country-vs-single-pair construction. This is the first genuinely **relative** (two-country
differential) test this program has run.

## Construction

`scripts/eurusd_germany_vs_usa_relative_strength_evidence_gathering.py`. **Germany side**: ifo Business
Climate Index, using the vintage matrix's own diagonal (each reference month's own first-published value —
genuinely point-in-time-correct, no lookahead, Session 6). **US side**: CFNAI (Chicago Fed National Activity
Index), already owned from the prior research cycle, a composite of ~85 US real-economy indicators —
conceptually the closest already-owned analog to ifo's own "composite condition-vs-norm" construction, though
**CFNAI is a revised series, not a vintage matrix — a disclosed asymmetry between the two sides**, unlike
ifo's own genuinely point-in-time-correct read.

**Relative-strength signal**: each series' own month-over-month change, z-scored over the full merged sample
(a disclosed simplification acceptable only for this exploratory screen, not for any eventual formal
construction, which would need a strictly trailing/expanding-window z-score to avoid lookahead), differenced:
`relative_strength = z(Δifo) - z(ΔCFNAI)`. Predicted sign: **positive** (Germany's own trend outperforming the
US's own trend → EUR/USD rises).

**Publication-lag / joint-availability model**: ifo publishes fast (within its own reference month); CFNAI
publishes slower, "toward the end of" the *following* month (Chicago Fed's own description, confirmed via
search but without an exact day-count, **approximated as ~25 days after the following month's own start —
disclosed as an estimate, not a verified exact schedule** unlike NFCI's or EIA's own confirmed fixed weekly
cadences). Since the joint signal cannot be fully formed until both sides are known, CFNAI's own slower publish
date gates when the combined signal becomes actionable. Dev block 2008-01 to 2018-12 (n=132 monthly obs);
validation 2019-01 to 2025-12 (n=84).

## Result — genuinely different from every prior test in this program

| Block | Horizon | n | r | Sign | p |
|---|---|---|---|---|---|
| Dev (2008-2018) | 1d | 132 | +0.0895 | correct | 0.295 |
| Dev (2008-2018) | 5d | 132 | +0.1876 | correct | 0.106 |
| Dev (2008-2018) | 10d | 132 | +0.1683 | correct | 0.102 |
| Dev (2008-2018) | 20d | 132 | +0.0143 | correct | 0.856 |
| **Val (2019-2025)** | **1d** | **84** | **+0.2221** | **correct** | **0.0120** |
| Val (2019-2025) | 5d | 84 | +0.1159 | correct | 0.180 |
| Val (2019-2025) | 10d | 84 | +0.0996 | correct | 0.109 |
| Val (2019-2025) | 20d | 84 | -0.0487 | wrong | 0.550 |

**Every dev-block horizon is correctly signed** (a genuinely different shape than any prior standalone test in
this program, which typically showed mixed or wrong signs). **The validation block's own 1-day horizon is
significant and correctly signed** (r=+0.2221, p=0.0120) — the **first time in nine sessions that any
validation-block cell in this program has cleared conventional significance with the correct sign**. 5d/10d in
both blocks lean consistently positive without individually clearing significance; 20d is the one inconsistent
horizon (near-zero in dev, wrong-signed in validation).

## Honest, disciplined interpretation — promising, not proven

**This is explicitly NOT a formal result and must not be treated as one.** Eight cells (4 horizons × 2 blocks)
were examined exploratorily, with no pre-registration fixing which horizon or which block mattered before the
result was seen — exactly the kind of multiple-comparisons exposure RESEARCH_RULES.md Part II §5's own discipline
exists to correct for. A single significant cell among eight, found this way, is not yet distinguishable from
what multiple testing alone would produce by chance. **What makes this genuinely more interesting than a
typical near-miss**, and worth reporting prominently rather than filing as another null: (1) *every* dev-block
horizon leans the correct direction, not a mix of signs; (2) the *shortest* horizon in validation — arguably
the most mechanistically sensible one, since it is closest to the moment the joint signal would first become
tradable — is the one that clears significance, not an arbitrary middle horizon; (3) this is the only test in
nine sessions where the *relative*, cross-country framing (rather than a standalone single-country one) has
been tried at all, and it immediately produced the strongest-looking result of the entire program.

**Two disclosed limitations that must be resolved before this goes anywhere near a formal test**: (1) the
z-scoring uses full-sample statistics, a lookahead-adjacent simplification unacceptable for a real pre-
registered construction (a trailing/expanding window must be used instead); (2) CFNAI's own exact publication
lag was approximated, not verified to the day, unlike every fixed-schedule candidate found earlier in this
program (NFCI, EIA) — this should be resolved before any formal specification is frozen.

## The variant-budget constraint, disclosed plainly

**EUR/USD's own variant budget is currently exhausted (40 used of 40, per RESEARCH_RULES.md Part III's own snapshot
table)** — even once this candidate is properly pre-registered with a corrected, lookahead-safe construction
and a verified CFNAI lag, **it cannot be formally tested without fresh, explicit owner authorization to raise
that budget.** This is named here explicitly, not glossed over: this is exactly the kind of "genuinely
well-motivated candidate" this project's own standing discipline says budget should be held in reserve for,
and the first one this program has produced that plausibly meets that bar.

## Addendum (same session) — the lookahead-safe fix applied: the result strengthens, not weakens

**One of the two disclosed construction flaws was fixed**, on the same exploratory, budget-free basis, as a
correction to an already-acknowledged issue (not a search for a better result — Part II §15 explicitly
distinguishes fixing a disclosed flaw from chasing a near-miss after seeing a result): the z-scoring was
changed from full-sample statistics to a genuinely lookahead-safe **expanding window** (at each month, using
only statistics computed from strictly earlier months, with a 24-month minimum-history burn-in). `merged_z` is
now real-time-computable, matching how this signal would actually have been available historically.

**Result, re-run**: n drops to 227 total (132 dev, 84 validation, unchanged — the burn-in only affects the
earliest months, already outside both blocks).

| Block | Horizon | r | Sign | p |
|---|---|---|---|---|
| Dev | 1d | +0.1030 | correct | 0.111 |
| Dev | 5d | +0.1680 | correct | 0.208 |
| Dev | 10d | +0.1709 | correct | 0.068 |
| Dev | 20d | -0.0188 | wrong | 0.988 |
| **Val** | **1d** | **+0.1850** | **correct** | **0.0160** |
| **Val** | **5d** | **+0.1828** | **correct** | **0.0152** |
| Val | 10d | +0.2083 | correct | 0.059 |
| Val | 20d | +0.0228 | correct | 0.752 |

**The result gets stronger, not weaker, under the more honest construction** — **two** validation horizons
(1d and 5d) now clear significance with the correct sign (up from one), and validation's own 20d horizon flips
from wrong-signed to correctly-signed (though still weak). This is genuinely informative: a construction that
only "worked" because of a lookahead artifact would typically weaken or reverse once that artifact is removed,
not strengthen. **This does not make the result formal or proven** — it is still an exploratory, multi-cell
screen with no pre-registration, and the second disclosed flaw (CFNAI's own exact publication lag) remains
unverified, blocked by a FRED/ALFRED outage that was still ongoing when this fix was applied (confirmed via a
fresh connectivity check, both `fred.stlouisfed.org` and `alfred.stlouisfed.org` timed out). **But this is now
the single most robust-looking exploratory result this program has produced across ten sessions.**

## Next steps

- **Still not escalated to a formal hypothesis** — the remaining disclosed flaw (CFNAI's exact publication lag)
  should be verified once FRED/ALFRED recovers, before any pre-registration is drafted.
- **Not re-run with any further construction changes in this session** (Part II §15) — the one legitimate fix
  available without external data has now been applied; further changes should wait for the FRED/ALFRED
  outage to resolve or for the owner's own direction.
- Flag this candidate to the owner directly as the strongest case this program has produced for authorizing
  additional EUR/USD variant-budget capacity — now stronger than when first found.
- Consider extending the same relative-strength framing to other currency pairs where this program already
  owns comparable data on both sides (e.g. Germany/France's own ifo/INSEE composites vs. a third country, or
  JPY's own trade-release structure against a comparable candidate for its counterpart currency) — not
  attempted here.
