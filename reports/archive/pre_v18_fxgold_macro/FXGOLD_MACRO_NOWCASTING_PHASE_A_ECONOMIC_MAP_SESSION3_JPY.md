# FX Macro Nowcasting Program — Phase A/B/C Discovery, Session 3: JPY Trade-Statistics Chain

**RESEARCH_RULES.md Part I. Discovery-phase work only — no hypothesis pre-registered, no formal test run, not logged
against any variant budget.** Continues from Sessions 1 (NZD, AUD) and 2 (CAD) — JPY was queued as the next
currency, per its own energy-import dependency and export-manufacturing structure (Part I §3).

## Mechanism (Part I §13's causal graph)

Japan is a heavy net energy importer (LNG, crude) and a major manufacturing exporter (autos, electronics,
machinery). Rather than pursuing the energy-import side first (which would need Japanese customs data broken
out by commodity, not yet checked), this session found something more directly useful: **Japan's own trade
statistics themselves have a genuinely fast, two-stage release structure** that is itself a concrete
nowcasting-chain candidate, independent of which specific commodity drives the underlying trade flow. Chain:
customs declarations at the border → Ministry of Finance/Customs compilation → a **provisional, partial-month**
release covering only the first 10 or 20 days of a month → the **full monthly** release roughly two weeks
later → BoJ policy-expectation and market reaction → JPY.

## Primary source found and verified, with a genuine, quantified early-information structure

**Japan Customs (Ministry of Finance) — "Value of Exports and Imports (First 10 and First 20 Days
Provisional)."** Verified via the Customs agency's own official press-release archive
(`customs.go.jp/toukei/shinbun/kako/happyou_e3.htm`), not a single summarized snapshot — several concrete,
dated examples cross-checked:

| Reference period | Released | Lag (period-end → release) |
|---|---|---|
| Nov 2020, first 10 days (Nov 1–10) | Nov 27, 2020 | 17 days |
| Nov 2020, first 20 days (Nov 1–20) | Dec 7, 2020 | 17 days |
| Dec 2020, first 10 days (Dec 1–10) | Dec 25, 2020 | 15 days |
| Dec 2020, first 20 days (Dec 1–20) | Jan 8, 2021 | 19 days |

