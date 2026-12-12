import re,sys,pathlib
report=pathlib.Path(sys.argv[1]).read_text()
names={'Erdos935.erdos_935.parts.i','Erdos367.product_bound','Erdos367.integer_bound','Erdos367.erdos_367.parts.i'}
rows=re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",report)
if len(rows)!=4 or {x for x,_ in rows}!=names or any(set(a.split(', '))-{'propext','Classical.choice','Quot.sound'} for _,a in rows):
    raise SystemExit('Missing declaration or unexpected axiom')
print('All four declarations checked.')
