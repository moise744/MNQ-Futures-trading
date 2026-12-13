# FX Macro Nowcasting Program — Second Relative-Strength Pilot: Japan vs. USA → USD/JPY

**RESEARCH_RULES.md Part I. Discovery-phase exploratory screen — NOT a pre-registered hypothesis, NOT a formal test,
not logged against any variant budget.** Tests whether the Germany-vs-USA relative-strength result
(`FXGOLD_MACRO_NOWCASTING_RELATIVE_STRENGTH_PILOT_GERMANY_VS_USA.md`) generalizes to a second currency pair,
using the same construction. Chosen specifically because **USD/JPY is the one pair on this track with any
variant budget still remaining** (2 of 50, held in reserve for "a genuinely well-motivated candidate," per the
owner's own standing instruction) — this screen spends none of that reserve; it only informs whether the
relative-strength framing looks promising enough here to be worth it, a decision left to the owner.

## A real, disclosed data-quality limitation on the Japan side

**No bulk CSV/Excel time series was found for Japan's own primary business-sentiment source** — the Cabinet
Office's Economy Watchers Survey (a genuine, fast, ~8-day-lag primary release, confirmed via search) publishes
only individual monthly PDF reports, no bulk download, confirmed via a direct fetch of its own archive page.
**Substituted with OECD's own harmonized business-confidence composite for Japan**
(`OECD/MEI/JPN.BSCICP03.IXNSA.M`, via DBnomics — the same aggregator used successfully for France) — real data,
but **genuinely stale, with its last observation at 2023-12**, not current to today. This forces a materially
older, shorter validation window (through 2023 instead of 2025/2026) than the EUR/USD pilot's own — disclosed
honestly, not glossed over, and a real reason this result is *less* trustworthy on its own terms than the
EUR/USD pilot.

## Construction

`scripts/usdjpy_japan_vs_usa_relative_strength_evidence_gathering.py`. Identical methodology to the EUR/USD
pilot: Japan's own OECD-composite month-over-month change, lookahead-safe expanding-window z-scored (24-month
burn-in), minus CFNAI's own equivalently z-scored change. Predicted sign: **negative** (Japan's own trend
outperforming the US's own → JPY strengthens → USD/JPY falls, since USD/JPY is quoted JPY-per-USD, the mirror
image of EUR/USD's own positive-sign convention). Dev block 2008-01 to 2016-12 (n=108); validation 2017-01 to
2023-12 (n=84) — both windows shifted earlier than the EUR/USD pilot's own, constrained by the Japan series'
own 2023-12 cutoff.

## Result — does NOT replicate the EUR/USD pattern

| Block | Horizon | r | Sign | p |
|---|---|---|---|---|
| Dev | 1d | -0.1372 | correct | 0.261 |
| Dev | 5d | -0.0681 | correct | 0.579 |
| Dev | 10d | -0.0930 | correct | 0.425 |
| Dev | 20d | +0.0462 | wrong | 0.832 |
| Val | 1d | +0.0628 | **wrong** | 0.051 |
| Val | 5d | +0.0012 | wrong | 0.964 |
| Val | 10d | +0.0684 | wrong | 0.183 |
| Val | 20d | -0.0157 | correct | 0.489 |

**Dev block leans correctly signed (3 of 4 horizons) but none clear significance — a weaker shape than the
Germany pilot's own dev block, which was correctly signed on all four.** **Validation is mostly wrong-signed**
(3 of 4), including a near-miss at 1-day (p=0.051) that is *wrong-signed*, the mirror image of the encouraging
pattern found for EUR/USD. **This does not replicate the Germany-vs-USA finding.**

## Honest interpretation — genuinely inconclusive, not a clean disconfirmation either

Two live, undecided explanations, neither resolved here: **(1)** the Germany-vs-USA relative-strength result
may be more idiosyncratic or fragile than its own strong appearance suggested — a genuine, sobering
possibility this second pilot exists specifically to check for, and the honest result here is consistent with
that. **(2)** the Japan-side substitute data is real but meaningfully lower-quality than Germany's own ifo
vintage matrix — stale (cut off nearly 3 years before today), not the primary Cabinet Office source, and
tested over a shorter, older, non-overlapping validation window — any of which could independently explain a
weaker result without implicating the relative-strength framing itself. **This screen cannot distinguish
between these two explanations, and should not be read as having done so.** A fair like-for-like test would
require either a properly parsed Economy Watchers Survey series (PDF extraction, not yet attempted) or a
fresher OECD/other mirror, neither pursued this session.

## What this means for the USD/JPY budget-reserve question

**This result, on its own, does not make a strong case for spending USD/JPY's own reserved budget capacity on
this specific construction** — unlike the EUR/USD pilot, which strengthened under scrutiny, this one is mixed
and constrained by real data-quality issues. The reserve should stay held pending either a genuinely improved
Japan-side data source, or the EUR/USD authorization question being resolved first (since EUR/USD's own result
remains the stronger, more scrutinized candidate).

## Next steps

- Not escalated, not re-run with a different construction in this session (Part II §15).
- If this framing is pursued further for Japan specifically, the real prerequisite is a genuinely current,
  primary-sourced Japan business-sentiment series — either parsing the Cabinet Office's own PDF archive (a
  real infrastructure investment) or finding a fresher mirror than the stale OECD/DBnomics one used here.
- The EUR/USD pilot remains the program's own strongest exploratory result and the more actionable candidate
  for the owner's own attention.
