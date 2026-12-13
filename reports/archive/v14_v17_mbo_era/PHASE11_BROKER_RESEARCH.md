# Phase 11 — Broker Research (Initial Pass)

**Status: preliminary, evidence-based, NOT a final selection.** Per RESEARCH_RULES.md §0.9, this task is independent
of Phase 5-10's strategy-validation status ("necessary regardless of which capital vehicle Stage 3 eventually
selects") — it was picked up across several sessions partly because Phase 5's readily-testable hypothesis
catalog was genuinely exhausted (see `reports/PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §10-14) and new-
hypothesis generation was separately being discouraged, not because a strategy has been validated. No broker
is selected here — see §5 for what remains unresolved.

**Owner decision recorded (RESEARCH_RULES.md v15.4)**: Interactive Brokers is the preferred candidate specifically for
a *personal-account* deployment path, if that path is the one eventually used — **not** a decision that the
personal-capital path itself will be used. The final deployment path is determined by the validated strategy's
own risk-parameter requirements (RESEARCH_RULES.md §0.14), decided only once a strategy exists to evaluate — none does
yet. **Going forward, this Phase 11 work is secondary to strategy research** (RESEARCH_RULES.md §0.9/§0.14, v15.4):
further broker/capital-vehicle research should only be picked up when a specific regulatory, execution, or
operational blocker genuinely requires resolution, not as a default activity between hypotheses, as several
of the sessions producing this document's content had been doing.

**Method**: WebSearch + WebFetch against brokers' own pages and secondary review sites, cross-checked against
each other where possible; claims are labeled per RESEARCH_RULES.md §6's five-kinds-of-claim discipline. Several
primary-source pages (Interactive Brokers' own country list, a TradersUnion mirror of it) returned HTTP 403
to automated fetches and could not be read directly — flagged explicitly below, not silently worked around.

## 1. The single most important finding: CFD "futures" are not CME futures

The most commonly surfaced "Rwanda-friendly" brokers in a naive search (IC Markets, XM, Exness, Pepperstone,
BlackBull Markets) are **forex/CFD brokers, not futures commission merchants**. What they call "futures" (e.g.
IC Markets' "4 futures CFDs") are **over-the-counter Contracts for Difference referencing a futures price**,
not the actual CME-listed, exchange-cleared MNQ contract this project's entire OHLCV corpus is built from.
This is a critical, load-bearing distinction, not a technicality:

- **Pricing and execution are broker-controlled**, not exchange order-book-derived — CFD quotes/fills come
  from the broker's own (or a liquidity-provider's) internal pricing engine, not CME's central limit order
  book. RESEARCH_RULES.md §0.10 (research-live parity) implicitly assumes the live-traded instrument is the same
  market this project's Databento CME data describes; a CFD is a structurally different instrument with its
  own spread, slippage, and counterparty-risk profile that this project has never measured or modeled.
- **No genuine order flow, no real fill-timing relationship to the underlying exchange.** Any execution-method
  research this project eventually does (Phase 7) implicitly assumes fills happen against the real market this
  project's data describes — a CFD broker's synthetic quote stream would silently invalidate that assumption.
- **Regulatory character differs**: CFD brokers are typically regulated as retail FX/CFD dealers (FSA
  Seychelles, FSCA South Africa, etc.), not as CFTC-registered Futures Commission Merchants clearing through
  CME.

**Conclusion, stated as an established, source-checked fact**: CFD brokers accepting Rwanda residents are
**not viable candidates for this project**, regardless of how permissive their country policy is, because they
do not offer the actual instrument this project has researched. They are excluded from further consideration
here, not merely deprioritized.

Sources: [IC Markets Rwanda review](https://brokersway.com/reviews/ic-markets/rwanda/),
[CFD vs Futures — Metrotrade](https://www.metrotrade.com/cfds-vs-futures/),
[CFD vs Futures — QuantVPS](https://www.quantvps.com/blog/futures-vs-cfd-trading),
[CFD vs Futures — Alchemy Markets](https://alchemymarkets.com/education/guides/cfd-vs-futures/)

## 2. Genuine CME-clearing candidates identified

Three brokers were identified that are (a) confirmed CFTC-registered / NFA-member futures brokers offering
the real, exchange-cleared MNQ contract, and (b) offer programmatic/API access suitable for systematic
trading:

| Broker | Regulatory status | API / algo support | MNQ day-trading margin | MNQ commission (per side, all-in) |
|---|---|---|---|---|
| **AMP Futures** (AMP Global Clearing LLC) | Direct CFTC-registered FCM, NFA member, founded 2004 | Rithmic R\|API / R\|API+ / R\|Diamond API (low-latency), CQG API, CQG Trader | **$100** (day); ~$3,688 is the separate *overnight* maintenance figure, not applicable to a day-trading-only plan | **$0.42/side** — confirmed from AMP's own site: $0.25 exchange + $0.10 CQG order-routing + $0.02 NFA + $0.05 AMP clearing (flat-rate structure; Rithmic routing may price differently) |
| **Ironbeam** | Direct CFTC-registered FCM, NFA member, **direct CME Group clearing member** (no third-party relay to the exchange) | Native `xAPI` — REST + WebSocket, market/limit/stop/stop-limit order types, full order management | **$50** (day, per Ironbeam's own margins page) | **Confirmed directly from Ironbeam's own knowledge base (`ironbeam.com/knowledge-base/what-are-your-commission-rates/`): Ironbeam does not publish a fixed rate at all** — commissions are individually quoted based on volume, risk, and leverage, requiring direct contact with a licensed account specialist (312-765-7200). A third-party comparison site (MetroTrade's own Ironbeam-vs-MetroTrade page) cites **$0.39/side for micros** as a representative figure, but this is a competitor's secondary-source claim, not Ironbeam's own confirmed number, and should be treated as an estimate pending direct quote. |
| **Optimus Futures** | NFA-registered **introducing broker** (NFA ID 0481133) — clears through an FCM of your choice (commonly Ironbeam, also TradeStation/Wedbush); does not hold customer funds itself | Rithmic R\|API, MultiCharts, Sierra Chart, other platforms — same underlying Rithmic/CQG connectivity as AMP/Ironbeam | **$100** (day, confirmed from Optimus's own pricing page) | **$0.25/side confirmed directly from Optimus's own pricing page** (`optimusfutures.com/Futures-Trading-Pricing.php`), with volume discounts available (secondary sources cite as low as $0.05/side at higher tiers, not independently re-confirmed at that tier) |

**A concrete, honest caveat found for Ironbeam specifically, worth flagging rather than glossing over**: Ironbeam's own headline is "no account minimums," but a separate Ironbeam page ("What Is the Smallest Account Size...") **recommends $1,000 for day-trading MNQ** — 2.5x this project's $400 starting capital (RESEARCH_RULES.md §0.1). This is Ironbeam's own practical guidance, not a hard requirement, and does not itself disqualify Ironbeam (the $400 framework's own math already governs position sizing independently), but it should not be silently omitted: Ironbeam is implicitly signaling that $400 is thinner than what it considers a comfortable operating buffer for this exact contract, which is a genuinely different signal than AMP/Optimus's $100 day margin figures being presented without a similar caveat.

**Engineering judgement (RESEARCH_RULES.md §6, category 3), not evidence**: Ironbeam stands out structurally — it is
the only one of the three that is *both* a direct CFTC/NFA-registered FCM *and* a direct CME clearing member
*and* offers its own modern REST/WebSocket API without requiring a separate third-party API vendor
(Rithmic/CQG) layered on top. This reduces one link in the parity chain between "what the API reports" and
"what actually happened at the exchange" — relevant to RESEARCH_RULES.md §0.10, though not yet tested.

A dated, concrete caveat found and worth recording: as of **2026-04-10**, NinjaTrader restricted AMP's ability
to enable NinjaTrader on *new* trader setups (existing pre-2026-04-10 AMP/NinjaTrader users are grandfathered).
This does not affect AMP's own Rithmic/CQG API access, but rules out "AMP + NinjaTrader platform" as a option
for a fresh account opened now — logged so a future session doesn't waste time on it.

**All three clear the $400/day-trading-margin affordability question comfortably.** AMP's ~$100 day margin for
one MNQ contract leaves ample room under RESEARCH_RULES.md §0.1's $400 capital constraint; this is a materially
different (and reassuring) number than the ~$2,057-$3,688 *overnight* maintenance margin some secondary
sources report without distinguishing day vs. overnight — a distinction worth flagging since conflating the
two would have wrongly disqualified every broker at this account size.

Sources: [AMP Futures — Why Rithmic](https://www.ampfutures.com/why-amp/rithmic),
[AMP Futures — CQG API](https://www.ampfutures.com/trading-platform/cqg-api),
[Ironbeam — Is Ironbeam an FCM?](https://www.ironbeam.com/knowledge-base/is-ironbeam-an-fcm/),
[Ironbeam API](https://www.ironbeam.com/api/),
[Ironbeam — futures broker for algo traders](https://www.ironbeam.com/futures-broker-for-algo-traders-why-ironbeams-rest-api-and-websocket-feed-are-built-for-automated-trading/),
[Optimus Futures — pricing](https://optimusfutures.com/Futures-Trading-Pricing.php),
[Optimus Futures — FCM selection](https://optimusfutures.com/Select-Futures-Clearing-Merchant.php),
[Optimus Futures — outside-US account FAQ](https://support.optimusfutures.com/can-i-open-an-account-if-i-live-outside-the-united-states),
[Optimus Futures — international futures trading FAQ](https://support.optimusfutures.com/international-futures-trading),
[AMP Futures — outside-US account FAQ](https://faq.ampfutures.com/hc/en-us/articles/33480677897623-Can-I-open-an-AMP-account-if-I-live-outside-the-United-States),
[Ironbeam — new account FAQs](https://www.ironbeam.com/new-account-faqs/),
[QuantVPS — NinjaTrader/AMP guide](https://www.quantvps.com/blog/how-to-use-ninjatrader-with-amp-futures),
[AMP Futures — existing user policy](https://www.ampfutures.com/existinguserpolicy)

## 3. Interactive Brokers — upgraded evidence, still not primary-source-confirmed

Interactive Brokers is a well-known, heavily-regulated (SEC/CFTC/FCA/ASIC across subsidiaries), genuine CME
futures broker with strong API support (TWS API). IB's own official country-list page
(`interactivebrokers.com/en/accounts/open-account-country-list.php`) **still cannot be read directly** — both
a direct WebFetch and a fetch of a TradersUnion mirror returned HTTP 403. This has not changed since the prior
pass.

**New evidence this session, upgraded but not conclusive**: a search-engine summary of the TradersUnion
mirror page returned a long, specific, alphabetically-ordered country list (Qatar, Romania, **Rwanda**, ...)
that reads as a genuine excerpt of a real country list rather than a generic/hallucinated summary — the
specificity (Eswatini, Cote d'Ivoire, and dozens of other uncommon country names appearing in correct
alphabetical position) is itself evidence this is real page content, not fabricated. **This is still
secondary-source evidence (a search engine's rendering of a third-party mirror page, not IB's own primary
source, which remains inaccessible to this research process), and is explicitly reported as a *reasonable
hypothesis*, not an established fact** (RESEARCH_RULES.md §6, category 4) — an earlier search this same investigation
produced a directly conflicting claim ("Rwanda listed as unavailable per IB's own configuration page") from a
different secondary source. Two secondary sources disagreeing is itself informative: it means the true answer
requires IB's own primary source or a direct support inquiry, not further search-engine querying, which has
now produced conflicting answers twice.

**Disposition: upgraded from "deprioritized" to "plausible candidate, unconfirmed"** — worth including in any
direct-verification outreach the owner does (alongside AMP/Ironbeam/Optimus's Rwanda question), rather than
set aside. Not promoted to §2 without primary-source or direct-contact confirmation.

Sources: [IB — Available Countries and Territories](https://www.interactivebrokers.com/en/accounts/open-account-country-list.php)
(fetch blocked, 403 — flagged, not silently dropped),
[IB Available Countries – TradersUnion mirror](https://tradersunion.com/brokers/forex/view/interactive_brokers/available-countries/)
(fetch also blocked, 403; search-engine summary of this page is the source of the new Rwanda evidence above),
[IB review — forexbroker.co.ke](https://forexbroker.co.ke/brokers-reviews/interactive-brokers-review/),
[IB in Kenya — brokerchooser](https://brokerchooser.com/best-brokers/best-futures-brokers-for-beginners/kenya)

## 4. What was checked and explicitly could not be confirmed

**Explicit Rwanda acceptance was not confirmed for any candidate**, including the three genuine-futures
brokers in §2. What was found, honestly characterized as a *reasonable hypothesis* (RESEARCH_RULES.md §6, category 4),
not established fact:

- AMP Futures: "you can open an account even if you live outside the United States, with most countries
  allowed" (per-broker FAQ page, not a named country list).
- Optimus Futures: "welcomes clients from all over the world (certain restrictions may apply)," with South
  Africa specifically named elsewhere as an example of African-country service — Rwanda not named either way.
- Ironbeam: "accepts international traders from most eligible countries... contact support to confirm
  eligibility" — an explicit invitation to verify per-country, not a published list.

None of these amount to RESEARCH_RULES.md §0.9's required "explicit acceptance of clients residing in Rwanda." Rwanda
does not appear on any standard sanctions/embargo exclusion list found (the recurring hard exclusions across
every broker checked are Cuba, Iran, North Korea, Russia, Syria — OFAC-sanctioned jurisdictions), which is
mildly favorable circumstantial evidence, but circumstantial evidence is not the same as verification and must
not be treated as such.

## 4a. A previously unexamined angle: Rwanda's OWN regulatory stance, not just the broker's

Every check so far asked "will a US broker accept a Rwandan applicant" — the broker's side of the question.
**This session examined the other side for the first time: does Rwandan law restrict a resident from opening
a foreign futures account at all?** This matters independently of what any broker's own policy says, and
RESEARCH_RULES.md §0.9 explicitly asks about "reliability and regulatory standing," which cuts both ways.

**What was found**: Rwanda's Capital Market Authority (CMA) issued a 2024 regulation licensing and restricting
"Leveraged Foreign Exchange Trading" — and, per the CMA's own stated definition (found via a Finance
Magnates/allAfrica report on the CMA's public announcement), this specifically means *"a capital market
business that is Over-The-Counter (OTC) and internet-based that enables traders to trade on price movement of
currency pairs... one of the contracts for differences (CFD) product family where the underlying asset is
currency."* **This reads as scoped to OTC currency-CFD products — the same product category §1 above already
excluded as the wrong instrument — not to a genuine CME-listed, exchange-cleared futures contract on an equity
index held at a foreign, CFTC/NFA-regulated FCM.** Separately, Rwanda's National Bank (BNR) foreign-exchange
regulations (Regulation n° 42/2022, amended by n° 89/2025) govern currency conversion and require forex
transactions to go through authorized banks/bureaus — relevant not to the *legality of trading* but to the
practical *mechanics of funding* a foreign account (converting RWF to USD and wiring it), a separate, also
unresolved question.

**This is a reasoned interpretation of secondary-source summaries of Rwandan regulation, not a legal
conclusion, and must not be treated as one.** Two real limitations: (1) the CMA regulation's exact legal text
was not read directly (fetches to the CMA's own site returned 404; findings are from law-firm and financial-
press summaries of it); (2) even if the CMA's leveraged-forex licensing regime doesn't apply, that does not
by itself establish that opening and funding a US futures account is unambiguously compliant with every
applicable Rwandan rule (BNR's foreign-exchange rules, tax reporting, etc.). **This genuinely changes the
picture in one respect worth stating plainly**: the standing worry that Rwanda's own law might categorically
block this has *less* apparent basis than assumed — the identified restriction targets a different product
category — but this is a *reasonable hypothesis* (RESEARCH_RULES.md §6, category 4), not verification, and the right
next step is the same as everywhere else in this report: **qualified local legal/compliance advice (a
Rwandan lawyer, or a direct question to the CMA/BNR), not further web research**, before this is treated as
resolved either way.

Sources: [Finance Magnates — Rwanda introduces strict regulations for forex trading](https://www.financemagnates.com/forex/rwanda-introduces-strict-regulations-for-forex-trading-amid-growing-demand/amp/),
[CMA Rwanda public notice, via allAfrica](https://allafrica.com/stories/202403040105.html),
[Andersen Rwanda — foreign exchange operations regulation changes](https://rw.andersen.com/dist/foreign-exchange-regulation.html),
[RwandaLII — Regulation governing Foreign Exchange Operations, 2022/42](https://rwandalii.org/akn/rw/act/reg/2022/42/eng@2022-04-18/source.pdf)

## 5. Disposition and required next step

**No broker is selected. This is a candidate shortlist, not a recommendation**, consistent with RESEARCH_RULES.md
§0.9's requirement to present evidence and tradeoffs rather than a single unexamined pick, and with this
project's standing rule against assuming facts to keep progress moving (owner-facing instructions, "When
uncertainty exists... avoid making assumptions to continue progress").

**The one remaining verification step that determines everything else cannot be completed by web research
alone**: directly contacting AMP Futures, Ironbeam, Optimus Futures, **and now Interactive Brokers** (email
addresses/contact forms are public: `support@ironbeam.com` was found directly; the others have account-opening
support forms) with an explicit, written question — "do you accept and support live futures trading accounts
for individuals residing in Rwanda?" — is the only way to convert this from a reasonable hypothesis into an
established fact for any candidate. This is flagged as an action item requiring the owner (account-opening
correspondence is not something this research process should fabricate or assume an answer to). Interactive
Brokers' own country list should also be checked directly in a browser (the automated 403 may simply be
bot-blocking, not a genuine access restriction) before it is either promoted to §2 or dropped.

**§4a adds a second, independent action item, of a different kind**: whether Rwandan law itself permits and
governs opening/funding a foreign futures account is a legal question, not a broker-policy question — this
research process's reasoned interpretation (§4a) is favorable but explicitly not a substitute for qualified
local legal or compliance advice. This should be pursued in parallel with, not instead of, the broker-contact
step above, before any account is actually opened.

**research_completed remains `false`** in `config/project_config.yaml` — this is now a third evidence-
gathering pass, still not a completed Phase 11. Confirmed, directly from each broker's own current pages, MNQ
day-trading margin and commission for AMP ($100 margin / $0.42 per side all-in) and Optimus ($100 margin /
$0.25 per side), and MNQ day margin for Ironbeam ($50, from Ironbeam's own margins page). **Ironbeam's
commission gap is now precisely characterized, not just unresolved**: confirmed directly from Ironbeam's own
knowledge base that it does not publish a fixed rate at all (individually quoted by volume/risk/leverage) —
a $0.39/side figure exists only via a competitor's comparison page, not Ironbeam itself. This means Ironbeam's
exact cost cannot be pinned down by further web research at all (not merely "hard to find") — a live quote
call is the only path, folding naturally into the same direct-outreach step already needed for Rwanda
verification. The single blocking fact for a final selection remains Rwanda acceptance, an open question for
four candidates (AMP, Ironbeam, Optimus, IB), pending the owner's direct outreach.