**The provisional "first 20 days" release consistently lands roughly 15–19 days after its own reference
window closes** — and, critically, this is **well before the full monthly statistic for the same reference
month even exists**. Japan's own full monthly trade release runs roughly 26–28 days after the *full* month
ends (e.g., November 2020's own full statistic would land around late December 2020) — so the "first 20 days"
provisional read for November arrives (Dec 7) **roughly three weeks before** the full November statistic
would (~Dec 26–28), covering two-thirds of the same reference month. This is a genuine, structurally-built-in
early partial read, not merely a faster copy of the same eventual number — a materially different and more
promising shape than CAD's own CER candidate (which simply lagged the benchmark release outright, Session 2).

## Data accessibility — confirmed free, one disclosed lightweight dependency

**e-stat.go.jp** (the official Portal Site of Official Statistics of Japan) hosts this data as genuinely free,
downloadable CSV files — confirmed via direct page inspection (thousands of CSV files listed, 1988–2026
coverage). An API is also available but requires a free, self-service "application ID" registration — a
disclosed, lightweight, owner-actionable step, matching the same pattern already logged for EIA's own newer
API (Session 2) — not a paywall, and not pursued further this session since the direct CSV file browsing
appears to be usable without it.

## What this session establishes

A genuinely well-documented, multiply-verified early-information structure (not a single data point) has been
found for JPY — the provisional trade release's own ~15–19-day lag, landing weeks ahead of the full monthly
statistic. **This has not yet been checked for the "already priced" question (Part I §5.4)** — does JPY
actually move on the provisional release itself, or does the market wait for the full statistic regardless of
which is published first? This is a well-known, moderately-followed release in professional FX circles (unlike
GDT or CER), so it is plausibly at least partially priced — this must be checked directly, not assumed, before
any further construction. No hypothesis is proposed from this session's own work.

## Addendum (same day) — the lag confirmed with the FULL available calendar, not just 4 hand-checked examples

The table above was built from 4 individually spot-checked press releases. This was then upgraded to a real,
structured, machine-readable dataset: `scripts/build_japan_customs_provisional_calendar.py` parses the
Ministry of Finance's own press-release archive page directly (`data/jpy_trade_stats/
japan_customs_press_releases_raw.html`, fetched and cached) via a regex matched against its own real,
inspected HTML table structure, producing **107 genuine provisional-release date pairs spanning January 2021
through August 2026** — cached at `data/jpy_trade_stats/japan_customs_provisional_release_calendar.csv`.

**Result: the lag is confirmed, and even tighter than the 4-example spot-check suggested.** Across all 107
releases: 10-day-period releases average **17.9 days** (std 1.6, range 14–20); 20-day-period releases average
**18.3 days** (std 2.3, range 14–22). This is a real, stable, well-powered characterization, not an artifact of
a small sample — Japan's own provisional trade release genuinely, consistently arrives roughly 2.5 weeks after
its own reference period closes, and (per the already-established full-monthly-release cadence of ~26-28 days
after full month-end) **still lands meaningfully before the full monthly statistic for the same reference
month.**

**One disclosed methodological correction**: the original 4 hand-checked examples (Nov/Dec 2020) were sourced
from a *different* archive page (`happyou_e3.htm`) than the one this parser actually covers (`happyou_e.htm`,
which only extends back to January 2021) — the parser's own cross-check against those specific 2020 examples
correctly reported "not found," since they are outside this page's own range, not a parsing error. This is
disclosed rather than silently dropped; the 107-release characterization above is a materially stronger,
better-powered replacement for the 4-example spot-check, not merely equivalent to it, and the original 2020
examples remain independently consistent with the newer, larger sample's own distribution (17-19 days, within
the 14-22-day range now established).

**Also confirmed while parsing**: each release row links to a real, structured XML data file (e.g.
`./trade-st_e/2026/2026072e.xml`) — the underlying trade figures themselves may be available in a genuinely
machine-readable format, not just PDF press releases. Not yet checked or downloaded this session — a concrete,
promising next step for actually building the predictor series itself, once this chain is ready to leave
Discovery.

## Addendum (same day) — the "already priced" check run: a genuine, honest, inconclusive result

`scripts/usdjpy_jpy_provisional_release_reaction_evidence_gathering.py` — budget-free Discovery-phase check,
not logged against any variant budget. Joined the full 107-release calendar (Addendum 1, above) against
USD/JPY's own already-owned daily-resampled price data (2020-12 through 2026-08), reusing this track's own
already-established `|2-day abs log reaction|` magnitude-comparison construction (`block_bootstrap_difference`,
the identical methodology already used for Hypotheses I/O/GG) — a magnitude question with no predicted sign,
since the point is simply whether the market reacts to this release type at all, not which direction.

**Result, all three checks correctly-directioned but none significant:**

| Check | n (release days) | mean \|2d reaction\| release | mean \|2d reaction\| ordinary | difference | p |
|---|---|---|---|---|---|
| All provisional releases (10d+20d) | 106 | 0.007715 | 0.006723 | +0.000992 | 0.2296 |
| First-10-days releases only | 67 | 0.007785 | 0.006743 | +0.001042 | 0.3024 |
| First-20-days releases only | 39 | 0.007595 | 0.006764 | +0.000831 | 0.4044 |

**Honest interpretation, disclosed plainly per this program's own §8 (honest negative outcomes are valid).**
Every subset leans the same, plausible direction (release days show a modestly elevated reaction) but none
clears significance — a genuine null at this sample size, not a decisive rejection and not a near-miss worth
chasing with a different construction in the same session (Part II's anti-data-mining discipline: the primary,
most natural, pre-established construction has now been run once, honestly, and does not by itself justify
immediately trying a 1-day-reaction variant or a different window merely because this one came back weak —
that would be exactly the kind of post-hoc searching this program exists to prevent). Two live, undecided
explanations, neither tested further here: (a) the provisional release may simply be too partial/noisy to move
price on its own, genuinely overshadowed by the full monthly statistic that follows ~1.5-2.5 weeks later; or
(b) a real but small effect exists that this modest sample (39-106 events) is underpowered to detect —
consistent with, though not proof of, the small positive lean present in all three subsets. **Not escalated to
a formal, budget-consuming hypothesis** given this genuinely inconclusive shape — this specific "does the
provisional release move price" question is now Discovery-closed for the moment; a future session with more
history (the calendar will keep growing month by month) or a different, independently-motivated construction
(e.g., checking reaction magnitude specifically against the full-monthly-release day for the SAME reference
month, a within-pair comparison rather than a vs.-all-ordinary-days one) is named as a legitimate distinct
future candidate, not adopted here.

## Next steps

- **Not the provisional-release-reaction question above (now closed for this session)** — instead: separately
  investigate Japan's own energy-import-specific data (LNG/crude import volumes by month), the original
  mechanism this session set out to check before the trade-release-structure finding took priority.
- A within-pair reaction comparison (provisional-release day vs. that same reference month's own eventual full
  monthly-release day) is a genuinely distinct, not-yet-tried construction, named above.
- Continue the remaining queued currencies: GBP (services/consumer high-frequency proxies), CHF (pharma/
  chemical trade structure), EUR (beginning with Germany).
- CAD's own priority item remains open: screen the already-verified EIA weekly series against USD/CAD once its
  full price history finishes downloading (in progress as of this session).
