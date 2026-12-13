# FX Macro Nowcasting Program — Sessions 1-9 Synthesis and Honest Self-Assessment

**RESEARCH_RULES.md Part I §6/§19. Discovery-phase synthesis, not a formal hypothesis, not logged against any variant
budget.** After nine sessions across seven currencies (NZD, AUD, CAD, JPY, GBP, CHF, EUR — the last split
across Germany, France, and Italy), a USD-side audit, and NFCI, a genuinely consistent pattern has emerged
that is worth stating plainly rather than continuing to add one more country reflexively. This document applies
Part I §19's own three standing questions to every candidate this program has produced.

## The three standing questions, applied honestly

**Could we have known this before the market knew it?** — **Yes, robustly, and repeatedly.** This program has
found and directly verified nine genuine primary, mostly free, early-information sources: Germany's ifo index
(published *during* its own reference month), France's INSEE index (same), Italy's ISTAT index (published on
the last day of its own reference month), the UK's Revolut card-spending index (daily, ~4-day lag), Canada's
EIA crude-import series (weekly, ~5-day lag), Switzerland's BAZG trade data (~12-day lag, though only a
current-year snapshot was pulled), Japan's provisional trade release (~18-day lag), and the US's own already-
owned ICSA/NFCI weekly series. Every one of these earliness claims was independently verified by direct
download or a dated primary-source release, not assumed from a summary. **This part of the program has
succeeded decisively.**

**Could we have known it reliably enough to act on?** — **Mostly yes.** Every source above is free, has no
registration barrier (Switzerland's full historical archive is the one deliberately-deferred exception, for
size not access reasons), and has enough history to support a dev/validation split. The main gaps are
data-engineering ones (CHF's full archive, a proper vintage/point-in-time record for France and Italy, a
complete historical release-date calendar for anything but JPY) — solvable, not fundamental blockers.

**Did it actually produce a measurable price advantage after realistic costs?** — **No. Consistently no,
across every single test run so far.** This is the honest, load-bearing finding of this synthesis:

| Candidate | Test | Result |
|---|---|---|
| JPY provisional release | 2-day reaction magnitude, 3 subsets | Correctly-leaning, none significant (p=0.23-0.40) |
| Germany ifo release | 2-day reaction magnitude, 26 dates | Wrong-signed, null (p=0.144, weakened from an earlier p=0.058 near-miss once the sample was corrected/expanded) |
| France INSEE release | 2-day reaction magnitude, 17 dates | Essentially zero difference (p=0.856) |
| USD ICSA → NFP → price | Nowcast relationship is real (r=-0.68, p=0.0000) | Honestly disclosed as very likely already priced — not tested against price directly, but flagged as improbable to be novel |
| CAD EIA weekly imports | Forward-return correlation, 3 horizons × 2 blocks | All 6 null (p≥0.11) |
| GBP Revolut spending | Forward-return correlation, 3 horizons × 2 blocks | 5 of 6 wrong-signed, none significant |
| NFCI (USD financial conditions) | Forward-return correlation vs. USD/JPY | Dev-block pass reverses sign entirely on validation |

**Zero of seven directly-tested candidates show a surviving, correctly-signed, statistically significant
result.** This is not a failure of the research program — Part I §8 names this exact outcome shape ("the
economy may be predictable but already priced") as a fully valid, reportable finding in its own right, and
finding it this consistently, across genuinely independent countries and mechanisms, is itself informative.

## A more important, structural observation: every test so far shares the same blind spot

**Every single formal-adjacent test this program has run has been a standalone, single-country,
single-currency-pair construction** — does country X's own data move pair X/USD. This is worth naming
explicitly, because **Part I §6 and §18 both explicitly warn against exactly this framing**: "FX is relative,"
"good economy, therefore buy the currency" is never used as a standing rule, and the program's own central,
headline hypothesis is that **relative strength** — is Germany's economy improving faster than, say, Japan's,
independent of either country's own absolute price reaction — is where the real signal should live, not in any
single country's own isolated correlation with its own currency pair. **This program has not yet tested that
core idea even once.** Every null documented above is a null on the wrong-shaped question, by this program's
own stated theory of the case.

## What this argues for next, not as an assumption but as the obvious untested hypothesis

1. **A genuine relative-strength construction**: instead of "does Germany's ifo index predict EUR/USD," ask
   "does the *difference* between Germany's own business-climate trend and a comparison country's own trend
   predict the relevant cross" (e.g. Germany vs. Japan → EUR/JPY, or a broader relative ranking across the
   sources already verified). This has never been tried and is the single most direct test of this program's
   own central thesis.
2. **Direction, not just magnitude.** Every reaction test above tested whether |2-day reaction| is *elevated*
   on release days — a symmetric, direction-blind construction. It has never asked whether the release's own
   *signed surprise* (beat vs. miss relative to what was already known) predicts the *signed* subsequent
   return. This is a materially different, more demanding, but more directly relevant question (Part I §5.5's
   own "consensus/surprise problem") — not yet attempted anywhere in this program.
3. **A genuinely combined signal** (Part I §11.1): three EUR-area countries all show the same earliness
   property; none show a standalone reaction. Whether their *combination* (defined and frozen before testing,
   per the anti-data-mining discipline) shows anything a single country's own signal doesn't is untested.

## Honest bottom line

Nine sessions of disciplined Discovery work have produced a strong, multiply-verified answer to "can we
observe economies earlier" (yes) and a strong, consistent answer to "does that alone move price in a
detectable, tradable way" (no, not in the specific standalone/magnitude constructions tested so far). Neither
of those closes the program — Part I's own central hypothesis (relative strength, tested properly, with
direction rather than magnitude) has genuinely not yet been tried. That is the honest, load-bearing gap this
synthesis identifies, and the natural next phase of work.
