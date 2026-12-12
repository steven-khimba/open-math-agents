from pathlib import Path
import re,sys
required = {s.split()[-1] for s in Path('Audit.lean').read_text().splitlines() if s.startswith('#print axioms')}
report = Path(sys.argv[1]).read_text()
rows = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", report)
if len(rows)!=5 or {name for name,_ in rows}!=required or any(
        set(axioms.split(', ')) - {'propext','Classical.choice','Quot.sound'} for _,axioms in rows):
    raise SystemExit('Missing declaration or unexpected axiom')
print('All five declarations checked.')
