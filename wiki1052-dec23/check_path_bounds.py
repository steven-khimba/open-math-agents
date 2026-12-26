"""Finite consistency checks for RawFour and FiveSteps."""
from pathlib import Path
from itertools import combinations_with_replacement
from math import prod

root = Path(__file__).resolve().parent
def read(name):
    return [s.split() for s in (root / name).read_text().splitlines()]

direct = read("check_raw_four.log")
assert [[n,c] for n,_,c in direct] == read("replay_raw_four.log")
assert [int(r[0]) for r in direct[:-1]] == list(range(4,201))
assert [sum(int(r[j]) for r in direct[:-1]) for j in (1,2)] == [26606403,638163647]
assert direct[-2] == ["200","5787","136882"]
print("Four paths: all 197 precisions match")
table=read("check_five_steps.log")
assert table == read("replay_five_steps.log")
assert len(table)==692
for b,last,total in [(4,95,2224359),(8,116,92731541),(16,65,101536),
                     (32,61,18316),(64,93,16219),(0,118,103634324)]:
    rows=[(int(n),int(v)) for s,n,v in table if int(s)==b]
    assert [n for n,_ in rows] == list(range((b or 4).bit_length()+1,121))
    assert max(n for n,v in rows if v)==last and sum(v for _,v in rows)==total
print("Five paths: all 692 checkpoints and totals match")
for k in range(1,6):
    for exps in combinations_with_replacement(range(5), k-1):
        assert (1+sum(2**e for e in exps))%32
print("No carry from five or fewer terms with minimum exponent zero")
# For s in [2^j, 2^(j+1)), sqrt(s/2) > 10 log2(s) + 2 throughout.
# The lower bound grows by sqrt(2), the RHS by a factor at most 135/134.
assert 2**132 > (10*134+2)**2 and 135**2 < 2*134**2
assert 1200-6*143>7
print("Cyclotomic size and 143-step margins checked")
# Record all multisets of prime multiplicities compatible with tau <= 10.
cases=[]
for k in range(1,10):
    for powers in combinations_with_replacement(range(1,10),k):
        if prod(i+1 for i in powers)>10 or sum(powers)<3:
            continue
        cases.append(powers)
        for i in powers:
            if i>=2 and i*prod(j+1 for j in powers)//(i+1)<=3:
                assert powers==(3,)
        if k>=3:
            assert ((powers[0]+1)*(powers[1]+1)-1)*prod(i+1 for i in powers[2:])>=6
print("Composite patterns:", cases)
