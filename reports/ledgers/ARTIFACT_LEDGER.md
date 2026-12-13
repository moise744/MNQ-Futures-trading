# Artifact ledger (created v23.0, 2026-09-30)

An artifact is a result caused by a data or method error. It is not a failed hypothesis. Each entry keeps its lesson, which is now a standing check.

| ID / item | Type | What happened | Standing check |
|---|---|---|---|
| XAUUSD_ARLB1 (v22.373) | Lookahead (session-date alignment) | Same-UTC-date Tokyo fragment occurs AFTER London bars; corrected construction shows no effect | Tokyo(D-1) offset for any XAU Tokyo+London same-date build |
| JJJ / H47 (v15 era) | Pooled-P&L overlap | Overlapping positions pooled as daily P&L inflated results | Check signal density before pooling daily P&L |
| MNQ_SMBR1 (v22.100) | Execution lookahead | Live decision needed information not available at entry | Live-parity test before any claim |
| Bar i+1 leakage in reused infrastructure | Feature leakage | A too-clean p<0.0001 traced to bar i+1 | Verify reused infrastructure's causality |
| Forward-scan measured from the trigger bar | Label leakage | Quick confirmation manufactured tautological results | Measure forward windows from the CONFIRMATION bar |
| merge_asof + positional shift (FX_H30) | Ordering bug | Same-day rows reordered, corrupting lookups | Stable sort key |
| Lagged external series (FX_H33) | Spurious lag | Negative lag-1 autocorrelation + contemporaneous correlation | Check both before trusting a lag |
| Whole-block quantile thresholds (MDEHV1, CAA1 pre-v22.227) | Threshold lookahead | Thresholds computed with the whole block | Causal expanding/rolling thresholds only |
| Intraday exit simulator (v22.486) | Execution | Stops filled at the stop price after the market had gapped through | Fill at the worse of stop and bar open/close |
| Yahoo NQ=F data (v22.498-499) | Data quality | Roll seams, NQ≠MNQ, approximate volume | Owner ban: never used as evidence |
| Nasdaq-100 CFD after 16:00 (v22.530) | Data coverage | 84.5% flat minutes after the cash close made an after-hours test meaningless | Check activity/coverage in the tested window before running |
| v22.517 table p-values | Reporting | p tested gross ≠ 0, not net > 0; subset drawn from a different sampling | Profitability p-values on NET returns, on the frozen rule itself |
| Late-binding closure (v22.523 EARN diligence) | Code | Lambdas captured the last loop value | Bind loop variables explicitly; sanity-check n |
| Frankfurt = London open (v22.516) | Design | Two "opens" were the same instant | Convert all session times before counting tests |
| Idiosyncratic residual containing the target (v22.531 NVDA, v23.1 AAPL) | Construction confound | u = r_stock - beta*r_MNQ embeds MNQ's own same-minute move, so "stock shock" signals partly select large opposite MNQ moves | Build cross-market shocks independent of the target's own contemporaneous return |
| TTTTTT trans-date keying (checked v23.45) | Form 4 filed after the transaction (lag median 2 days) -> potential lookahead | **Checked: NOT an artifact** (filing-date PIT rebuild: DEV +0.194, VAL +0.296, both p < .0001) | Standing check: key insider data by FILING_DATE, usable from the next day |
| v23.122 | Frozen Dukascopy CFD quotes (≤ 2 distinct RTH closes) in era A: 6-9% of 2012-13 sessions, about 1%/yr after | Data artifact (stale quotes passing a minute-existence check) | NQES1 era test (pair turned outright on frozen-leg days); mild zero-dilution in single-leg S3 tests | Standing check: require ≥ 50 distinct RTH closes per leg per session in every CFD test | NQES1 corrected: +3.27 bp, p .029 (post-hoc correction, weaker evidence) |
| ML-002 first run (2026-11-04) | Lookahead (index wrap) | `c[dec - 30]` with dec = 29 read `c[-1]`, i.e. that session's 15:59 close, so the 09:59 MOM30/REV30 side knew the day's end. It produced a fake REV30 $120 result (+0.39R, 89% winning months, both directions) | **Standing check: any negative index into a session array must be guarded (`max(i - n, 0)` or an explicit window start); a too-clean, both-directions result is a lookahead suspect first.** Fixed; rerun logged; bad log kept as `reports/ml/out/ml001_002_ARTIFACT_lookahead.log` |
| OPT-4 price-ratio calibration (2026-12-11) | Applying one day's ask / Black-Scholes price ratio (far-OTM, exponentially sensitive to vol) to years of history | Fake positive EV in every cell with ratio < 1 | Calibrate in implied-vol terms (break-even vol vs market ask-implied vol), never by transferring a price ratio |
