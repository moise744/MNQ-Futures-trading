# EDLH1 freeze + pre-declared S2 sign check (written 2026-10-02, BEFORE computing on 2026)

**Rule (frozen):**
- m = MNQ RTH open → 15:00 close (bp).
- Event if |m| / mean(|m| over the prior 20 sessions) > the 90th percentile of that ratio over the prior 250 sessions (causal).
- Trade in sign(m) at the 15:00 bar close, exit at the 15:59 close. Cost 1.5 pt. No stop.

**Status:** PROMISING / UNRESOLVED (MECHANISM UNRESOLVED, VALIDATION PENDING).
- Two-era discovery family size 2 (fade/continue), plus mechanism diagnostics v23.67-70.
- Anomaly rule: two sealed confirmations needed.

**S2 (MNQ 2026 Jan-May; the warm-up uses 2025 sessions, which is legitimate history):**
- **sign check only, NOT a confirmation** (expected about 10 events);
- reported as mean net pt, the count of winners and the events themselves.
- S2 is USED for EDLH afterwards. Confirmation requires S1 forward data.


## S2 SIGN CHECK (run once, 2026-10-02, `scripts/edlh1_s2_signcheck.py`): sign NOT consistent
- 10 events in 2026 Jan-May: mean net **-17.1 pt**, 5/10 winners, total -$341.
- Down-day events (the strong side in discovery): -130.2, +142.0, -7.2, +29.8, -24.2, -225.0, i.e. mixed.
- Not a confirmation either way (n=10, sd about 100 pt). But the one fresh look points the wrong way. Combined with the fragility (v23.66) and the unresolved mechanism, EDLH is downgraded to **MARGINAL**. S2 is now USED for EDLH. Only S1 (forward data) could revive it.
