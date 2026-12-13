# FX Macro Nowcasting Program — First Hard-Data Pilot: Germany's Industrial Production Index

**RESEARCH_RULES.md Part I. Discovery-phase exploratory screen — NOT a pre-registered hypothesis, NOT a formal test.**
Every EUR-area candidate this program has characterized so far — Germany's ifo, France's INSEE, Italy's
ISTAT, Spain's and the Netherlands' own Eurostat-sourced series — is a **business-confidence survey**: opinion
data, not measured economic activity. This tests something genuinely different: Germany's own actual
**Industrial Production Index** (Destatis, via Eurostat's harmonized `sts_inpr_m` series) — real, measured
manufacturing output, from a primary government statistical agency.

## Mechanism (Part I §13's causal graph)

German industrial production is a direct, measured signal of the euro area's largest manufacturing economy's
own actual output — distinct from sentiment surveys, which measure what businesses *say* about conditions,
not what they *produced*. A production surprise represents genuinely new information about real economic
activity, not opinion. Chain: factory-floor output → Destatis's own monthly compilation → the production
release → a hard confirmation (or contradiction) of what the already-well-watched survey data implied →
market reassessment → EUR/USD.

## Publication lag — verified directly, genuinely slower than every survey-based candidate

**Verified via a dated Destatis press release** (`destatis.de/EN/Press/2026/08/PE26_279_421.html`): "Production
in June 2026" published **7 August 2026** — a **38-day lag** from month-end (June 30). This is materially
**slower** than every survey-based EUR-area candidate this program has found (all 0–18 days) — a genuine,
disclosed trade-off: real, hard, primary data, but not an early-observation advantage in the same league as
ifo/INSEE/ISTAT. The candidate's own interest is not earliness but mechanism diversity — testing whether a
fundamentally different data *type* behaves differently from the survey family already tested five ways.

## Data source — confirmed free, current, primary

Eurostat's own `sts_inpr_m` ("Production in industry — monthly data"), queried directly (`geo=DE`,
`indic_bt=PRD`, `nace_r2=B-D`, `s_adj=SCA`, `unit=I21`) — 402 monthly observations, January 1993 through June
2026, "updated" timestamp same-day as this session. Cached at `data/eur_germany_ifo/
eurostat_germany_industrial_production.json`. EUR/USD price data already fully owned.

## Construction

`scripts/eurusd_germany_industrial_production_evidence_gathering.py`. Month-over-month percent change in the
index, lookahead-safe expanding-window z-scored (24-month minimum history), gated by the verified 38-day
publish lag. Dev block 2008-01 to 2018-12 (n=132); validation 2019-01 to 2026-06 (n=89-90). Predicted sign:
positive.

## Result — a genuinely different, clean, honest null

| Block | Horizon | r | Sign | p |
|---|---|---|---|---|
| Dev | 1d | -0.0777 | wrong | 0.434 |
| Dev | 5d | -0.0902 | wrong | 0.224 |
| Dev | 10d | -0.0986 | wrong | 0.332 |
| Dev | 20d | -0.0515 | wrong | 0.502 |
| Val | 1d | -0.0510 | wrong | 0.391 |
| Val | 5d | +0.0620 | correct | 0.475 |
| Val | 10d | -0.0118 | wrong | 0.884 |
| Val | 20d | +0.0228 | correct | 0.884 |

**The development block is entirely wrong-signed (4 of 4 horizons)** — a materially different shape than
every survey-based candidate this program has tested, which consistently leaned correctly signed even when
falling short of significance. Validation is mixed (2 wrong, 2 correct), none significant anywhere.

## Honest interpretation

**A clean, unambiguous null, distinct in character from the survey-based accumulation thread's own
sign-consistent-but-statistically-short pattern.** This is genuinely informative: it is not simply "the same
weak signal found again" — hard production data behaves differently (and not favorably) from confidence
surveys in this specific construction. Two live, undecided explanations, neither tested further here: (1) the
slower 38-day lag means this information may already be substantially anticipated by the faster survey data
this program has already found EUR/USD does not clearly react to either, compounding the staleness; (2) the
mechanism itself (hard output vs. sentiment) may simply carry less currency-relevant signal at the monthly
frequency tested, independent of speed. **Not escalated, not chased with a different construction in this
session** (Part II §15).

## Next steps

- This specific candidate (German industrial production, this construction) is closed for now.
- The same Eurostat `sts_inpr_m` dataset could, in principle, be queried for France/Italy/Spain/Netherlands
  too, extending the hard-data comparison — not attempted here, and only worth pursuing with a fresh,
  specific reason given this first result's own clean null.
- This closes out the "genuinely different data type" angle named in this session's own status summary — the
  program has now tried survey sentiment (extensively) and hard production data (once, cleanly null) for the
  EUR area; trade/customs data (attempted for CAD, CHF, JPY) and labor-market data (USD's own ICSA) remain the
  other data-type families already explored elsewhere in the program.
