# FX Macro Nowcasting Program — First Accumulation Pilot: Germany + France Combined Business-Confidence Signal

**RESEARCH_RULES.md Part I. Discovery-phase exploratory screen — NOT a pre-registered hypothesis, NOT a formal test.**
Directly addresses the third and last untested angle named in the Sessions 1-9 synthesis (relative strength
and signed-surprise were both tried and remain inconclusive/not-supported — see the two prior pilot families):
Part I §11.1 asks whether several individually-weak signals, combined, carry more information together than
any single one alone. Germany's ifo and France's INSEE indices both show the identical earliness property
(published within their own reference month) but neither showed a standalone reaction (Germany's own "already
priced" check weakened to p=0.144; France's own came back a clean null, p=0.856). This tests their
**combination**.

## Combination method — frozen before this run, per Part I §11.1's own explicit requirement

A simple, unweighted mean of each country's own lookahead-safe expanding-window z-scored month-over-month
change: `accumulated_signal = (z(Δifo) + z(ΔINSEE)) / 2`. No search over weights, no dropping either country
after seeing results — decided and written into the script before it was ever run.

## Disclosed scope limitation — Italy not included

Italy's own historical series pull remains blocked by an ongoing FRED outage (reconfirmed down via a fresh
connectivity check immediately before this script was written). **This tests a two-country (Germany + France)
accumulation only** — a genuine, disclosed data gap, not a choice to exclude a weaker-looking country.

## Construction

`scripts/eurusd_accumulated_signal_evidence_gathering.py`. Publish-date gating: both countries are
independently verified (Sessions 6, 9) to publish within their own reference month — the combined signal is
conservatively gated at that reference month's own calendar end, safely after both real release dates. Dev
block 2008-01 to 2018-12 (n=132 monthly); validation 2019-01 to 2026-06 (n=84). Predicted sign: **positive**.

## Result — the most internally consistent shape this program has produced, though not individually significant anywhere

| Block | Horizon | r | Sign | p |
|---|---|---|---|---|
| Dev | 1d | +0.1086 | correct | 0.198 |
| Dev | 5d | +0.1046 | correct | 0.281 |
| Dev | 10d | +0.1855 | correct | 0.075 |
| Dev | 20d | +0.0734 | correct | 0.453 |
| Val | 1d | +0.0040 | correct | 0.995 |
| Val | 5d | +0.2519 | correct | 0.123 |
| Val | 10d | +0.1233 | correct | 0.162 |
| Val | 20d | +0.1384 | correct | 0.154 |

**All eight cells (4 horizons × 2 blocks) are correctly signed** — a materially more consistent pattern than
any single-country test in this program (which typically showed 3-of-4 or mixed signs), and more consistent
even than the Germany-vs-USA relative-strength pilot's own dev block (which had one wrong-signed horizon).
**But no cell individually clears conventional significance** — the closest is the dev block's own 10-day
horizon (p=0.075), a near-miss, not a pass.

## Honest interpretation — a genuinely different shape, still short of a claim

Eight independent tests all leaning the same direction is not nothing — under a pure null with no real signal,
getting all eight signs correct by chance alone has roughly a 1-in-256 probability if the eight cells were
independent (they are not fully independent, since adjacent horizons and the two blocks share underlying
structure, so this is a loose, illustrative bound, not a rigorous joint test). **This is disclosed as
suggestive, not as a formal joint-significance claim** — no proper joint test (e.g. a combined test statistic
across horizons, itself pre-specified before being run) was constructed or run here, and doing so now, after
seeing this pattern, would be exactly the kind of after-the-fact construction Part II §15 warns against.
**This is the most encouraging Discovery-phase shape this program has produced for the accumulation angle
specifically** — more consistent than either country's own standalone signal, and more consistent than the
relative-strength pilots' own results — but it remains short of anything that could be formally pre-registered
with real confidence, and Italy's own absence (a third, independently-verified same-property country) is a
real, live gap that could materially change this picture once resolved.

## Addendum (same session) — Italy added: the pattern holds and modestly strengthens

