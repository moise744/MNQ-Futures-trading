# VVIX (VIX-of-VIX) as a next-session MNQ state, beyond VIX (pre-registered 2026-10-02, before computing)

**Why (layer E options, a new series).**
- VVIX (CBOE, from 2006) measures demand for VIX-option protection: tail-hedging pressure.
- It has never been used on this project. The information it adds beyond VIX is the hedging *demand* signal.
- Two readings, named in advance:
  - a hedge-demand spike signals stress that continues (negative next session);
  - a spike marks hedges already bought, i.e. capitulation-like, so a rebound follows (positive).
- Two-sided.

**Data.**
- CBOE VVIX daily history (`data/cboe/vvix_history.csv`, cdn.cboe.com, retrieved 2026-10-02).
- FRED VIXCLS.
- Both first-known after the 16:15 ET close of day d, so used for session d+1 only.

**State (fixed now).**
- dVVIX = ln(VVIX_d / VVIX_{d-1}); dVIX = ln(VIX_d / VIX_{d-1}).
- Primary state = the residual of dVVIX on dVIX, from an OLS fitted on the PRIOR 250 days only (causal): vol-of-vol news beyond VIX's own move.
- Secondary state = the VVIX/VIX ratio, z-scored vs the prior 250 days.

**Outcomes (MNQ 2020-2025 RTH cache):** W0 close(d) → open(d+1); W1 open(d+1) → close(d+1).

**Tests (family of 4, Holm):** {residual, ratio z} × {W0, W1}, Spearman, two-sided, plus HAC slopes.

**Screens:** halves, years, and a trade version (sign set from 2020-22 only, checked on 2023-25) net of 1.5 pt.

**Sealed:** S3 (2012-19 CFD; VVIX and VIX both available) is reserved. S2 is not computed on.


## RESULT (2026-10-02, `scripts/vvix_state_mnq.py`): NULL
- 1,489 sessions.
- VVIX news beyond VIX (residual) -> overnight rho -0.020 (HAC p .05), -> session +0.015 (HAC p .07); both halves tiny, and the session halves flip sign.
- VVIX/VIX ratio z -> overnight -0.017, -> session -0.012.
- Holm 1.0 for all four. Trade versions fail (residual: +0.6 then -15.6; ratio: -3.6 then +3.8).
- S3 not spent.
