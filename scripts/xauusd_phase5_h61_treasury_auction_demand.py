"""XAU/USD Phase 5 -- Hypothesis H61: Treasury Note auction demand
(bid-to-cover ratio, 7-Year+10-Year, sign-flipped so higher = weaker
demand) on auction date d predicts gold's own return from d's close to
the next trading day's own close (sovereign-debt-risk/safe-haven-
rotation channel).
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H61_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range, resample

AUCTIONS_PATH = Path(__file__).resolve().parent.parent / "data" / "treasury_auctions" / "notes_raw_2003_2022.json"

DEV_START = "2003-05-05"
DEV_END = "2018-12-31"
VALID_START = "2019-01-01"
VALID_END = "2022-12-31"
BLOCK_SIZE = 3


def load_auctions() -> pd.DataFrame:
    d = json.load(open(AUCTIONS_PATH))
    rows = [r for r in d["data"] if r["security_term"] in ("7-Year", "10-Year")]
    df = pd.DataFrame(rows)
    df["auction_date"] = pd.to_datetime(df["auction_date"])
    df["bid_to_cover_ratio"] = pd.to_numeric(df["bid_to_cover_ratio"], errors="coerce")
    df = df.dropna(subset=["bid_to_cover_ratio"]).sort_values("auction_date").reset_index(drop=True)
    df["weak_demand"] = -df["bid_to_cover_ratio"]  # sign-flipped: higher = weaker demand
    return df[["auction_date", "security_term", "weak_demand"]]


def build_daily_close(start: str, end: str) -> pd.Series:
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily["date"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.normalize()
    daily = daily.sort_values("date").reset_index(drop=True)
    return daily.set_index("date")["close"]


def build_panel(auctions: pd.DataFrame, daily_close: pd.Series) -> pd.DataFrame:
    """Pairs each auction's own sign-flipped bid-to-cover reading (known on
    the auction date itself) with gold's return from the auction date's
    own close to the NEXT trading day's own close -- a genuinely forward
    window, never same-close-to-same-close."""
    trading_dates = daily_close.index.sort_values()
    rows = []
    for _, row in auctions.iterrows():
        adate = row["auction_date"]
        if adate not in daily_close.index:
            # find the nearest trading day on/before the auction date for the base close
            prior = trading_dates[trading_dates <= adate]
            if len(prior) == 0:
                continue
            adate_actual = prior[-1]
        else:
            adate_actual = adate
        base_close = daily_close.loc[adate_actual]
        next_days = trading_dates[trading_dates > adate_actual]
        if len(next_days) == 0:
            continue
        next_date = next_days[0]
        next_close = daily_close.loc[next_date]
        gold_return = (next_close - base_close) / base_close
        rows.append({"auction_date": adate, "base_date": adate_actual, "next_date": next_date,
                      "weak_demand": row["weak_demand"], "gold_return": gold_return})
    return pd.DataFrame(rows)


def check_non_overlap(panel: pd.DataFrame, label: str):
    p = panel.sort_values("base_date")
    gaps = p["base_date"].diff().dt.days.dropna()
    min_gap = gaps.min() if len(gaps) else None
    print(f"  [{label}] Non-overlap check: min gap between qualifying auction base dates = "
          f"{min_gap if min_gap is not None else 'n/a'} calendar days")


def run_gate(auctions: pd.DataFrame, start: str, end: str, label: str):
    daily_close = build_daily_close(start, end)
    a = auctions[(auctions["auction_date"] >= pd.Timestamp(start)) & (auctions["auction_date"] <= pd.Timestamp(end))]
    panel = build_panel(a, daily_close)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 20:
        print("  Too few observations to test meaningfully.")
        return None, panel
    check_non_overlap(panel, label)
    result = block_bootstrap_correlation(panel["weak_demand"].tolist(), panel["gold_return"].tolist(), block_size=BLOCK_SIZE)
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.point_estimate > 0 and result.p_value < 0.05
    print(f"  Gate (positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(panel)}, panel


def _self_test():
    """Boundary-case check: an auction on day d must pair ONLY with the
    return from d's own close to the NEXT trading day's own close --
    including a weekend-skip boundary case -- verified BEFORE any real
    data is touched."""
    auctions = pd.DataFrame({
        "auction_date": pd.to_datetime(["2020-01-08", "2020-01-10"]),  # Wed, Fri (Fri->Mon skips the weekend)
        "weak_demand": [1.0, 2.0],
    })
    daily_close = pd.Series(
        {pd.Timestamp("2020-01-07"): 100.0, pd.Timestamp("2020-01-08"): 110.0,
         pd.Timestamp("2020-01-09"): 999.0,  # decoy, must never be used as the base for the Jan-10 auction
         pd.Timestamp("2020-01-10"): 120.0, pd.Timestamp("2020-01-13"): 132.0},  # Monday after the Friday auction
    )
    panel = build_panel(auctions, daily_close)
    assert len(panel) == 2, len(panel)
    row0 = panel[panel["auction_date"] == pd.Timestamp("2020-01-08")].iloc[0]
    assert abs(row0["gold_return"] - (999.0 - 110.0) / 110.0) < 1e-9, row0["gold_return"]
    row1 = panel[panel["auction_date"] == pd.Timestamp("2020-01-10")].iloc[0]
    # Friday's own auction: base=Jan-10 close (120.0), next trading day = Jan-13 (Monday, weekend skipped) close (132.0)
    assert abs(row1["gold_return"] - (132.0 - 120.0) / 120.0) < 1e-9, row1["gold_return"]
    print("Self-test passed: each auction correctly paired with the return from its own base close to the "
          "NEXT trading day's own close, correctly skipping a weekend, never using a decoy same-day value.")


def main():
    _self_test()

    print(f"\nLoading Treasury auction data from {AUCTIONS_PATH} ...")
    auctions = load_auctions()

    dev_result, dev_panel = run_gate(auctions, DEV_START, DEV_END, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, predicted POSITIVE i.e. weaker demand -> higher return): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, genuinely blind)")
        valid_result, valid_panel = run_gate(auctions, VALID_START, VALID_END, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, predicted POSITIVE): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["gold_return"] - dev_panel["gold_return"].mean()).tolist() if dev_panel is not None and len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    from engine.xauusd_variant_budget import log_trial
    log_trial(
        hypothesis_id="H61_treasury_auction_demand_xauusd",
        description="Treasury Note auction demand (bid-to-cover ratio, 7Y+10Y, sign-flipped) predicts "
                    "gold's own return from the auction date's close to the next trading day's close -- "
                    "a sovereign-debt-risk/safe-haven-rotation channel, genuinely new mechanism and data "
                    "source for this track (data-access method reused from the MNQ track's own Hypothesis "
                    "OOO, mechanism/sign/conclusion never transferred, RESEARCH_RULES.md 0.11/0.12).",
        parameters={"dev_end": DEV_END, "gate1_passed": gate1_pass, "gate2_passed": gate2_pass,
                    "block_size": BLOCK_SIZE},
        fold_or_split="dev_2003_2018_then_validation_2019_2022_auction_event",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=dev_series,
        return_series_horizon="auction_to_next_close_demeaned_gold_return",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
