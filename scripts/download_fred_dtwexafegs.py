"""Download the Nominal Advanced Foreign Economies U.S. Dollar Index
(DTWEXAFEGS) from FRED's public, no-API-key CSV endpoint. A genuinely new
predictor for this track -- the "advanced foreign economies" component of
the broad dollar index (DTWEXBGS), composed specifically of major-economy
currencies (EUR, GBP, JPY, CAD, and similar), explicitly EXCLUDING the
emerging-market currencies included in the broad index. Motivated by
Hypothesis AA's own SUPPORTED finding (VIX -> DTWEXBGS forward return):
does a more precisely G10-matched dollar index show an equal, stronger, or
weaker relationship with USD/JPY, EUR/USD, GBP/USD specifically, since
those three pairs' own currencies ARE this sub-index's own constituents,
unlike the broad index's own EM-currency components. Daily frequency.
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["DTWEXAFEGS"]


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for series in SERIES:
        url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
        print(f"Fetching {series} from {url} ...")
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        out_path = DATA_DIR / f"fred_{series.lower()}.csv"
        out_path.write_bytes(resp.content)
        print(f"  Saved {out_path} ({resp.text.count(chr(10)):,} lines)")
    print("\nDone. Source: FRED / Federal Reserve Board H.10, public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
