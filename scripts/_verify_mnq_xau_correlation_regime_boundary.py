"""Boundary-case verification for the MNQ-XAU/USD rolling-correlation-regime
construction (RESEARCH_RULES.md v22.415), run BEFORE trusting any real-data result,
per this program's own standing verify-via-synthetic-boundary-case discipline.

Checks that `rolling(WINDOW).corr().shift(1)` genuinely excludes day t's own
(MNQ, XAU) return pair from the correlation value assigned to day t -- i.e.
the regime value used to predict day t's own forward outcome is built only
from strictly PRIOR days, never leaking today's own co-movement into today's
own "known-before-session" state.

Construction: a synthetic 30-day series where days 0-23 have MNQ and XAU
returns perfectly positively correlated (xau = mnq), and a single deliberate
anti-correlated OUTLIER is injected at day 24 (xau = -mnq, an extreme
negative co-movement). If a rolling-corr window ever includes day 24's own
pair when computing the regime FOR day 24, day 24's own regime value would
be pulled sharply down/negative. If shift(1) is applied correctly, the
regime value assigned to day 24 must be computed from days 19-23 only (all
positively-correlated) and therefore stay strongly positive; the outlier's
effect should only show up starting at day 25 (once day 24 has entered the
rolling window as a PRIOR day).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

WINDOW = 5


def main():
    n = 30
    rng = np.random.default_rng(0)
    mnq = rng.normal(0, 1, n)
    xau = mnq + rng.normal(0, 0.01, n)  # near-perfectly positively correlated baseline
    xau[24] = -mnq[24]  # deliberate anti-correlated outlier at day 24

    df = pd.DataFrame({"mnq_ret": mnq, "xau_ret": xau})
    df["corr_regime"] = df["mnq_ret"].rolling(WINDOW).corr(df["xau_ret"]).shift(1)

    # Day 24's own regime value must be built from days 19-23 (all baseline-positive),
    # NOT from a window including day 24's own outlier pair.
    val_24 = df.loc[24, "corr_regime"]
    print(f"corr_regime at day 24 (outlier day itself): {val_24:.4f}")
    assert val_24 > 0.9, (
        f"FAIL: day 24's own regime value ({val_24:.4f}) should reflect the baseline-positive "
        "window (days 19-23), not day 24's own outlier -- leakage detected."
    )
    print("  PASS: day 24's own regime value is unaffected by day 24's own (leaked) outlier pair.")

    # Day 25's regime value SHOULD reflect the outlier now that day 24 is a prior day
    # (window = days 20-24, which includes the outlier at day 24).
    val_25 = df.loc[25, "corr_regime"]
    print(f"corr_regime at day 25 (outlier now in the prior window): {val_25:.4f}")
    assert val_25 < val_24, (
        f"FAIL: day 25's own regime value ({val_25:.4f}) should be pulled down by the now-included "
        f"day-24 outlier relative to day 24's own value ({val_24:.4f})."
    )
    print("  PASS: day 25's own regime value correctly reflects the outlier once it is a genuinely prior day.")

    # Day 20-23 (fully baseline window, no outlier in range [15,22] used for day 20's regime
    # which is days 15-19) should all be strongly positive too, confirming the baseline itself
    # is computed correctly before the outlier is anywhere nearby.
    for d in [20, 21, 22, 23]:
        v = df.loc[d, "corr_regime"]
        assert v > 0.9, f"FAIL: baseline day {d} regime ({v:.4f}) should be strongly positive."
    print("  PASS: baseline (pre-outlier) regime values are all strongly positive as expected.")

    print("\nAll boundary checks passed -- the shift(1) rolling-correlation construction is causal.")


if __name__ == "__main__":
    main()
