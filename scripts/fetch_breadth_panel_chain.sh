#!/bin/sh
# v23.12 breadth panel: fetch remaining constituents sequentially (polite, resumable). 2020-2025 only (2026 S2 not fetched).
for s in PEP CSCO INTC QCOM TXN AMGN INTU HON AMAT SBUX ISRG GILD MU ADP MDLZ PYPL LRCX CMCSA TMUS ORCL; do
  python scripts/fetch_dukascopy_index_1m.py ${s}USUSD 2020-01-01 2025-12-31 > reports/_fetch_${s}.log 2>&1
  echo "$s done $(date)" >> reports/_fetch_breadth_chain.log
done
