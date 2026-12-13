# XAU/USD Phase 7 — H43/H46 Volatility-Scaled Position Sizing: Does It Resolve the DSR Tension?

**Status: pre-registered, frozen before any result is computed.** Owner-directed follow-up: push the
breakeven-inflation candidate further rather than searching for a new one. This is Stage 2 execution-layer
engineering (RESEARCH_RULES.md 0.2/0.14) on an already-established relationship — not a new claim about whether the
relationship exists (settled by H43/H46/CPCV), but a test of whether a standard, independently-motivated
risk-management technique changes the realized Sharpe enough to matter for DSR.

## 1. Why this, and why it is not p-hacking

H46's own diagnosis: the correlation and cost-check are both strong, but the realized Sharpe of an
equal-size-every-day strategy is modest because gold's own return volatility varies substantially across the
qualifying (large-breakeven-move) days — some of that daily variance is unrelated market noise diluting the
Sharpe of a fixed-size position. **Inverse-volatility position scaling (sizing each trade down when recent
realized volatility is elevated, up when it is low) is a standard, textbook risk-management technique**,
independently motivated by portfolio-construction theory, not invented or tuned to make this specific candidate
look better — the same logic already applied throughout finance for any strategy with time-varying return
volatility. Testing it here answers a different question than H45 did: H45 asked "does searching for a
different *entry threshold* improve the result" (an adaptive search, correctly rejected); this asks "does a
standard *position-sizing* technique, applied without any threshold search, change the risk-adjusted outcome."

## 2. Construction, fixed in advance

- **Data**: the same combined 2008–2022 period and fixed 0.0200 threshold used throughout H43→H46→CPCV.
- **`realized_vol[t]`** = trailing 20-day standard deviation of gold's own daily returns, computed causally (as
  of the day before each signal day — no lookahead).
- **`vol_scaled_return[t]`** = `signed_return[t] × (target_vol / realized_vol[t])`, where `target_vol` is fixed
  as the **sample's own overall mean realized_vol** (a natural, non-arbitrary normalization constant — scales
  the *average* trade to unit exposure, not chosen to maximize any outcome).
- No threshold changed, no new conditioning variable, no new sample — purely a position-sizing transform on the
  exact same qualifying days already tested.

## 3. What is reported

Sharpe ratio and DSR on `vol_scaled_return`, computed the same way as every other DSR check this session,
compared directly against H46's own unscaled Sharpe (0.0897, DSR≈0). **No new pass/fail decision rule** — this
is a diagnostic answering a specific question (does vol-scaling change the DSR outcome), not a new hypothesis
test with its own SUPPORTED/NOT SUPPORTED framing.

## 4. Variant budget

XAU/USD trial 47 of the 50-trial budget (4 remaining before this trial; 3 after) — logged as a genuine trial
since it produces a new return series and a new DSR computation, unlike the CPCV diagnostic which reused
existing computations without a new logged series.
