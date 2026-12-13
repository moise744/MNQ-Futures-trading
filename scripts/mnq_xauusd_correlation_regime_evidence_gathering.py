"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.415+)
-- Track B, a genuinely fresh MARKET-STATE variable per phase 3 of the
v22.408 research-strategy revision: the state variable itself (not a
directional trigger paired onto an existing candidate) is the primary
object of study, tested for its own informativeness before anything is
layered on top of it (Part I Sec 25's own explicit phase-3 framing).

Given that CLV-specific conditioning work is now reasonably well-sampled
(five closed NULL conditioning/time-dependency attempts, v22.410-414) and
the owner's own v22.385 instruction to prioritize genuinely NEW mechanisms
over repeated conditioning of already-tested candidates, this screen opens
a wholly new state dimension never tested anywhere in this program: the
ROLLING CORRELATION REGIME between MNQ and XAU/USD's own daily returns.

Every prior MNQ-XAU cross-instrument construction in this program has been
an EVENT/TRIGGER test (an extreme move in one predicting a reaction in the
other -- v22.140 "gold extreme move -> MNQ risk-off," NULL; v22.220
"relative-spread reversion," NULL) or a direct replication of one
instrument's own mechanism on the other (e.g. v22.38's CAA1 replication
attempt). None has treated the two instruments' own CO-MOVEMENT regime as
a persistent market STATE in its own right -- whether MNQ and gold have
recently been moving together (a macro-driven, risk-on/risk-off regime) or
independently (an idiosyncratic, instrument-specific regime) -- and asked
whether that state alone carries information about MNQ's own forward
behavior. This is exactly the phase-3 reframing the owner asked for:
"what measurable market CONDITION changes the probability or size of the
next move," not "what pattern predicts it."

Mechanism, named loser (Part II Sec II.6), both directions tested with
equal seriousness:
  Question A (magnitude): a HIGH-|correlation| regime plausibly reflects a
  genuinely macro-driven trading environment (a common risk factor pushing
  both instruments), which could either (a) coincide with elevated realized
  volatility on both (macro shocks are typically larger-magnitude events
  than idiosyncratic noise), or (b) coincide with SMALLER MNQ-specific
  volatility if the macro co-movement is itself a calm, low-dispersion
  regime (e.g. both instruments drifting quietly together) -- neither
  direction assumed in advance.
  Question B (direction): the correlation regime's own SIGN (positive vs.
  negative co-movement) tested directly against MNQ's own forward return,
  both hit-rate/probability and mean-return reported, per the v22.385
  refined objective -- no existing candidate conditioned, no trigger
  event required; the state alone is the predictor.

