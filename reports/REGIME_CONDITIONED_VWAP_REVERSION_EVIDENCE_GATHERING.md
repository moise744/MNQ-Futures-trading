# Evidence-Gathering: Daily ADX Regime Gating VWAP-Deviation Reversion — Clean, Wrong-Signed Null

**Owner-directed multi-timeframe research design, fourth pass**: daily ADX trend/chop regime (same
infrastructure as the ORB/momentum regime tests) gating a **third, distinct** intraday mechanism —
VWAP-deviation reversion, already tested unconditionally as Phase 5 Hypothesis L and cleanly falsified (zero
horizons even nominally significant). Distinct theoretical prediction from the earlier trend-following
regime tests: as a mean-reversion mechanism, VWAP reversion should theoretically work *better* in choppy
regimes and *worse* in trends — the opposite direction from what was tested for ORB/momentum.

## 1. Construction

Reused Hypothesis L's own exact pre-registered signal construction (session VWAP deviation exceeding 0.5×
prior-day ATR(20), fresh threshold crossing only, 30-minute session warmup exclusion) — for direct
methodological consistency, only adding the ADX regime gate (daily ADX, lagged 1 day, standard thresholds,
matching the ORB/momentum tests exactly). Focused on the single cleanest horizon from Hypothesis L's own four
(30min) rather than re-sweeping all four again.

## 2. Results

**Unconditional** (consistency check): n=3625, mean=+0.345pt, p=0.686 — matches Hypothesis L's own original
30-minute result (+0.353pt, p=0.699) closely, confirming the construction is faithful.

**Trending regime (ADX>25)** — theory predicts *worse* reversion performance: n=1523, mean=**+1.165pt**,
p=0.409 — not significant, and if anything positive (wrong direction for the theory, though not significant).

**Choppy regime (ADX<20)** — theory predicts *better* reversion performance: n=1357, mean=**−0.563pt**,
p=0.909 — not significant, and negative (also wrong direction for the theory).

**Direct difference (choppy minus trending, the actual regime-conditioning claim)**: −1.728pt, p=0.577,
CI=[−6.16, +3.53] — **null and wrong-signed**: a positive difference would support the theory; instead
choppy underperforms trending, though not significantly.

**Choppy-regime breakdown by year**: no year individually significant (2020 p=0.21, 2021 p=0.44, 2022
p=0.08, 2023 p=0.05 — two borderline but neither crossing 0.05, and signs alternate: 2020 positive, 2021/2022
negative, 2023 positive), no coherent pattern.

## 3. Disposition

**Closed. ADX regime conditioning does not rescue VWAP-deviation reversion either, and the point estimates go
the theoretically wrong direction in both regime halves** (though neither reaches significance). This
completes a 2×3 grid this session: two regime dimensions (ADX trend-strength, VIX volatility-magnitude) ×
three intraday mechanisms (ORB breakout, half-hour momentum, VWAP reversion) — six regime-conditioning
combinations for the two mechanisms tested against both regimes, plus this third mechanism tested against ADX
— all clean nulls, several wrong-signed relative to their own motivating theory. No variant-budget cost.
