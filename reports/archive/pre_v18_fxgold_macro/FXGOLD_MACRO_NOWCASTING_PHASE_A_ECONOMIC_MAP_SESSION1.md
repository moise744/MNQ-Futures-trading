# FX Macro Nowcasting Program — Phase A/B/C Discovery, Session 1: Gap Analysis, NZD Dairy Chain, AUD Iron-Ore Chain

**RESEARCH_RULES.md §0.26. Discovery-phase work only (0.15/0.20) — no hypothesis pre-registered, no formal test run, not
logged against any variant budget.** This is the first of what will necessarily be a multi-session discovery
effort (§0.26's own program spans 8 currencies × multiple mechanism categories each) — reported honestly as a
genuine first pass, not a complete survey.

## 1. Gap analysis — what this track has actually tested so far

A review of every FX-track hypothesis tested to date (USD/JPY A–VV, EUR/USD A–GG, GBP/USD A–FF, plus XAU/USD
H1–H63) shows a striking, previously-unstated pattern directly relevant to §0.26's own framing: **almost every
predictor tested has been either USD-side (US Treasury yields, US CPI/NFP/ICSA/RSAFS/JOLTS, US M2, US trade
balance) or genuinely global (VIX, VXN, GEX, gold, oil, DXY).** Genuine, country-specific fundamental data for
the *counterpart* currency in each pair — JPY's own domestic economy, EUR's own constituent economies, GBP's
own domestic economy — has essentially never been used as a predictor. Every "does X predict USD/JPY" test has
implicitly been "does a US or global variable predict USD/JPY," never "does a *Japanese* variable predict it."
**This is exactly the gap §0.26's own country-fingerprint requirement (point 6) exists to close**, and it
explains, at least partially, why this track's own hit rate on direction has been so low (per the 2026-09-01
diagnosis already recorded in memory) — half of every currency pair's own fundamental information set has
simply never been examined.

## 2. NZD — the dairy-export chain

