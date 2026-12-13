from deeper import deep
from ast import literal_eval
from pathlib import Path
lines=Path('box_final.log').read_text().splitlines()
rows=[literal_eval(l[8:]) for l in lines if l.startswith('pending ')]
assert lines[-1]=="Counter({'eliminated': 12004, 'deep': 4, 'pending': 2})"
assert rows==[list(map(int,l.split())) for l in open('boxlift.log') if l.startswith('3 7 ')]
for row in rows:assert deep(row,7)
print('All 12010 exponent classes excluded.')
