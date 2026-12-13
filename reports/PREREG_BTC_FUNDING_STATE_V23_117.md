# PREREG v23.117: Bitcoin perpetual funding rate (leveraged-crowd state) → next MNQ RTH session

**Written 2026-10-14, before fetching any funding data.**

## Information layer (new)
Binance BTCUSDT perpetual funding rates, settled every 8 hours (00:00 / 08:00 / 16:00 UTC).

**Point in time:**
- Each rate is final and public at its settlement time.
- The state for session d uses the three settlements before 09:30 New York time on day d: 16:00 UTC on d−1, 00:00 UTC on d and 08:00 UTC on d. All are earlier than 09:30 ET in every season.

**Why it could matter:**
- High funding = crowded leveraged longs = retail risk appetite at an extreme. Contrarian reading: equities underperform afterwards; low or negative funding means the reverse.
- New for MNQ. Earlier BTC tests used prices only: the weekend move (v23.29) and minute shocks (v23.39), both NULL.

## Signal
- F = mean of the three settlements.
- z = (F − the mean of the prior 60 sessions' F) / the sd of the prior 60 sessions' F. Causal.

## Tests (family of 2, Holm)
- **T1:** Spearman rho(z, MNQ RTH return 09:30 open → 15:59 close) < 0. One-sided.
- **T2 (trade):**
  - z above the causal top tercile (prior 250 sessions) → short;
  - z below the bottom tercile → long;
  - open → close, cost 1.5 pt.

**Pass (each test):**
- same sign in both halves (2020-22, 2023-25);
- Holm one-sided p < .05;
- T2: net > 0 in both halves and above the random-direction 95th percentile.

**Confound check (reported, not a gate):** HAC regression of the RTH return on z plus BTC's own prior-24h return and MNQ's prior RTH return.

## Data limits
- **Era:** one era only (perpetual funding starts in late 2019), so there is no independent-era test. A pass would be EXPLORATORY.
- **Sealed:** the 2026 funding data is not fetched; S2 stays clean for a frozen survivor.

**No rescue.**
