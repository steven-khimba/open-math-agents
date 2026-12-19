from chain import gap,Counter,F
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
from collections import Counter as Counts
lines=[]
for name in ['joint_two','joint_cut','joint_extended']:
    lines+=Path(name+'.log').read_text().splitlines()
done=Counts(line.split(' Counter')[0] for line in lines if line.startswith('complete'))
assert done==Counts(f'complete {n} {fork}' for fork in (True,False) for n in range(2+int(fork),11)),done
assert all(line.startswith(('complete ','entry ')) for line in lines)
entries=sorted({int(line.split()[1]) for line in lines if line.startswith('entry')})
assert len(entries)==10
for q in entries:
    c=q.bit_length()
    stats=Counter()
    fail=gap(q,(F(2**c,q),{q},0,c),stats)
    print(q,stats,fail,flush=True)
    assert fail is None
print('complete',len(entries))
