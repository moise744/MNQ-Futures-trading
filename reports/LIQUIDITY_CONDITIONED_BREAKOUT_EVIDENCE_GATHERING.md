# Evidence-Gathering: Liquidity-Conditioned Intraday Breakout Reliability — Directionally Suggestive, Not Significant

**Not a pre-registered hypothesis test.** A genuinely new candidate (confirmed via grep — only passing mentions
in reading notes, no actual prior test) — conditions an ordinary 60-minute breakout signal's reliability on
whether it fires during MNQ's thinnest-liquidity window (US lunch, ~12:00-13:00 ET) versus its highest-liquidity
windows (open/close), rather than on a feature of the breakout itself.

## 1. Sanity check and construction

Confirmed the U-shaped intraday volume pattern in this project's own data before using it as a conditioning
variable: mean volume peaks at 2,347–2,725/min during 9-11 ET (cash open), dips to 1,246–1,353/min during
12-13 ET (lunch), and falls sharply after 16 ET (close). A real, if modest, liquidity dip — not dramatic, but
directionally as expected.

## 2. Results

**Check 1**: nothing significant at any horizon for either window — 30m/60m/120m all p>0.25. **Directionally
consistent with the mechanism, though**: low-liquidity breakouts lean negative (reversal, −0.33 to −1.07 pts
across horizons) while high-liquidity breakouts lean positive (continuation, +0.04 to +1.60 pts) — the correct
relative direction, just not remotely significant.

**Check 2 (regime breakdown, low-liquidity, 60m)**: inconsistent — 2020 positive, 2021/2022 near-zero, 2023
significantly negative (p=0.0001, in the predicted direction) but the other three years don't corroborate it.

## 3. Disposition

**Closed at the Discovery stage.** A directionally-suggestive but statistically unsupported result — reported
honestly as such rather than either oversold or dismissed. No variant-budget cost.
