from chain import gap,Counter,F
from subprocess import check_output
import sys
Q=[3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
s=Counter()
for q in Q:
    c=q.bit_length()
    assert gap(q,(F(2**c,q),{q},0,c),s,20) is None
line=check_output([sys.argv[1],'1','20'],input=''.join(str(q)+'\n' for q in Q),text=True).splitlines()[-1]
print(s,line)
assert line==f"bases {len(Q)} states {s['gap states']} maxH {s['max H']} unresolved 0"
