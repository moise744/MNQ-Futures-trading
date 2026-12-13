"""CAA1 execution safety margin (v23.55): entry delay (bars) x extra slippage per side, market orders, base cost 1.5 pt.
Backtest edge as observed; REALISTIC = shifted down 2.64 pt/trade (robustness-grid median, v23.41). Descriptive engineering."""
import pickle, numpy as np
P = [p for p in pickle.load(open('reports/_intraday_cache/caa1_paths.pkl', 'rb')) if len(p['cl']) > 20]
rows = ['# CAA1 execution safety margin (mean net pt per trade; market entry at the close of the bar d minutes after the signal, exit 15 bars later)\n',
        '| Delay | Extra slip/side 0 | 0.5 | 1.0 | 1.5 | 2.0 | Realistic edge, slip 0 / 0.5 / 1.0 |', '|---|---|---|---|---|---|---|']
for d in (0, 1, 2, 3):
    g = np.array([p['d'] * (p['cl'][d + 15] - (p['entry'] if d == 0 else p['cl'][d - 1])) for p in P]) - 1.5
    cells = [g.mean() - 2 * x for x in (0, .5, 1, 1.5, 2)]; real = [g.mean() - 2.64 - 2 * x for x in (0, .5, 1)]
    rows.append(f'| {d} min | ' + ' | '.join(f'{v:+.2f}' for v in cells) + ' | ' + ' / '.join(f'{v:+.2f}' for v in real) + ' |')
open('reports/CAA1_EXECUTION_MARGIN.md', 'w', encoding='utf-8').write('\n'.join(rows) + '\n'); print('\n'.join(rows))
