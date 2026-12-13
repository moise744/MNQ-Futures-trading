"""Background chain for v23.195: free Dukascopy 1-minute index CFDs (DAX, then FTSE), 2012-2025. 2026 is not fetched (kept unseen)."""
import subprocess, sys
for sym in ('DEUIDXEUR', 'GBRIDXGBP'):
    subprocess.run([sys.executable, 'scripts/fetch_dukascopy_index_1m.py', sym, '2012-01-01', '2025-12-31'])