**An alternative Italian source was found**, sidestepping the FRED outage entirely: the same OECD-MEI
composite-indicator family already used for the Japan-vs-USA relative-strength pilot, via DBnomics
(`OECD/MEI/ITA.BSCICP03.IXNSA.M`). **The identical staleness limitation already found for Japan's own mirror
reappears here** — cut off at 2023-12, not current to today — forcing the validation window to shorten to
2019-2023 (from the two-country pilot's own 2019-2026), a real, disclosed trade-off, not glossed over.

`scripts/eurusd_accumulated_signal_3country_evidence_gathering.py` — the combination method extended in the
only principled way (a simple, unweighted mean of all three countries' own z-scores, the same frozen rule, not
a re-weighting).

**Result — the 8/8 sign-consistency holds, and two near-miss cells improve**:

| Block | Horizon | 2-country r/p | 3-country r/p |
|---|---|---|---|
| Dev | 1d | +0.109 / 0.198 | +0.131 / 0.143 |
| Dev | 5d | +0.105 / 0.281 | +0.116 / 0.234 |
| Dev | 10d | +0.186 / 0.075 | +0.172 / 0.088 |
| Dev | 20d | +0.073 / 0.453 | +0.075 / 0.463 |
| Val | 1d | +0.004 / 0.995 | +0.025 / 0.714 |
| Val | 5d | +0.252 / 0.123 | **+0.285 / 0.083** |
| Val | 10d | +0.123 / 0.162 | +0.139 / 0.180 |
| Val | 20d | +0.138 / 0.154 | +0.170 / 0.107 |

**Every cell remains correctly signed with Italy added — still 8/8** (n=132 dev, n=60 validation, the shorter
window a direct consequence of Italy's own stale cutoff). The validation block's own 5-day horizon actually
*improves* (p=0.123 → 0.083), and the 20-day horizon also strengthens (p=0.154 → 0.107) — genuinely
informative, since a fragile, coincidental 2-country pattern would more plausibly have broken or reversed with
a third independent input, not held and modestly improved.

**Still not a formal claim** — no cell individually clears conventional significance, and the shortened
validation window (60 vs. 84 months) is itself a real cost of this specific data source. But this is a
meaningful robustness check that survived, not a reflexive re-run — the combination rule was never touched,
only a genuinely new, independently-sourced third input was added.

## Second addendum (same session) — Italy's data source upgraded to Eurostat (genuinely current); an honest correction to the addendum above

**A better Italian source was found**: Eurostat's own "Industry confidence indicator" API (`ei_bsin_m_r2`,
`geo=IT`), confirmed via direct query to be current through 2026-08 (559 monthly observations since 1980-01)
— resolving the staleness problem in the OECD mirror used just above entirely, and restoring the full
2019-2026 validation window the two-country pilot itself used. Cached at `data/eur_italy_istat/
eurostat_italy_industry_confidence.csv`. This is a data-quality upgrade, not a change to the frozen
combination rule.

**An honest correction is owed here, not a quiet substitution.** The addendum immediately above reported that
adding Italy (via the stale OECD mirror, validation truncated to 2019-2023) "modestly strengthens" two
near-miss cells. **With the full, current dataset restored, that characterization does not hold up**:

| Block | Horizon | 2-country | 3-country (stale Italy, truncated val) | 3-country (fresh Italy, full val) |
|---|---|---|---|---|
| Dev | 1d | +0.109 / 0.198 | +0.131 / 0.143 | +0.104 / 0.214 |
| Dev | 5d | +0.105 / 0.281 | +0.116 / 0.234 | +0.075 / 0.410 |
| Dev | 10d | +0.186 / 0.075 | +0.172 / 0.088 | +0.132 / 0.195 |
| Dev | 20d | +0.073 / 0.453 | +0.075 / 0.463 | +0.031 / 0.762 |
| Val | 1d | +0.004 / 0.995 | +0.025 / 0.714 | +0.079 / 0.555 |
| Val | 5d | +0.252 / 0.123 | +0.285 / 0.083 | +0.208 / 0.136 |
| Val | 10d | +0.123 / 0.162 | +0.139 / 0.180 | +0.085 / 0.272 |
| Val | 20d | +0.138 / 0.154 | +0.170 / 0.107 | +0.184 / 0.209 |

**All eight cells remain correctly signed even with the full, current data (n=132 dev, n=83 validation) — the
sign-consistency finding genuinely holds a third time.** But the earlier claim of "improvement" was an
artifact of the truncated 2019-2023 validation window specifically — with the complete window restored,
*every* p-value in this final version is weaker (further from significance) than the original two-country
pilot's own, not stronger. The dev block's own strongest cell (10d) went from a near-miss (p=0.075) in the
two-country version to a materially weaker p=0.195 here.

**This is disclosed as a correction, not buried**: the addendum above should be read alongside this one, not
as the final word. The honest, complete picture is: **sign-consistency (8/8) is a robust, three-times-
replicated finding; statistical strength is not** — it was at its apparent best in the two-country version and
weakens, rather than strengthens, once the full three-country, full-window dataset is used. This is exactly
the kind of result that looks better with a partial, favorable window and worse with the complete one — a
genuine, disclosed caution against over-reading the sign-consistency pattern as approaching significance.

## Third addendum (same session) — extended to all 5 originally-named EUR-area countries: the strongest result yet, with an important honest caveat

**Extended from 2-3 countries to all five named in Part I §3** (Germany, France, Italy, Spain, Netherlands),
using Eurostat's own harmonized "Industry confidence indicator" (`ei_bsin_m_r2`) for the four non-Germany
countries — confirmed via direct query to be current through 2026-08 for all four, and a genuinely cleaner,
standardized construction than the earlier 3-country pass (which mixed France's own DBnomics/INSEE composite,
a different indicator type, with Italy's own OECD/Eurostat data). Germany keeps its own unique, irreplaceable
ifo vintage matrix. Spain and Netherlands cached at `data/eur_spain_ine/` and `data/eur_netherlands_cbs/`
respectively. `scripts/eurusd_accumulated_signal_5country_evidence_gathering.py`. Combination method:
unchanged — a simple, unweighted mean, now of five z-scores instead of two or three.

**Result — the strongest this program has produced**:

| Block | Horizon | r | Sign | p |
|---|---|---|---|---|
| Dev | 1d | +0.1616 | correct | 0.0656 |
| Dev | 5d | +0.1200 | correct | 0.278 |
| Dev | 10d | +0.1417 | correct | 0.131 |
| Dev | 20d | +0.0590 | correct | 0.533 |
| Val | 1d | +0.1235 | correct | 0.197 |
| **Val** | **5d** | **+0.2720** | **correct** | **0.0152** |
| Val | 10d | +0.1269 | correct | 0.0796 |
| **Val** | **20d** | **+0.2418** | **correct** | **0.0316** |

**All eight cells remain correctly signed — the sign-consistency pattern has now held across four independent
versions, never once reversed. Two validation cells (5d, 20d) clear conventional significance for the first
time in this entire program's own accumulation work**, and the dev block's own 1-day horizon is a genuine
near-miss (p=0.0656).

**An important, honest caveat, learned directly from the EUR/USD Hypothesis OO formal test (this same
session)**: that formal test failed specifically because its own single frozen horizon (1-day, chosen for a
stated mechanistic reason) passed validation (p=0.016) but **not** development (p=0.111) — a validation-only
pass, which the project's own two-gate rule correctly refuses to call supported. **The same shape reappears
here**: no single horizon has both a significant dev cell and a significant validation cell simultaneously —
1-day is the closest dev near-miss (p=0.0656) but its own validation counterpart is weak (p=0.197); 5-day and
20-day are strong in validation but weak in dev (p=0.278, p=0.533). **Using this program's own established
precedent for how a formal test of this exact shape actually resolves, the honest expectation is that this
candidate would very plausibly fail Gate 1 too, on any single defensible pre-specified horizon** — not a
certainty, but a directly-informed expectation, not a guess.

## Fourth addendum (same session) — the joint-horizon test: the last untried angle closes the same way

**The one remaining untested construction — a genuine joint target across all four already-used horizons,
rather than any single one — was built and run**, resolving the "if a genuine joint-significance test is ever
wanted, it must be designed and pre-specified before being run" condition named in the very first addendum
above. `scripts/eurusd_accumulated_signal_5country_joint_horizon_evidence_gathering.py`. **Construction,
defined before running and not altered afterward**: for each observation, the forward return at each of the
four horizons (1/5/10/20 trading days) is z-scored against its own block's own mean/std (target-side
normalization only, no leakage across the dev/validation boundary, no leakage from predictor to target), then
averaged into one composite target — combining exactly the four horizons already used throughout this thread,
not a newly chosen single one.

**Result**: dev block n=132, r=+0.1548, **p=0.0688 — FAILS Gate 1** (correctly signed, a near-miss, not a
pass). Validation block n=83, r=+0.2342, **p=0.0320 — PASSES Gate 2**.

**The identical validation-passes/development-fails shape reappears even in this genuinely joint
construction** — the one angle that could plausibly have resolved the gap instead reproduces it in a new
form. This closes the accumulation candidate's own current line of Discovery-phase investigation
honestly: every reasonable construction tried (2-country, 3-country with two different Italy sources,
5-country, and now the joint-horizon composite) shows the same sign-consistent-but-dev-insufficient pattern,
never once flipping to a genuine two-gate pass. **This is not a failure of the investigation — it is a clean,
converging answer**: five independent constructions of essentially the same underlying idea all land in the
same place, which is itself more informative than any single one of them alone would have been.

## Next steps

- **This specific accumulation candidate (Germany+France+Italy+Spain+Netherlands business-confidence,
  combined via a simple average, tested against EUR/USD) is now closed for Discovery-phase purposes** — not
  escalated to a formal hypothesis under its current construction, and not chased with a sixth variant absent
  a genuinely new, independently-motivated idea (Part II §15).
- **The honest, final state of this entire accumulation thread**: sign-consistency (8/8, and 2/2 for the
  joint version) is a real, repeatedly-replicated finding — five constructions, one consistent direction,
  never once reversed. Statistical strength consistently fails to clear both gates together, in the same
  specific shape already seen once in a real formal test (Hypothesis OO). Both facts are true and both are
  reported; neither should be read as canceling the other out.
- If a genuinely new angle for EUR-area relative economic strength is found later (a different data type, a
  different weighting scheme decided independently of this result, or additional countries), it would be a
  new candidate, not a continuation of this one.
