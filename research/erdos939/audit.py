import re,sys,pathlib
report=pathlib.Path(sys.argv[1]).read_text()
names={'OAI.NumberTheory.ABC.abc','Erdos939.fourFullTriples_finite','Erdos939.finite_four'}
rows=re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",report)
if len(rows)!=3 or {x for x,_ in rows}!=names or any(set(a.split(', '))-{'propext','Classical.choice','Quot.sound'} for _,a in rows):
    raise SystemExit('Missing declaration or unexpected axiom')
print('All three declarations checked.')
