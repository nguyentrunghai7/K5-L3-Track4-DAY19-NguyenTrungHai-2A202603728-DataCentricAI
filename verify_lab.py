"""Offline checks only; fixtures here are not experimental lab data."""
import ast
import json
from pathlib import Path

nb = json.loads(Path('lab_day19_student.ipynb').read_text(encoding='utf-8'))
ns = {'__name__': '__offline_checks__'}
exec(compile(''.join(nb['cells'][5]['source']), '<lab-utilities>', 'exec'), ns)
ns['BANG'] = {f'K{i:03}': {'khung': f'K{i:03}', 'phien': f'P{i//2:02}', 'vai_tro': 'kho'} for i in range(40)}
ns['ANH_SANG_PHIEN'] = {f'P{i:02}': 'toi' if i < 5 else 'sang' for i in range(20)}
ns['POOL_TIN_HIEU'] = {f'U{i:03}': {'phien': f'P{i//5:02}', 'bat_dinh': None if i % 4 == 0 else (i % 11)/11} for i in range(100)}
for i, cell in enumerate(nb['cells']):
    if cell['cell_type'] != 'code':
        continue
    source = ''.join(cell['source'])
    if source.startswith('%'):
        continue
    tree = ast.parse(source)
    assert not any(isinstance(node, (ast.Assign, ast.Return)) and isinstance(node.value, ast.Constant) and node.value.value is Ellipsis for node in ast.walk(tree)), f'Unfilled cell {i}'
for i in (9, 18, 22, 23, 32, 47, 57, 69, 77):
    source = ''.join(nb['cells'][i]['source'])
    exec(compile(source, f'<student-cell-{i}>', 'exec'), ns)
assert len(ns['PROGRESS']) == 10 and set(ns['PROGRESS'].values()) == {'ok'}, ns['PROGRESS']
print('PASS: all 10 student functions passed original checks on offline fixtures.')
print('No training, evaluation outputs, or submission JSON were fabricated.')
