# PRE-REGISTRATION v24.16 (hunt loop #4): ODM1-T asymmetry levers (time stop, wider trail on big winners), Databento only

Written 2026-11-05, before any number. Owner: "higher return when we are right, lose less when wrong; research very well".

**Novelty check (done):** the ODM1 exit/management family already has about 60 trials (v23.115 21 exits; v23.132 12 trail styles; v23.134 10 levers incl. time tightening and the open-structure stop; v23.171 12 small-stop/breakeven/trail cells; v23.183-v23.192 protected adds; v23.200 pullback entries; v23.172 options). **Not yet tested:** a conditional time stop ("not in profit after N minutes → exit") and widening the trail after a large open profit. They are tested here. The family size for DSR becomes about 64.

**Frozen base:** ODM1-T (TOP days from `odm1t_mid_tier.tiers`; entry at the 09:35 open; stop 1R = 0.25 × ADR20; trail 1R behind the best close; exit 15:59; stop-first; 1.5 pt cost). Boundary: 444 trades, +0.1355R.

**Levers (one change each, plus one combination):**
- **TS30:** at the close of the 30th minute after entry (10:04 bar), if that close is not above the entry (in the trade's direction), exit at the next bar's open.
- **TS60:** the same at the 60th minute (10:34 bar).
- **WIDEN:** once the best close reaches entry + 2R, the trail distance becomes 1.5R (instead of 1R) for the rest of the trade.
- **TS30+WIDEN:** both.

**Pass bar per lever (all must hold):**
1. In 2020-22 AND in 2023-25: total R ≥ the base's, AND per-trade Sharpe ≥ the base's.
2. Pooled 2020-25 paired bootstrap (10,000 resamples of trades) of the mean R difference: one-sided p < .05, Holm over the 4 levers.
3. Intended asymmetry: TS levers reduce the average losing trade (R); WIDEN raises the average winning trade.

**Also reported:** win rate, average win / loss, worst trade, max drawdown (R), longest losing streak, year by year, and 2026 Jan-May (descriptive, as the ODM1 family touched 2026 earlier).

**No rescue:** no other minute or R threshold is tried if these fail. Any pass is forward-only (demo shadow) because the family has many trials.
