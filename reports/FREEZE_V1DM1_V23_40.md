# V1DM1 freeze + one-shot S2 confirmation (written 2026-10-02, BEFORE computing anything on 2026)

**Candidate V1DM1 (magnitude, Question A only, never a direction claim).**
- R = ln(VIX1D close(d−1) / VIX close(d−1)) predicts MNQ's RTH range(d) / its causal 20-day mean range, beyond VIX itself.
- Data layer: OHLC + options (CBOE VIX1D, FRED VIXCLS).

**Discovery (2023-04-25..2025-12, inspected):**
- n=667, Spearman +0.262;
- HAC coefficient on R controlling for VIX +0.115/SD, p < .0001;
- halves +0.29 / +0.24.
- Family of 3 (v23.40).

**Mechanism (credible, not an anomaly):** 0DTE option prices are the market's own forecast of today's move. A rich 0DTE price relative to 30-day vol signals an expected event or flow today.

**S2 test (MNQ 2026 Jan-May; minute bars built from the MBO feed, used strictly as OHLCV; never computed on for this family).**
- Statistic: one-sided Spearman(R, range/ATR) > 0, α .05.
- Also reported: the HAC coefficient beyond VIX.
- Power ≈ 85% (rho .26, n≈100).
- PASS → SUPPORTED (magnitude, Level 2 pending the robustness battery). FAIL → REJECTED.
- S2 is USED for this family either way.

**Use if supported:** a volatility/sizing input (e.g. stop width and position size for CAA1/D2N, or skipping trades), never a directional signal.


## S2 RESULT (run once, 2026-10-02, `scripts/v1dm1_confirm_s2.py`): FAIL -> **REJECTED**
- 102 sessions (2026-01-02..2026-05-29). Spearman **+0.127** (one-sided p .10); HAC beyond VIX +0.047/SD (p .26).
- The sign is right but the effect is about half its discovery size and not significant. As pre-specified, FAIL -> REJECTED; S2 is now USED for this family.
- Note: the one-day option-implied ratio adds little range information beyond VIX out of sample. Not a sizing input.
