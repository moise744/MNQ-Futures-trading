"""FX Macro Nowcasting Program -- the first genuinely DIRECTIONAL
(signed-surprise) test this program has ever run, directly addressing the
second untested angle named in the Sessions 1-9 synthesis (`reports/
FXGOLD_MACRO_NOWCASTING_PROGRAM_SESSION1-9_SYNTHESIS.md`): every prior
release-reaction test (JPY Session 3, Germany/France Sessions 6/9) asked
whether |2-day reaction| is ELEVATED on release days -- a magnitude,
direction-blind construction that cannot distinguish "the market moved a
lot" from "the market moved the way the surprise implied." This tests Part
I Sec 5.5's own "consensus/surprise problem" directly: does the SIGNED
surprise (actual minus consensus, not the raw print) predict the SIGNED
subsequent EUR/USD return?

Budget-free Discovery-phase screen -- NOT a pre-registered hypothesis, no
variant budget consumed.

DISCLOSED DATA LIMITATION, up front: no single archive of historical
consensus/forecast figures was found (unlike actual-value archives).
Sixteen release dates were individually verified from dated FXStreet/
investingLive news headlines, each explicitly stating both the actual
print and the market consensus figure at the time -- a still-modest
sample, and, critically, ALL SIXTEEN ARE POST-OCTOBER-2024, deliberately
excluding several earlier dated headlines found during the same search
pass. This exclusion is disclosed, not silent: the ifo Institute rebased and
recalibrated the entire Business Climate series in October 2024 (base year
2000 -> 2005, confirmed via search), meaning pre-rebase print/consensus
levels are NOT on the same scale as post-rebase ones -- mixing them would
corrupt any surprise-magnitude comparison. Restricting to a single,
internally consistent regime costs sample size but avoids that error.

Mechanism, named loser (Part II Sec II.6): a positive surprise (actual
print beats consensus) is genuinely new information the market did not
already have -- traders and algorithms positioned on the pre-release
consensus are forced to reprice EUR/USD in the surprise's own direction;
slower, consensus-anchored participants are the structurally slow-to-
adjust counterparty. Predicted sign: POSITIVE (positive surprise -> EUR/
USD rises).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "eurusd"
CALENDAR_CSV = "data/eur_germany_ifo/ifo_surprise_calendar_confirmed.csv"
BLOCK_SIZE = 2
HORIZONS_DAYS = [1, 2, 5]


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def forward_return_from_release(daily: pd.DataFrame, release_dates: pd.Series, horizon_days: int) -> list:
    """Forward return from the release day's own OPEN (the release happens
    at 10:00 CET, well before the EUR/USD session's own own close, so the
    same day's open-to-close-plus-horizon captures the reaction)."""
    dates = daily["date_only"].tolist()
    opens = daily["open"].to_numpy()
    closes = daily["close"].to_numpy()
    n = len(daily)
    results = []
    for rdate in release_dates:
        rts = pd.Timestamp(rdate).normalize()
        idx = None
        for i, d in enumerate(dates):
            if pd.Timestamp(d).normalize() >= rts:
                idx = i
                break
        if idx is None or idx + horizon_days >= n:
            results.append(np.nan)
            continue
        ret = np.log(closes[idx + horizon_days]) - np.log(opens[idx])
        results.append(ret)
    return results


def main():
    cal = pd.read_csv(CALENDAR_CSV)
    cal["release_date"] = pd.to_datetime(cal["release_date"])
    print(f"Confirmed ifo surprise calendar: {len(cal)} dates, all POST-REBASE (Oct 2024 onward), "
          f"{cal['release_date'].min().date()} .. {cal['release_date'].max().date()}")
    print("DISCLOSED: a still-modest sample -- Discovery-phase only, no significance claim implied "
          "by a small-n result either way.\n")
    print(cal[["release_date", "actual", "consensus", "surprise"]].to_string(index=False))

    daily = build_daily("2024-01-01", "2026-08-31")
    xs = cal["surprise"].to_numpy()

    print(f"\n{'=' * 78}\nSigned surprise vs signed forward EUR/USD return\n{'=' * 78}")
    for h in HORIZONS_DAYS:
        fwd = forward_return_from_release(daily, cal["release_date"], h)
        paired = [(x, y) for x, y in zip(xs, fwd) if not np.isnan(y)]
        if len(paired) < 5:
            print(f"  horizon={h}d: too few paired obs (n={len(paired)}), skipping")
            continue
        xp = [p[0] for p in paired]
        yp = [p[1] for p in paired]
        res = block_bootstrap_correlation(xp, yp, block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0)
        sign_note = "correctly-signed(+)" if res.point_estimate > 0 else "WRONG-signed(-)"
        # Also report simple sign-agreement rate as a second, non-parametric view given the tiny sample.
        sign_agree = sum(1 for x, y in paired if (x > 0) == (y > 0)) / len(paired)
        print(f"  horizon={h}d: n={len(paired)}, r={res.point_estimate:+.4f} [{sign_note}], "
              f"p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}], "
              f"sign-agreement={sign_agree:.2f} ({int(sign_agree*len(paired))}/{len(paired)})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: POSITIVE (positive ifo surprise -> EUR/USD rises). The FIRST genuinely directional")
    print("(signed-surprise, not magnitude) test this program has run, on a still-modest, single-regime,")
    print("individually-verified sample -- a real construction pilot, not yet a claim of statistical proof")
    print("either way given the sample size.")


if __name__ == "__main__":
    main()
