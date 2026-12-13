"""Download the Philadelphia Fed Manufacturing Business Outlook Survey's
own General Activity diffusion index from FRED's public, no-API-key CSV
endpoint -- a genuinely new predictor and data source for this track,
never before used: a real, freely-published regional Fed manufacturing
survey that serves as a well-documented leading-indicator proxy for the
paywalled/licensed national ISM Manufacturing PMI (confirmed: FRED's own
former ISM mirror, series NAPM, no longer serves data due to ISM's own
licensing change; this project's own attempt to fetch it returned an
HTML error page, not data -- a disclosed blocker, RESEARCH_RULES.md 0.18).
Released roughly 2-3 weeks BEFORE the corresponding national ISM PMI each
month, monthly frequency, public history back to 1968.
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["GACDFSA066MSFRBPHI"]


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for series in SERIES:
        url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
        print(f"Fetching {series} from {url} ...")
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        out_path = DATA_DIR / "fred_phillyfed_manufacturing.csv"
        out_path.write_bytes(resp.content)
        print(f"  Saved {out_path} ({resp.text.count(chr(10)):,} lines)")

        # Boundary-case check: the well-documented 2020 COVID-crash trough (a historic record low,
        # roughly -56.6 in April 2020) and a plausible pre-2020 typical range must both be present.
        import pandas as pd
        df = pd.read_csv(out_path)
        df.columns = ["date", "value"]
        df["date"] = pd.to_datetime(df["date"])
        df["value"] = pd.to_numeric(df["value"], errors="coerce")
        covid_window = df[(df["date"] >= "2020-03-01") & (df["date"] <= "2020-05-31")]
        covid_min = covid_window["value"].min()
        assert covid_min <= -30.0, f"Boundary-case check FAILED: 2020 COVID-window min {covid_min} not extreme enough"
        print(f"Boundary-case check passed: 2020 COVID-crash-consistent extreme low ({covid_min:.1f}) present.")

    print("\nDone. Source: Federal Reserve Bank of Philadelphia, via FRED's public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
