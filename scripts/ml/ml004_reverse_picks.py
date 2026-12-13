"""v24.4 symmetric check: ridge trained on era B (purged-OOF threshold), applied to era A; writes era-A picks for the account comparison."""
import sys; sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import warnings; warnings.filterwarnings('ignore')
from two_era_rule_library import load
from engine.ml import data
from engine.ml.features import ALL
from engine.ml.pipeline import fit, models, oof_and_threshold
from ml004_freeze import events
A, B = load(); S = data.sessions(); EA, EB = events(A, S['A'], 'A'), events(B, S['B'], 'B')
mk = models()['LIN']; _, th = oof_and_threshold('LIN', mk, EB, ALL)
sel = fit('LIN', mk, EB[ALL].values, EB.R.values, EB.w.values).predict(EA[ALL].values) > th
print(f'B->A: {sel.sum()} picks, mean {EA.R[sel].mean():+.4f}R (ML-004 reported +0.269)')
EA[['day', 'tier', 'R']].assign(take=sel).to_csv('reports/ml/out/ml004_reverse_era_A_all_days.csv', index=False)
