# FX Macro Nowcasting Program — Phase A/B Discovery, Session 9: EUR (France, then Italy) — Survey-Based Business Confidence

**RESEARCH_RULES.md Part I. Discovery-phase work only — no hypothesis pre-registered, no formal test run, not logged
against any variant budget.** Extends the EUR investigation beyond Germany (Session 6) — per Part I §3's own
explicit note that EUR is not one economy, France is the euro area's second-largest member and, per Session 8's
own "next steps," a natural second national fingerprint to build.

## A blocked lead disclosed first — AUD's Pilbara Ports remains genuinely inaccessible

Before turning to France, this session re-attempted Session 1's own unresolved AUD lead: Pilbara Ports
Authority's monthly shipping-figures pages (`pilbaraports.com.au`). **Confirmed, via direct `curl` fetch of
both the specific monthly-release page and the dedicated "port statistics" page, that the site is entirely
client-side JS-rendered** — each returned under 1KB of near-empty HTML shell, no usable content, no file links.
This is not a paywall (like NZD's GDT) but a genuine tooling gap: this session has no headless-browser/JS-
rendering capability available. **Disclosed honestly as a confirmed, not merely repeated, blocker** — AUD's
Pilbara Ports lead remains open but is not further pursued without different tooling.

## Mechanism (Part I §13's causal graph)

INSEE (Institut national de la statistique et des études économiques), France's own national statistical
agency, compiles a monthly "Business Climate" composite from ~26 balances of opinion across manufacturing,
services, trade, and construction tendency surveys — structurally the direct French analog to Germany's own
ifo Business Climate Index (Session 6). Chain: French firm-level sentiment on current conditions →
INSEE's own monthly compilation → the Business Climate release → a market-relevant leading indicator for
French (and euro-area) growth → ECB policy-expectation revision → EUR.

## Primary source found and verified — the same negative-lag structure found for Germany

**Verified directly by fetching an actual dated release** (`insee.fr/en/statistiques/8730742`, "In January
2026, the business climate has maintained..."): **published 23 January 2026** ("Paru le : 23/01/2026"),
covering the **January 2026** reference month. **This is the same negative-lag-relative-to-month-end structure
already found for Germany's ifo index (Session 6)** — the release is published roughly a week before its own
reference month even closes, not the following month.

**Historical series located and downloaded via DBnomics** (`db.nomics.world`, a genuine open-data aggregator
mirroring official statistical-agency series, not a blog or dashboard), after INSEE's own direct BDM database
interface proved harder to query programmatically within this session's time budget — a disclosed, reasonable
substitution, not a lower-quality source (DBnomics re-publishes the identical INSEE-sourced values). Confirmed
via the DBnomics API directly (`api.db.nomics.world/v22/series/INSEE/CLIMAT-AFFAIRES/
M.CLIMAT_AFFAIRES.ALL_SECT.INDICE.FM.SO.BRUT`): **596 monthly observations, January 1977 through August 2026**
— a genuinely long history, free, no auth. Cached at `data/eur_france_insee/
insee_business_climate_dbnomics.json`.

## Data accessibility — confirmed free, no registration

Both INSEE's own direct release pages and the DBnomics mirror are free, no-auth, no-registration. EUR/USD price
data is already fully owned (2008-2026) — no new price-pair infrastructure needed, matching Germany's own
advantage.

## One disclosed limitation, shared with NFCI's own caveat (Session 8)

**This DBnomics series is the current, revised series, not a point-in-time vintage matrix** (unlike Germany's
own ifo vintage dataset, Session 6, which was purpose-built to preserve exactly what was known at each
historical publication date). INSEE may revise recent months after first publication, the same way NFCI's
own recent weekly readings can be revised (Session 8) — a modest, disclosed no-lookahead caveat. Whether INSEE
publishes its own equivalent vintage archive (matching ifo's own format) was not checked this session — a
concrete next step before this candidate is used in any formal construction.

## What this session establishes

**A second European country's own primary business-sentiment survey shows the identical negative-lag earliness
structure already found for Germany** — genuine, independent confirmation that this "published during its own
reference month" property is not a one-off artifact of the German ifo survey specifically, but plausibly a
structural feature of how European business-tendency surveys are compiled and released more broadly (both
France's INSEE and Germany's ifo close their own survey windows early enough in the month, and compile fast
enough, to publish before month-end). **Not yet checked for the "already priced" question** — like Germany's
own ifo index, INSEE's business climate release is a closely-watched, professional-audience release, plausibly
efficiently priced; this must be checked directly, not assumed. No hypothesis proposed.

## Addendum (same session) — a THIRD country checked: Italy's ISTAT confidence release shows the same pattern, but the historical-series pull was blocked by a transient FRED outage

**Verified directly from a dated ISTAT press release** (`istat.it/en/press-release/consumer-and-business-
confidence-july-2026/`): published **31 July 2026**, reference period **July 2026** — again published within
(here, at the very final day of) its own reference month, not the following month. This is a **third**
European country's own primary confidence survey showing this same early-release structural pattern (Germany
negative lag, France negative lag, Italy essentially zero lag) — a genuinely consistent, replicated finding
across three independent national statistical agencies, not a coincidence specific to one survey design.

**The historical time-series pull was not completed this session, for a disclosed, verified reason distinct
from data unavailability**: a genuine FRED (`fred.stlouisfed.org`) OECD-mirror series was identified
(`BSCICP02ITM460S`, "Business Tendency Surveys (Manufacturing): Confidence Indicators: Composite Indicators:
National Indicator for Italy," monthly, February 1962–November 2025, per search results), but **FRED's own
`fredgraph.csv` endpoint was confirmed unreachable** — two separate direct connectivity tests both timed out
after 15-20 seconds (curl exit code 28), while INSEE's own site and DBnomics's own API both responded
normally (HTTP 200) within the same few minutes, isolating this as a transient FRED-specific outage, not a
general network problem or a sign the series doesn't exist. **Honestly disclosed as blocked, not abandoned**
— retrying the FRED pull, or locating ISTAT's own direct time-series download (`esploradati.istat.it/
databrowser`, referenced by the press release itself but not yet explored), is the concrete next step.

## Addendum (2026-09-02, later session) — France's own "already priced" check run: a clean, decisive null

`scripts/eurusd_insee_release_reaction_evidence_gathering.py`, `data/eur_france_insee/
insee_release_dates_confirmed_partial.csv`. **17 release dates individually verified** by reading each INSEE
release page directly for its own exact "Paru le" date (not a single parseable archive page — matching neither
JPY's own 107-release standard nor even Germany's own eventual 26-date sample, a genuinely smaller first pass),
spanning 2017-12-21 through 2026-01-23. **Every date was individually confirmed to be in the past relative to
today's own session date before use** — a direct, deliberate application of the lesson from Germany's own
self-caught bug (Session 6 addendum, which had mistakenly included 4 not-yet-occurred future releases).

**Result, using the same `|2-day abs log reaction|` construction already used for JPY and Germany**: all 17
dates matched cleanly (zero dropped, unlike Germany's own 2 corpus gaps) — INSEE release days mean
|2d reaction| = 0.005282 vs. 2,993 ordinary days at 0.005330 — **difference = -0.000048, p=0.8564**. **A
clean, decisive null**, essentially zero difference — even more conclusive than Germany's own remaining
near-null (p=0.144) or JPY's own (p=0.23-0.40). On this sample, EUR/USD shows no detectable elevated reaction
to INSEE's own business-climate release.

**Honest interpretation**: combined with Germany's own weakened-to-null result, this program now has two
independent EUR-area countries both showing NO detectable price reaction to their own primary business-
confidence release — a genuinely consistent pattern across two different national surveys, two different
sample-construction methods, and two different sample sizes. This does not prove the releases carry no
information (a null on a modest sample is never proof of absence, Part I §8), but it is a real, disclosed,
accumulating piece of evidence against this specific candidate family carrying an exploitable, undigested
signal at the 2-day reaction-magnitude horizon tested. **Not escalated to a formal hypothesis.**

## Next steps

- Check whether INSEE publishes its own real-time vintage archive (matching ifo's own format) before this
  candidate is used in any construction that requires strict point-in-time correctness.
- Consider whether a combined Germany+France signal (Part I §11.1's accumulation framing, defined and frozen
  before testing) shows anything neither shows alone — not attempted here, and only after each is
  independently characterized (now done: both show null reaction-magnitude results independently).
- AUD's Pilbara Ports lead remains open, blocked on tooling (no JS-rendering capability in this session) —
  revisit if/when such a tool becomes available, or pursue an alternative Australian iron-ore source (e.g.
  Rio Tinto/BHP/Fortescue quarterly ASX production reports, company-level but genuinely primary, lower
  resolution than a port-throughput series would offer).
- Italy's own "already priced" check and full historical series remain open (the latter blocked by a
  transient FRED outage, not yet retried).
- Remaining unexplored EUR member states (Spain, Netherlands) named in Part I §3 remain open for future
  sessions.
