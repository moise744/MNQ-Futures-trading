"""v24.44 per reports/PREREG_NDX_DAILY_DIP_V24_44.md (FRED NASDAQ100 daily)."""
import os, sys
import numpy as np, pandas as pd
from scipy import stats
CHECK = os.environ.get("V2444_CHECK")
d = pd.read_csv("data/long_history/fred_NASDAQ100_1986_2026.csv", parse_dates=["observation_date"]).set_index("observation_date")
c = pd.to_numeric(d.NASDAQ100, errors="coerce").dropna()
dl = c.diff(); up, dn = dl.clip(lower=0), (-dl).clip(lower=0)
au, ad = up.ewm(alpha=1 / 2, adjust=False).mean(), dn.ewm(alpha=1 / 2, adjust=False).mean()
rsi = 100 - 100 / (1 + au / ad)
ma200, ma5 = c.rolling(200).mean(), c.rolling(5).mean(); N20 = dl.abs().rolling(20).mean()
uptrend = (c > ma200).values; sig = (uptrend & (rsi < 10)).values
C, M5, N, idx, R2 = c.values, ma5.values, N20.values, c.index, rsi.values
rng = np.random.default_rng(2444)


def run(entries, k, lo, hi):
    w = np.where((idx >= lo) & (idx <= hi))[0]; i, end = w[0], w[-1]; out = []
    while i < end:
        if not entries[i] or not np.isfinite(N[i]): i += 1; continue
        e = C[i]; dist = k * N[i]; j = i + 1; x = None
        while j <= end:
            if C[j] <= e - dist or C[j] > M5[j] or j - i >= 10: x = C[j]; break
            j += 1
        if x is None: j = end; x = C[end]
        net = np.log(x / e) - 2 * 3e-4 - 0.025 / 365 * (idx[j] - idx[i]).days
        out.append((idx[i], net / (dist / e), j - i, R2[i])); i = j
    return pd.DataFrame(out, columns=["d", "R", "days", "rsi"]).set_index("d")


def report(T, yrs):
    r_ = (T.R <= 0).astype(int); lr = r_.groupby((r_ == 0).cumsum()).sum().max()
    return (f"n {len(T)} ({len(T)/yrs:.1f}/yr), mean {T.R.mean():+.3f} R, win {(T.R>0).mean():.0%}, avg win {T.R[T.R>0].mean():+.2f}, avg loss {T.R[T.R<0].mean():+.2f}, "
            f"worst {T.R.min():+.2f}, losing run {lr}, avg hold {T.days.mean():.1f} d, $/yr at $15 {T.R.sum()*15/yrs:+.0f}")


def ctl(T, k, lo, hi):
    pool = np.where(uptrend & (idx >= lo) & (idx <= hi))[0]; res = []
    for _ in range(500):
        e = np.zeros(len(C), bool); e[rng.choice(pool, len(T), replace=False)] = True
        res.append(run(e, k, lo, hi).R.mean())
    return np.percentile(res, 95)


if CHECK:
    T = run(sig, 3, "2006-01-01", "2025-12-31"); p = stats.ttest_1samp(T.R, 0, alternative="greater").pvalue; c95 = ctl(T, 3, "2006-01-01", "2025-12-31")
    print(f"CHECK 2006-25 k3: {report(T, 20)} | p {p:.4f}, random 95th {c95:+.3f} -> {'PASS' if T.R.mean()>0 and p<.10 and T.R.mean()>c95 else 'FAIL'}")
    print("   by year:", T.R.groupby(T.index.year).mean().round(2).to_dict()); sys.exit()
for k in (2, 3, 4):
    T = run(sig, k, "1987-01-01", "2005-12-31"); p = stats.ttest_1samp(T.R, 0, alternative="greater").pvalue
    print(f"k{k}: {report(T, 19)} | p {p:.4f}")
T = run(sig, 3, "1987-01-01", "2005-12-31"); p = stats.ttest_1samp(T.R, 0, alternative="greater").pvalue; c95 = ctl(T, 3, "1987-01-01", "2005-12-31")
yr = T.R.groupby(T.index.year).mean(); same = all(np.sign(run(sig, k, "1987-01-01", "2005-12-31").R.mean()) == np.sign(T.R.mean()) for k in (2, 4))
ok = T.R.mean() > 0 and p < .05 and T.R.mean() > c95 and (yr > 0).mean() >= 0.6 and same
print(f"T1 k3: mean {T.R.mean():+.3f} R, p {p:.4f}, random-uptrend 95th {c95:+.3f}, years+ {(yr>0).sum()}/{len(yr)}, k2/k4 same {same} -> {'DISCOVERY PASS' if ok else 'FAIL'}")
print(f"dose: RSI<5 {T[T.rsi<5].R.mean():+.3f} (n {(T.rsi<5).sum()}) vs 5-10 {T[T.rsi>=5].R.mean():+.3f} (n {(T.rsi>=5).sum()})")
print("   by year:", yr.round(2).to_dict())