**Mechanism (§0.26 point 11's causal graph, worked through explicitly)**: New Zealand's dairy sector is
NZ's single largest goods-export category. Global dairy demand/supply conditions are priced twice monthly at
GlobalDairyTrade (GDT), a real physical auction (not a derivative or futures market) where NZ's own dominant
dairy exporter (Fonterra) and international buyers transact directly. A rising GDT auction price index
→ improving NZ terms of trade and export income → plausibly improving growth/inflation outlook →
RBNZ policy-expectation shift → NZD. This is NZ's own single most textbook-cited FX-fundamental mechanism,
and — checked directly, not assumed — genuinely primary: GDT publishes final results from every auction event
since 2008.

**Data-access finding, disclosed per RESEARCH_RULES.md 0.18 — a real blocker, not silently worked around**: GDT's own
historical bulk-download data (the Excel/CSV format needed for a genuine backtest) sits behind a paid "GDT
Insight" subscription (`globaldairytrade.info/en/gdt-insight/`) — confirmed via direct inspection of the
public results page, which explicitly prompts "Subscribe for historical data" rather than offering a free
download. Only the current/most-recent event's own results are freely viewable, not a multi-year series.

**Free substitute checked, and found too coarse to preserve the genuine early-information advantage**: the UN
FAO's own Dairy Price Index is free, monthly, and includes whole milk powder — but it is a **monthly**
aggregate, not the GDT auction's own genuine **twice-monthly** cadence, meaning a real-time, first-mover
advantage relative to the FAO release would already be diluted by roughly two weeks even before considering
FAO's own further publication lag. This does not fully substitute for the GDT mechanism's own claimed edge.

**Disposition**: NZD's own single cleanest textbook mechanism is disclosed as data-blocked for a genuinely
free, bulk, historical backtest. Not pursued further this session. A future session could revisit this if a
paid GDT Insight subscription is ever authorized, or if a free intermediary source (e.g., a national dairy
industry body's own republished GDT series, not yet found) surfaces.

## 3. AUD — the iron-ore/China-demand chain

**Mechanism**: Iron ore is Australia's single largest export commodity, overwhelmingly destined for China's
steel industry. A rise in Australian iron-ore shipment volumes (or Chinese steel/construction demand pulling
more volume through) plausibly leads Australia's own terms of trade, national income, and RBA policy
expectations, ahead of the quarterly/monthly trade-balance and GDP releases that would eventually confirm it.

**Primary sources identified, accessibility only partially verified this session**:
- **Pilbara Ports Authority** (a genuine Western Australian state-government port authority, operating Port
  Hedland — the world's largest bulk iron-ore export terminal) publishes monthly shipment-tonnage statistics.
  Direct site inspection this session was inconclusive (`pilbaraports.com.au`'s own trade-statistics page
  renders via client-side JavaScript, opaque to a simple fetch) — **accessibility genuinely unverified, not
  confirmed free or blocked**, a disclosed open item for a future session to check with a real browser render
  or a direct data/API endpoint search, not assumed either way.
- **Australian Bureau of Statistics — International Trade in Goods**: confirmed free, CSV-downloadable,
  monthly since July 2020 (quarterly 2005–2020), covering exports by commodity/country/port back to 1995 via
  the ABS Data Explorer tool. This is the **authoritative official release itself** (§0.26 point 4's "level 2"
  target statistic), not an early/upstream signal — useful as the eventual target/benchmark a genuine
  port-level nowcast would need to lead, not itself the nowcasting input.

**Disposition**: a genuine, concrete lead (Pilbara Ports Authority) identified but not yet verified accessible
— explicitly not escalated to a data-download attempt or any formal construction until that verification is
done properly (a future session, ideally with a tool that can render JavaScript, e.g. checking for a direct
CSV/PDF report link rather than the dynamic dashboard page). The ABS trade-in-goods release itself is
confirmed free and usable as this chain's own downstream benchmark release.

## 3a. Addendum (2026-09-02, later session) — Pilbara Ports confirmed genuinely blocked; an alternative found, but structurally weaker

**Pilbara Ports Authority re-attempted twice more** (Session 9 and this addendum) via direct `curl` fetch of
both a specific monthly-release page and the dedicated port-statistics page — each returned under 1KB of
empty, entirely client-side-JS-rendered HTML shell. **This is now a confirmed, not merely suspected, tooling
blocker**: this project has no headless-browser/JS-rendering capability available, not a paywall or missing
data.

**An alternative source was found and verified**: Rio Tinto's own quarterly production/shipment reports
(`riotinto.com`, a genuine ASX/LSE-listed primary source, ~50% of Pilbara's own total iron-ore output)
— verified directly: Q2 2026 production results, covering the quarter ending 30 June 2026, published **15
July 2026** — a genuine, fast **~15-day lag**, comparable to CAD's own EIA lead and CHF's own BAZG lead.
**BHP and Fortescue, the other two dominant Pilbara producers, plausibly follow a similar quarterly cadence
(not individually verified this session)**.

**Honestly disclosed structural limitation, not glossed over**: this is **quarterly** data — only four
observations per year, a materially coarser cadence than every other candidate this program has found (all
monthly, weekly, or daily). A quarterly series provides far less statistical power for any forward-testing
construction (the Germany-vs-UK relative-strength pilot's own recent n=11/n=23 underpowering, driven by a
much milder frequency mismatch, illustrates exactly this problem). **This candidate is not pursued further
this session** — genuinely fast, genuinely primary, genuinely free, but structurally a weaker match for this
program's own emphasis on high-frequency nowcasting than any currency already characterized. A future session
could still pursue it (e.g. pooling Rio Tinto + BHP + Fortescue's own quarterly figures, or investigating
whether any of the three publishes monthly shipping/rail-throughput data ahead of its own quarterly summary),
but this is named as a real, disclosed trade-off, not treated as equivalent to the program's own faster leads.

## 4. What this session establishes, honestly

Two currencies' own core, textbook mechanisms have been mapped through §0.26's own causal-graph structure
(event → primary record → publication → economic variable → official statistic → currency). Neither has yet
produced a genuinely accessible, bulk, historical primary dataset suitable for formal construction — NZD's own
mechanism is confirmed data-blocked (paywalled); AUD's own mechanism has one promising but unverified lead and
one confirmed-but-downstream-only official release. **No formal hypothesis is proposed from this session's own
work** — per §0.26 point 12, discovery continues before any pre-registration is attempted.

## 5. Next steps (not yet pursued)

- Verify Pilbara Ports Authority's own actual data accessibility properly (a genuine browser-render check or a
  direct search for a CSV/API endpoint, not the JS-rendered dashboard page alone).
- Investigate CAD's own oil/energy-export chain (Canadian crude production/export statistics — Statistics
  Canada, the National Energy Board/Canada Energy Regulator, and US EIA's own weekly Canadian-import figures
  are all plausible free primary sources, not yet checked).
- Investigate JPY's own energy-import dependency chain (Japanese LNG/crude import volumes — Japan's own
  Ministry of Economy, Trade and Industry, or customs data, not yet checked) and its own export-manufacturing
  chain (auto/electronics shipment data).
- Investigate GBP's own services/consumer-spending high-frequency proxies (UK card-spending trackers, ONS's
  own weekly/fortnightly experimental faster indicators — the ONS is known to publish genuinely
  higher-frequency "fast" economic indicators specifically for this kind of early-read purpose, not yet
  checked).
- Investigate CHF's own trade-structure chain (pharmaceuticals/chemicals dominate Swiss exports far more than
  the popularly-assumed watch industry — Swiss customs/trade data, not yet checked).
- EUR: begin with Germany specifically (the euro area's largest, most export-driven economy) — Germany's own
  Ifo Business Climate survey and its own trade statistics are well-known, freely-published, high-frequency
  primary sources, not yet checked in this specific nowcasting-chain framing.

None of the above is pursued in this same session (RESEARCH_RULES.md 0.7/0.21's discipline against rushing breadth
over depth) — named explicitly as the honest, disclosed continuation plan for a future session.
