# XAU/USD (Spot Gold) 1-Minute Historical Data Downloader

A production-quality, resumable command-line tool for downloading the
**complete available history of XAU/USD (spot gold) 1-minute OHLCV data** from
**Dukascopy Bank's free public data feed**, and compiling it into clean CSV or
Parquet files.

- **Source:** Dukascopy Bank SA public data feed (`datafeed.dukascopy.com`)
- **Instrument:** XAU/USD — spot gold
- **Timeframe:** 1-minute OHLCV candles
- **History available:** **2003-05-05 → present** (~23 years)
- **Cost:** free — **no API key, no account, no registration**
- **Approximate full-history size:** ~250–400 MB raw, ~600 MB–1 GB as CSV,
  roughly 8–9 million 1-minute bars

---

## Table of contents

1. [Why Dukascopy](#why-dukascopy)
2. [Project structure](#project-structure)
3. [Prerequisites](#prerequisites)
4. [Installation](#installation)
5. [Quick start](#quick-start)
6. [The three phases: download, compile, inspect](#the-three-phases)
7. [Downloading the full history](#downloading-the-full-history)
8. [Command-line reference](#command-line-reference)
9. [Output format](#output-format)
10. [Resume, retry, and rate limiting](#resume-retry-and-rate-limiting)
11. [Data quality: what to check and what's normal](#data-quality)
12. [How the binary format works](#how-the-binary-format-works)
13. [Working with the data](#working-with-the-data)
14. [Running the test suite](#running-the-test-suite)
15. [Troubleshooting](#troubleshooting)
16. [Terms of use](#terms-of-use)

---

## Why Dukascopy

Spot gold is an over-the-counter instrument, so there's no single "official"
exchange feed the way there is for CME futures. That makes the choice of
provider a real decision. The main options, and why this project uses
Dukascopy:

| Source | 1-min history | Cost | Notes |
|---|---|---|---|
| **Dukascopy** | **2003 → present (~23 yrs)** | **Free** | Swiss bank; full tick + candle feed, no key needed |
| Barchart | ~10 years | Paid membership | Download limits per day |
| TraderMade | 2 days on free tier | Paid | Free tier unusable for history |
| Polygon / Twelve Data | Varies | Paid tiers | Good APIs, shorter/pricier history |
| Kaggle datasets | 2004 → 2024ish | Free | Static snapshots, no provenance, can't refresh |

Dukascopy wins on the two things that matter most here: **depth of history**
and **the ability to re-fetch and verify it yourself**. Many paid APIs are
reselling Dukascopy's data anyway.

The trade-off is that Dukascopy ships the data as thousands of small
LZMA-compressed binary files that you have to fetch and decode yourself —
which is exactly what this project does.

---

## Project structure

```
xauusd-dukascopy-downloader/
├── README.md
├── requirements.txt
├── .gitignore
│
│                        ── Core feed handling ──
├── dukascopy.py          # URL building + .bi5 binary decoding (the heart)
├── instruments.py        # Verified per-instrument metadata (price divisor, start dates)
│
│                        ── Pipeline phases ──
├── download.py           # Phase 1: fetch raw .bi5 files (concurrent, resumable)
├── compile_data.py       # Phase 2: raw .bi5 -> clean CSV / Parquet
├── inspect_data.py       # Phase 3: data-quality report
│
│                        ── Shared plumbing ──
├── main.py               # CLI entry point (download / compile / inspect / all)
├── config.py             # Central typed configuration
├── calendar_utils.py     # Date-range logic (weekend + availability handling)
├── logging_utils.py      # Timestamped file + console logging
├── progress.py           # tqdm progress bars
├── utils.py              # Retry decorator, formatting helpers
│
├── test_e2e.py           # 46-assertion end-to-end test suite (no network needed)
│
├── data/
│   ├── raw/              # Raw .bi5 files, mirroring Dukascopy's URL layout
│   └── processed/        # Compiled CSV / Parquet, one file per year
└── logs/                 # One timestamped log per run
```

---

## Prerequisites

- **Python 3.10+**
- An internet connection
- **No API key and no account** — this is the main practical difference from
  the Databento projects

---

## Installation

Open a terminal in the project folder and run:

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

That's the entire setup. There is no `.env` file to configure.

---

## Quick start

Start with a single year to confirm everything works end-to-end:

```powershell
python main.py all --year 2024
```

This downloads 2024, compiles it to CSV, and prints a data-quality report.
Expect it to take a few minutes and produce roughly 370,000 one-minute bars.

---

## The three phases

The pipeline is deliberately split into three separate commands. This is the
same "extract, then transform" design used in the Databento projects, and it
matters: the raw downloaded files are the permanent source of truth, and
compiling is a pure function of them. If you later want a different output
schema, different filtering, or a different timeframe, you re-run **compile
only** — you never re-download a single byte.

### Phase 1 — `download`

Fetches raw `.bi5` files, one per calendar day, into `data/raw/`.

```powershell
python main.py download --year 2024
```

### Phase 2 — `compile`

Decodes the raw files and writes clean per-year CSV/Parquet into
`data/processed/`.

```powershell
python main.py compile
```

### Phase 3 — `inspect`

Runs a quality report over the compiled files: row counts, duplicate
timestamps, OHLC invariant violations, flat bars, and gap analysis.

```powershell
python main.py inspect
```

### Or all three at once

```powershell
python main.py all --year 2024
```

---

## Downloading the full history

Once you're happy with a single-year test run, pull everything:

```powershell
python main.py all --all
```

`--all` resolves to XAU/USD's true 1-minute start date (**2003-05-05**) through
today, automatically — you don't need to know or type the start date.

**What to expect:** roughly 6,000 daily files. With the default 6 workers this
typically runs on the order of an hour or two depending on your connection and
how aggressively Dukascopy is rate-limiting at the time. It is completely safe
to interrupt with `Ctrl+C` and resume later by re-running the same command.

If you'd rather do it year by year so you can review each one as it lands —
the same way you worked through the Databento data — that works too:

```powershell
foreach ($year in 2003..2026) {
    python main.py download --year $year
}
python main.py compile
python main.py inspect
```

### Getting the spread as well

For honest backtesting you want to know the bid-ask spread on each bar, since
that's your transaction cost. Dukascopy publishes bid and ask as separate
files, so download both:

```powershell
python main.py all --all --price-type bid --price-type ask
```

This doubles the download time, but the compiled output then includes a
`spread` column (ask close − bid close) on every bar. Very few free gold
datasets have this.

---

## Command-line reference

### Common to all sub-commands

| Flag | Default | Description |
|---|---|---|
| `--symbol` | `XAUUSD` | Instrument code. Also supports XAGUSD, EURUSD, GBPUSD, USDJPY. |
| `--raw-dir` | `data/raw` | Where raw `.bi5` files go. |
| `--processed-dir` | `data/processed` | Where compiled CSV/Parquet goes. |
| `--log-dir` | `logs` | Where log files go. |
| `--verbose` | off | DEBUG console logging (one line per file — very chatty). |

### `download`

| Flag | Default | Description |
|---|---|---|
| `--year YYYY` | — | Download one calendar year. |
| `--all` | — | Download the instrument's entire available history. |
| `--start` / `--end` | — | Custom `YYYY-MM-DD` range (`--end` defaults to today). |
| `--price-type` | `bid` | `bid` or `ask`; repeatable. Pass both for a spread column. |
| `--workers` | `6` | Concurrent download threads (max 20 — see rate limiting). |
| `--max-retries` | `5` | Attempts per file before giving up on it. |
| `--include-saturdays` | off | Also request Saturdays (normally empty; skipped to save ~14% of requests). |

Exactly one of `--year`, `--all`, or `--start` is required.

### `compile`

| Flag | Default | Description |
|---|---|---|
| `--year` / `--start` / `--end` | all available | Restrict which days to compile. |
| `--price-type` | `bid` | Which side(s) were downloaded. Pass both to emit `spread`. |
| `--format` | `csv` | `csv`, `parquet`, or `both`. |
| `--drop-flat` | off | Drop zero-volume bars (see [Data quality](#data-quality)). |

### `inspect`

Takes only the common flags.

### `all`

Accepts the union of `download` and `compile` flags.

---

## Output format

One file per year in `data/processed/`, e.g. `xauusd_m1_2024.csv`:

```csv
timestamp,open,high,low,close,volume,spread
2024-01-02 00:00:00+00:00,2062.885,2063.115,2062.825,2063.02,142.5,0.28
2024-01-02 00:01:00+00:00,2063.02,2063.19,2062.97,2063.11,98.3,0.29
```

| Column | Meaning |
|---|---|
| `timestamp` | Bar **open** time, UTC, timezone-aware ISO 8601 |
| `open` / `high` / `low` / `close` | Prices in USD per troy ounce |
| `volume` | Dukascopy's reported volume (indicative — see below) |
| `spread` | Ask close − bid close (**only if both sides were downloaded**) |

Timestamps are always UTC. Prices are already correctly scaled (Dukascopy
stores them as raw integers; see [the format section](#how-the-binary-format-works)).

---

## Resume, retry, and rate limiting

This tool is built to be interrupted and re-run at any time:

- **Atomic writes.** Each file downloads to a `.part` temp file and is only
  renamed to its final name after it has fully downloaded *and* successfully
  decoded. A file with the final name is therefore never partial or corrupt.
- **Resume.** On every run, days already on disk are verified (they must decode
  cleanly) and then skipped. Days confirmed to have no data get a small
  `.empty` marker file so they're not re-requested either.
- **Retry with jittered backoff.** Network errors and HTTP 503 (rate limiting)
  are retried automatically. The jitter matters because several workers run
  concurrently — without it they'd all retry in lockstep and re-trip the limit.
- **Failures are isolated.** A day that exhausts its retries is logged and
  recorded; the run continues. At the end you get a list of what failed, and
  re-running retries only those.
- **404 and empty are not errors.** Market holidays legitimately return empty
  or missing files. These are counted separately as `empty` so they never look
  like failures.

**On `--workers`:** Dukascopy rate-limits per IP. Raising this aggressively
tends to make the download *slower*, because you trade fast requests for a
flood of 503s and retries. The config refuses values above 20 for this reason.
6 is a good default; drop to 3–4 if you see many 503 warnings.

---

## Data quality

Free data you didn't generate yourself deserves scrutiny. Run:

```powershell
python main.py inspect
```

You'll get a per-year table like:

```
Year         Rows    Dupes    OHLC!      Flat   Intraday  MaxGap(min)
2024      371,204        0        0    12,845        128           47
```

### What each column means, and what's normal

- **Dupes / OHLC!** — these should both be **0**. Duplicate timestamps or
  OHLC invariant violations (`high < max(open,close)`, `low > min(open,close)`,
  `high < low`) would indicate a decode bug. If you ever see a non-zero number
  here, something is wrong and the data shouldn't be trusted.
- **Flat** — bars with `volume == 0`, meaning Dukascopy emitted a candle for a
  minute in which nothing actually traded. This is **normal**, especially
  during thin overnight hours. Whether to keep them is a genuine judgement
  call, so it's your choice via `--drop-flat`:
  - **Keeping them** (default) gives a continuous minute grid, convenient for
    indicators that assume regular spacing.
  - **Dropping them** gives only minutes with real activity, which is more
    honest about when the market was actually trading.
- **Intraday gaps** — gaps *inside* a trading session. The report deliberately
  excludes weekend gaps, because the FX/metals market genuinely closes from
  roughly Friday 21:00 UTC to Sunday 21:00 UTC and a *correct* dataset must
  contain those. A modest number of short intraday gaps is normal. Many long
  ones suggest an incomplete download — re-run the downloader for that year.

### Known caveats, stated plainly

- **Volume is indicative, not true exchange volume.** Spot gold is OTC, so
  there is no consolidated volume figure. Dukascopy's number reflects activity
  on its own feed. It's useful as a *relative* activity measure; do not build
  strategies that depend on it being true market-wide volume.
- **This is one broker's view of the market.** Dukascopy's quotes are its own.
  Another broker's XAU/USD prices will differ slightly. That's inherent to OTC
  instruments, not a defect in this data.
- **Do not filter out large moves as "bad ticks."** Big 1-minute moves in gold
  usually map onto real events. Clipping them deletes exactly the tail events
  a strategy most needs to survive.

---

## How the binary format works

You don't need this to use the tool, but it's worth documenting since two
details here are the classic ways hand-rolled Dukascopy downloaders go
silently wrong. Both are handled correctly in `dukascopy.py`, and both are
covered by the test suite.

**URL layout** — one file per calendar day:

```
https://datafeed.dukascopy.com/datafeed/XAUUSD/2020/00/15/BID_candles_min_1.bi5
                                              ^^^^  ^^  ^^
                                              year  |   day
                                                  month (0-INDEXED!)
```

> **Trap 1 — the month is 0-indexed.** January is `00`, December is `11`, while
> the year and day are ordinary values. Getting this wrong silently downloads
> the wrong month.

**Record layout** — a `.bi5` file is LZMA-compressed (legacy "alone" container,
not XZ). Decompressed, it's a flat array of 24-byte big-endian records
(`>5i1f`):

```
Bytes   Type     Field
0-3     int32    seconds offset from start of UTC day
4-7     int32    open   (raw integer)
8-11    int32    close  (raw integer)   <-- !
12-15   int32    low    (raw integer)
16-19   int32    high   (raw integer)
20-23   float32  volume
```

> **Trap 2 — the on-disk order is open, close, low, high**, *not* the
> conventional OHLC. Reading these positionally as O/H/L/C produces a dataset
> where every "high" is really the close. This is silent and produces
> plausible-looking but wrong data.

**Prices** are raw integers divided by an instrument-specific **decimal
factor**: **1000 for XAU/USD** (and other metals/CFDs/JPY pairs), 100000 for
standard FX majors. Using the wrong one gives prices off by a factor of 100.
These values live in `instruments.py`, taken from Dukascopy's own published
instrument metadata rather than guessed.

**Empty days** return a zero-byte body or HTTP 404 — both normal, both meaning
"market closed".

---

## Working with the data

```python
import pandas as pd

df = pd.read_csv(
    "data/processed/xauusd_m1_2024.csv",
    parse_dates=["timestamp"],
    index_col="timestamp",
)

print(df.head())
print(f"{len(df):,} bars from {df.index[0]} to {df.index[-1]}")

# Resample to any higher timeframe
h1 = df.resample("1h").agg({
    "open": "first",
    "high": "max",
    "low": "min",
    "close": "last",
    "volume": "sum",
}).dropna()
```

Loading many years at once:

```python
from pathlib import Path
import pandas as pd

files = sorted(Path("data/processed").glob("xauusd_m1_*.csv"))
df = pd.concat(
    (pd.read_csv(f, parse_dates=["timestamp"]) for f in files),
    ignore_index=True,
).set_index("timestamp").sort_index()
```

For the full ~8–9 million bar history, use Parquet instead — it loads far
faster and takes much less disk:

```powershell
python main.py compile --format parquet
```

---

## Running the test suite

The project ships with a 46-assertion end-to-end test suite that needs **no
network access** — it builds genuinely LZMA-compressed `.bi5` payloads in the
real binary format and runs them through the entire pipeline:

```powershell
python test_e2e.py
```

It covers URL construction (including the 0-indexed month), the open/close/
low/high reordering, price scaling, truncated-file rejection, weekend
handling, download retry/resume/failure-isolation, spread computation, and the
quality report. If you ever modify the decoder, run this first.

---

## Troubleshooting

**Everything fails with HTTP 403 / connection errors**
Check that you can reach `https://datafeed.dukascopy.com` in a browser. Some
corporate networks, VPNs, and country-level filters block it.

**Lots of HTTP 503 warnings, download crawling**
You're being rate-limited. Lower the worker count:
`python main.py download --all --workers 3`. The retries will still get the
data; it just takes longer.

**A year has far fewer rows than its neighbours**
Run `python main.py inspect` and look at the intraday gap count. If it's high,
re-run the downloader for that year — some hours likely failed and were
skipped. Re-running only fetches what's missing.

**`compile` says "No downloaded raw files found"**
You ran `compile` before `download`, or pointed `--processed-dir`/`--raw-dir`
somewhere unexpected. Check that `data/raw/XAUUSD/` contains `.bi5` files.

**Early years (2003–2005) look sparse**
Gold's electronic market was genuinely thinner then, and Dukascopy's early
history has fewer ticks. This is real, not a download problem. Verify with
`inspect` — if dupes and OHLC violations are 0, the decode is sound.

**I want a different instrument**
`--symbol XAGUSD` (silver) and the FX majors are already supported. To add
another Dukascopy instrument, add an entry to `INSTRUMENTS` in
`instruments.py` — but be careful to get its `decimal_factor` right, since a
wrong value silently produces prices off by 100×.

---

## Terms of use

Dukascopy Bank SA publishes this data publicly and free of charge, and it is
widely used for personal research and backtesting. You are responsible for
complying with Dukascopy's terms when accessing their feed, and for not
redistributing their data in ways those terms don't permit. This project is
personal research tooling, not financial advice, and the data carries no
warranty of accuracy — which is precisely why the `inspect` step exists.