Construction: daily resolution. MNQ's own full RTH-session (open-to-close)
log return and XAU/USD's own full NY-session (open-to-close) log return,
joined on calendar date (inner join -- both instruments' own already
-established daily infrastructure reused verbatim, no new data source).
corr_regime = a trailing 20-trading-day rolling correlation between the
two daily-return series, computed via `.rolling(20).corr().shift(1)` so
the regime value assigned to day t is built ENTIRELY from days t-20..t-1
-- verified causal against a hand-built synthetic boundary case
(`_verify_mnq_xau_correlation_regime_boundary.py`, all checks pass) before
trusting any real-data result, per this program's own standing discipline.
Question A target = MNQ's own same-day RTH realized volatility (std of
1-minute log returns, the identical target already used for the overnight
-range/volume magnitude classifiers, v22.102/185). Question B target =
MNQ's own same-day full RTH-session return, both P(return > 0) vs. null
0.5 and mean signed return vs. 0 reported.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used; XAU/USD-OHLC ledger, 1/60 used, unaffected). Split-sample
discipline (Part I Sec 10): dev 2020-2022, validation 2023-2025. No
tokyo/london session-label pairing is used anywhere in this construction
(only MNQ's own RTH session and XAU/USD's own NY session), so the v22.373
causal-safety concern for that specific defect class does not apply here.
`MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean
from engine.xauusd_corpus import load_range
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_volume_rth_volatility_evidence_gathering import build_rth_realized_vol
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

CORR_WINDOW = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_mnq_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(open=("open", "first"), close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["mnq_ret"] = np.log(daily["close"]) - np.log(daily["open"])
    return daily[["mnq_ret"]]


def build_xau_daily(ny: pd.DataFrame) -> pd.DataFrame:
    grp = ny.groupby("trade_date")
    daily = grp.agg(open=("open", "first"), close=("close", "last"))
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    daily["xau_ret"] = np.log(daily["close"]) - np.log(daily["open"])
    return daily[["xau_ret"]]


def build_panel(mnq_daily: pd.DataFrame, xau_daily: pd.DataFrame, rth_rv: pd.Series) -> pd.DataFrame:
    panel = mnq_daily.join(xau_daily, how="inner")
    panel["corr_regime"] = panel["mnq_ret"].rolling(CORR_WINDOW).corr(panel["xau_ret"]).shift(1)
    panel["abs_corr"] = panel["corr_regime"].abs()
    panel = panel.join(rth_rv.rename("rth_rv"), how="inner")
    return panel


def run_question_a(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label} -- QUESTION A (magnitude): |corr regime| -> forward MNQ realized vol\n{'=' * 90}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))].dropna()
    lo_thr = block["abs_corr"].quantile(1 / 3)
    hi_thr = block["abs_corr"].quantile(2 / 3)
    low = block[block["abs_corr"] <= lo_thr]
    high = block[block["abs_corr"] >= hi_thr]
    print(f"  n days: {len(block):,}, low-tercile n={len(low):,}, high-tercile n={len(high):,}")
    print(f"  low-tercile |corr| range: [{low['abs_corr'].min():.3f}, {low['abs_corr'].max():.3f}], "
          f"high-tercile: [{high['abs_corr'].min():.3f}, {high['abs_corr'].max():.3f}]")
    print(f"  low-tercile mean RTH realized vol: {low['rth_rv'].mean():.6f}")
    print(f"  high-tercile mean RTH realized vol: {high['rth_rv'].mean():.6f}")
    diff = block_bootstrap_difference(high["rth_rv"].tolist(), low["rth_rv"].tolist(),
                                       block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
    lean = "HIGH |corr| -> LARGER MNQ vol" if diff.point_estimate > 0 else "HIGH |corr| -> SMALLER MNQ vol"
    print(f"  diff (high - low): {diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}] ({lean})")


def run_question_b(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{label} -- QUESTION B (direction): corr-regime SIGN -> MNQ's own forward return")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))].dropna()
    for name, sub in [("POSITIVE-corr regime", block[block["corr_regime"] > 0]),
                       ("NEGATIVE-corr regime", block[block["corr_regime"] < 0])]:
        print(f"  -- {name} (n={len(sub):,}) --")
        if len(sub) < 15:
            print("    too few obs, skipping")
            continue
        up = (sub["mnq_ret"] > 0).astype(int).tolist()
        prob = block_bootstrap_mean(up, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0, null_value=0.5)
        ret = block_bootstrap_mean(sub["mnq_ret"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig_p = "SIGNIFICANT" if prob.p_value < 0.05 else "not significant"
        sig_r = "SIGNIFICANT" if ret.p_value < 0.05 else "not significant"
        print(f"    P(MNQ up)={prob.point_estimate:.3f} [CI {prob.ci_low:.3f},{prob.ci_high:.3f}], "
              f"p(vs 0.5)={prob.p_value:.4f} [{sig_p}]")
        print(f"    mean MNQ return={ret.point_estimate:+.6f}, p(vs 0)={ret.p_value:.4f} [{sig_r}]")


def run_year_check_question_a(panel: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: |corr regime| high-tercile vs low-tercile RTH realized vol\n{'=' * 90}")
    for year in years:
        sub = panel[(panel.index >= pd.Timestamp(f"{year}-01-01")) & (panel.index <= pd.Timestamp(f"{year}-12-31"))].dropna()
        if len(sub) < 40:
            print(f"  {year}: too few obs, skipping")
            continue
        lo_thr = sub["abs_corr"].quantile(1 / 3)
        hi_thr = sub["abs_corr"].quantile(2 / 3)
        low = sub[sub["abs_corr"] <= lo_thr]
        high = sub[sub["abs_corr"] >= hi_thr]
        diff = block_bootstrap_difference(high["rth_rv"].tolist(), low["rth_rv"].tolist(),
                                           block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
        sign_str = "+" if diff.point_estimate > 0 else "-"
        print(f"  {year}: n={len(sub)}, diff={diff.point_estimate:+.6f} [{sign_str}], p={diff.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    mnq_full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(mnq_full)
    mnq_daily = build_mnq_daily(rth)
    rth_rv = build_rth_realized_vol(rth)

    print("Loading XAU/USD 1-minute corpus (2019-2026)...")
    xau_full = load_range("2019-01-01", "2026-08-31")
    ny = build_ny_session(xau_full)
    xau_daily = build_xau_daily(ny)

    print(f"Building MNQ-XAU/USD daily-return panel with trailing {CORR_WINDOW}-day rolling correlation regime...")
    panel = build_panel(mnq_daily, xau_daily, rth_rv)
    print(f"Total usable joined trading days: {len(panel.dropna()):,}")

    run_question_a(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_question_a(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")
    run_year_check_question_a(panel, [2020, 2021, 2022, 2023, 2024, 2025])

    run_question_b(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_question_b(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, phase-3 market-STATE screen; no variant budget consumed)")
    print("=" * 90)
    print("Tests the MNQ-XAU/USD rolling correlation regime as a market STATE variable in its own right --")
    print("Question A (magnitude, |corr regime| -> MNQ forward vol) and Question B (direction, corr-regime")
    print("sign -> MNQ forward return, both probability and mean-return reported) -- per the v22.385/v22.408")
    print("refined objective. Neither question is paired with an existing candidate as a conditioning filter.")


if __name__ == "__main__":
    main()
