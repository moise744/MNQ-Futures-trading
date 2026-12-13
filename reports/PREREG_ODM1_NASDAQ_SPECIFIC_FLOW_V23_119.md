# PREREG v23.119: ODM1 mechanism test, Nasdaq-specific opening flow (§17 stage E)

**Written 2026-10-14, before running.**

**Mechanism claim:** ODM1 continuation is Nasdaq-specific (it fails on the S&P and on single stocks, v23.106). If it comes from Nasdaq-specific opening flow, it should be **stronger when the Nasdaq's first-5-minute move is not just the whole market moving**.

## Measure
On frozen ODM1 days (era B, MNQ 2020-25; S&P CFD for R):
- M = MNQ 09:30 → 09:34;
- R = M − the S&P CFD return over the same 5 minutes.

**Groups:**
- **ALIGNED:** sign(R) = sign(M). The Nasdaq leads in its own direction: Nasdaq-specific flow.
- **MARKET:** sign(R) ≠ sign(M). The S&P moved as much or more: market-wide flow.

**Outcome:** the ODM1 trade (09:35 → 15:59), net 1.5 pt.

## Prediction and pass
- ALIGNED mean > MARKET mean, with a one-sided Welch test p < .05.
- The same ordering in both halves (2020-22, 2023-25).

**Falsification:** MARKET ≥ ALIGNED → the Nasdaq-specific-flow explanation is not supported.

The NQES1 frozen rule is not changed. This is a mechanism test for ODM1, not a new trading rule. Any filter idea that comes from it goes to forward data only.

**No rescue.**
