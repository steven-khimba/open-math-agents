"""Refuse incomplete runs and cross-check two search summaries against a third count."""
from pathlib import Path
from subprocess import check_output
import re
def nums(s):return list(map(int,re.findall('[0-9]+',s)))
def lines(name,n):
    L=Path(name+'.log').read_text().splitlines()
    assert len(L)==n and all('solution ' not in l and not l.startswith('primitive ') for l in L)
    return L
assert lines('parallel21',2)==lines('independent21',2)
p,q=lines('parallel22',2)
a,b=lines('double22',2)
total,even,pairs=nums(check_output(['python3','crosscheck.py','22'],text=True))
assert nums(p)==[10,22,total-even,even] and nums(a)==[10**22,total,even]
tested,lookups,primitive=nums(q)
count,hits,exact,other=nums(b)
assert count==pairs and 0<lookups<tested<count and 0<exact<hits<count
assert primitive==other==0
print(total,even,pairs,tested,lookups,exact)
assert 2065**10 < 10**22*5212**3 < 2066**10
print('zero primitive solutions through 10^22')
