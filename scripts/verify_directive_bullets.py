"""Bullet-level check of RESEARCH_RULES.md against the owner's verbatim directive (reports/MASTER_DIRECTIVE_2026-09-30.md).
Every list item / short line of the directive is reduced to content-word stems; an item is FLAGGED if any stem is absent
from RESEARCH_RULES.md. Flags are candidates for manual review (synonyms cause false flags), not proof of absence."""
import re
D = open('reports/MASTER_DIRECTIVE_2026-09-30.md', encoding='utf-8').read()
C = open('RESEARCH_RULES.md', encoding='utf-8').read().lower()
STOP = set('a an the of to and or for in on at by be is are it its this that with as not no do does don t we our any every each may can must should from into than then only when where which what whether how why if all more most very also so but such rather about after before under over there their them they these those one two three via per new use used using make made own was were has have been being will would just some other same both either nor'.split())
ALIASES = {'optimize': 'optimis', 'optimiz': 'optimis', 'behavior': 'behavio', 'behaviour': 'behavio', 'organize': 'organis', 'realized': 'realis', 'realiz': 'realis',
           'prioritiz': 'prioritis', 'normaliz': 'normalis', 'minimiz': 'minimis', 'maximiz': 'maximis', 'favorab': 'favourab', 'modeling': 'modell'}
def stem(w):
    w = w.lower()
    for a, b in ALIASES.items():
        if w.startswith(a): w = b + w[len(a):]
    return w[:6]
Cn = C
for a, b in ALIASES.items(): Cn = Cn.replace(a, b)
cstems = set(stem(w) for w in re.findall(r"[a-z0-9]+", Cn))
items = []
for line in D.splitlines():
    t = line.strip().rstrip(';.:')
    if not t or len(t.split()) > 14 or re.match(r'^\d+\.\s', line.strip()) or t.startswith('('): continue
    items.append(t)
flag = []
for t in items:
    words = [w for w in re.findall(r"[A-Za-z0-9/]+", t) for w in w.split('/') if w and w.lower() not in STOP and len(w) > 2]
    miss = [w for w in words if stem(w) not in cstems]
    if miss: flag.append((t, miss))
print(f'directive items checked: {len(items)} | flagged for manual review: {len(flag)}')
for t, m in flag: print(f'  [{", ".join(m)}]  <- {t}')
