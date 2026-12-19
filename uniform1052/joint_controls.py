"""Small direct cross-checks of the pruning rules and certificate logs."""
from itertools import product
from weighted_tags import tags,prod,F
from unpaired_two import choices
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
R=(3,7,31)
for n in range(2,6):
    for cap in (1,2,3,7,9,21,31,64,200,50000):
        # A=2 cancels the slack in the visit budget.
        hi=cap<<(n*(n-1)//2)
        direct=set()
        for labels in product(range(n+1),repeat=len(R)):
            if prod(x**max(0,i-1) for x,i in zip(R,labels))<=cap:
                direct.add(tuple(prod(x for x,i in zip(R,labels) if i==j) for j in range(1,n+1)))
        assert direct==set(tags(n,F(2),R,hi))
assert {(x,k) for x,S,a,k,h,w in choices(7,3,(),2,53,0,3,0,{3,7})}>={(17,2),(53,3)}
def read(name):
    for line in Path(name+'.log').read_text().splitlines():
        terms=line.split()
        assert len(terms)==6 and terms[::2]==['cases','states','maxH']
        yield tuple(map(int,terms[1::2]))
shards=list(read('paired3_shards'))
assert len(shards)==3
assert [sum(x[0] for x in shards),sum(x[1] for x in shards),max(x[2] for x in shards)]==list(next(read('paired3_fast')))==[43144,20657233,19422551253634879163357]
check=Path('unpaired_two.log').read_text().splitlines()
assert check[0]=='multiplicity controls passed: 17 and 53'
assert not any('match' in x for x in check)
assert sum(x.startswith('complete') for x in check)==1
assert check[-1]=="complete Counter({'joint': 431672, 'starts': 289186, 'prefix': 1718, 'candidates': 13, 'finish': 13})"

assert Path('joint_binary.log').read_text().splitlines()[-1]=='complete 10'
print('40 root assignment comparisons and two multiplicity controls passed. Paired totals agree.')
