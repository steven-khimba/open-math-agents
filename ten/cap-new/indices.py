import ast,json,re
from pathlib import Path
src=Path('experiments/h2_3e19_fermat_replay.py')
rows=next(ast.literal_eval(n.value) for n in ast.parse(src.read_text()).body if isinstance(n,ast.Assign) and n.targets[0].id=='ROWS')
phases={t for t,_,_ in rows}|{r['phase'] for r in json.loads(Path('experiments/reports/h2_3e19_fermat_512.json').read_text())}
assert len(phases)==121
folder=Path('ten/cap-new')
assert sorted((int(t),int(q)) for t,_,q in re.findall(r'hit (\d+) (\d+) (\d+)',(folder/'control.log').read_text()))==sorted(tuple(map(int,row.split())) for row in (folder/'old-control.log').read_text().splitlines())
print('All control hits agree')
prior=set(range(9,201))-phases
assert len(prior)==117
from pin_check import check
excluded=check()
print('New exclusions using cap 13',sorted(prior&excluded))
print('Remaining with cap 13',len(prior-excluded),sorted(prior-excluded))
