# PRE-REGISTRATION EVT-1: does the ODM1 opening-move signal raise the probability of a far close in its direction? (binary / event contracts)

Written 2026-11-05, before any EVT-1 number. Databento MNQ 1-minute RTH bars only (owner rule).

**Instrument motivation:** CME event contracts on Nasdaq-100 futures (ECNQ) pay $100 if the daily settlement is above a strike (call) or at or below it (put), and trade from $1 to $99. A contract priced at about $9 risks $9 to win about $91: the owner's $10-max-loss, large-upside profile. Kalshi and IBKR ForecastEx appear restricted to US residents; CME event contracts are offered through futures brokers (eligibility from Rwanda to be checked).

**Question:** at the 09:35 decision of an ODM1 signal day, is P(15:59 close beyond entry + k·R in the signal's direction) higher than on an average day (with the direction chosen at random)? A market maker pricing from a drift-free distribution would charge the baseline probability; if ODM1 raises it, the cheap far contracts carry an edge.

**Definitions (fixed now):**
- e0 = the 09:35 open; R = 0.25 × ADR20 (ODM1-T's unit, causal); outcome = (15:59 close − e0) × direction / R (15:59 close ≈ the 16:00 ET futures settlement).
- **Signal days:** ODM1 TOP days (frozen, `odm1t_mid_tier.tiers`), direction = the opening move.
- **Baseline:** all valid sessions, both directions pooled (each day counted as a long and as a short), so the baseline has no market drift and no signal.
- Strikes k = 0, 1, 2, 3, 4, 5 R. The ≤ $10 contracts are those with a baseline probability ≤ 9%.

**Economics model:** contract bought at 100 × P_baseline + $1 (half-spread) + $1 fee; pays $100. EV per contract = 100 × P_signal − cost. This **assumes the real market prices the contract at the drift-free baseline**; real ECNQ prices are not owned (Databento sells them; no purchase), so a pass means "the necessary condition holds", not "proven tradable".

**Split:** discovery 2020-2022, validation 2023-2025; 2026 Jan-May descriptive only (the ODM1 family touched 2026).

**Pass bar:** for the cheapest strike with baseline ≤ 9% (and its neighbour one R closer), P_signal − P_baseline > 0 in both halves, a pooled day-level bootstrap one-sided p < .05 (Holm over the 2 strikes), and EV per contract > 0 in both halves.
