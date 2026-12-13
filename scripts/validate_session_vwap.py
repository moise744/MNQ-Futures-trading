"""Boundary-case validation for engine/features/session_vwap.py, run BEFORE
this module is trusted by any Phase 5 test (per this project's own
"verify via boundary case" discipline). Synthetic data only -- checks the
23:00 UTC session-reset boundary and a hand-computed VWAP value."""
import numpy as np
import pandas as pd

from engine.features.session_vwap import session_cumulative_vwap, session_id


def main():
    # Six bars straddling one 23:00 UTC boundary: 22:58, 22:59 (session A),
    # 23:00, 23:01, 23:02 (session B), then next day's 22:59 (still session B).
    idx = pd.DatetimeIndex([
        "2023-06-01 22:58:00", "2023-06-01 22:59:00",
        "2023-06-01 23:00:00", "2023-06-01 23:01:00", "2023-06-01 23:02:00",
        "2023-06-02 22:59:00",
    ], tz="UTC")
    high = pd.Series([100.0, 101.0, 200.0, 202.0, 204.0, 210.0], index=idx)
    low = pd.Series([98.0, 99.0, 198.0, 200.0, 202.0, 208.0], index=idx)
    close = pd.Series([99.0, 100.0, 199.0, 201.0, 203.0, 209.0], index=idx)
    volume = pd.Series([10.0, 10.0, 5.0, 5.0, 5.0, 5.0], index=idx)

    sid = session_id(idx)
    print("Session ids:", list(sid.values))
    assert sid.iloc[0] == sid.iloc[1], "22:58 and 22:59 must share a session"
    assert sid.iloc[1] != sid.iloc[2], "22:59 and 23:00 must be different sessions (boundary)"
    assert sid.iloc[2] == sid.iloc[3] == sid.iloc[4] == sid.iloc[5], \
        "23:00 through next day's 22:59 must all share the session that started at 23:00"
    print("PASS: session boundary falls exactly at 23:00 UTC, and holds across a full day.")

    vwap = session_cumulative_vwap(high, low, close, volume)

    # Hand-computed check for session A (bars 0-1):
    tp0 = (100.0 + 98.0 + 99.0) / 3.0
    tp1 = (101.0 + 99.0 + 100.0) / 3.0
    expected_vwap0 = tp0
    expected_vwap1 = (tp0 * 10.0 + tp1 * 10.0) / (10.0 + 10.0)
    assert abs(vwap.iloc[0] - expected_vwap0) < 1e-9
    assert abs(vwap.iloc[1] - expected_vwap1) < 1e-9
    print(f"PASS: session A cumulative VWAP matches hand computation "
          f"(bar0={vwap.iloc[0]:.6f}, bar1={vwap.iloc[1]:.6f}).")

    # Session B must RESET -- bar index 2 (23:00) VWAP must equal its own
    # typical price alone, NOT include session A's cumulative sums.
    tp2 = (200.0 + 198.0 + 199.0) / 3.0
    assert abs(vwap.iloc[2] - tp2) < 1e-9, \
        f"Session B did not reset: got {vwap.iloc[2]}, expected {tp2} (own typical price only)"
    print(f"PASS: session B correctly resets at 23:00 UTC (bar2 VWAP={vwap.iloc[2]:.6f} == own typical price).")

    # Session B's last bar (next day 22:59) must still be cumulative over ALL
    # of session B's bars (2,3,4,5), not just bar 5 alone -- confirms the
    # reset persists correctly across a full day boundary, not just at the
    # first bar.
    tp3 = (202.0 + 200.0 + 201.0) / 3.0
    tp4 = (204.0 + 202.0 + 203.0) / 3.0
    tp5 = (210.0 + 208.0 + 209.0) / 3.0
    num = tp2 * 5.0 + tp3 * 5.0 + tp4 * 5.0 + tp5 * 5.0
    den = 5.0 * 4
    expected_last = num / den
    assert abs(vwap.iloc[5] - expected_last) < 1e-9, \
        f"Session B's cumulative VWAP at its last bar is wrong: got {vwap.iloc[5]}, expected {expected_last}"
    print(f"PASS: session B's cumulative VWAP correctly accumulates across the full day "
          f"(last bar={vwap.iloc[5]:.6f}).")

    print("\nALL BOUNDARY CHECKS PASSED.")


if __name__ == "__main__":
    main()
